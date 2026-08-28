#!/usr/bin/env python3
"""Fetch every in-scope source URL into raw/ with a provenance manifest.

Python 3.11, stdlib only.

Usage:
  python tools/fetch_source.py                 # network fetch of all manifest URLs
  python tools/fetch_source.py --only mca-overview,uca-overview
  python tools/fetch_source.py --local DIR     # ingest manually saved files named <slug>.<ext>

--local exists because some environments (bot-protected sites, air-gapped nets)
cannot fetch programmatically. Save each page from a normal browser as
raw_local/<slug>.html (or .xlsx for the exports) and run --local; the manifest
entry is completed with retrieval_mode "manual_export" and the same sha256
provenance as a network fetch. No fact enters data/ without a manifest entry
whose sha256 is set.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "raw"
MANIFEST = RAW / "manifest.json"

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load_manifest() -> dict:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def save_manifest(m: dict) -> None:
    MANIFEST.write_text(json.dumps(m, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def fetch_network(entry: dict) -> dict:
    req = urllib.request.Request(entry["url"], headers={
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    })
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            body = resp.read()
            entry.update({
                "timestamp": now_iso(),
                "status": "fetched",
                "http_status": resp.status,
                "sha256": sha256_bytes(body),
                "saved_to": f"raw/{entry['slug']}.body",
                "retrieval_mode": "network",
            })
            entry.pop("reason", None)
            (RAW / f"{entry['slug']}.body").write_bytes(body)
    except urllib.error.HTTPError as e:
        entry.update({"timestamp": now_iso(), "status": "fetch_failed",
                      "http_status": e.code, "sha256": None, "saved_to": None,
                      "error": str(e)})
    except Exception as e:  # noqa: BLE001 - record, never guess past failures
        entry.update({"timestamp": now_iso(), "status": "fetch_failed",
                      "http_status": None, "sha256": None, "saved_to": None,
                      "error": repr(e)})
    return entry


def ingest_local(entry: dict, local_dir: Path) -> dict:
    for ext in (".html", ".htm", ".xlsx", ".body"):
        p = local_dir / f"{entry['slug']}{ext}"
        if p.exists():
            body = p.read_bytes()
            entry.update({
                "timestamp": now_iso(),
                "status": "fetched",
                "http_status": None,
                "sha256": sha256_bytes(body),
                "saved_to": f"raw/{entry['slug']}.body",
                "retrieval_mode": "manual_export",
            })
            entry.pop("error", None)
            (RAW / f"{entry['slug']}.body").write_bytes(body)
            return entry
    return entry


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="comma-separated slugs")
    ap.add_argument("--local", metavar="DIR", help="ingest manually saved files from DIR")
    args = ap.parse_args()

    m = load_manifest()
    only = set(args.only.split(",")) if args.only else None
    failures = 0

    for entry in m["entries"]:
        if only and entry["slug"] not in only:
            continue
        if args.local:
            entry = ingest_local(entry, Path(args.local))
        elif entry["status"] == "fetched" and entry.get("sha256"):
            continue  # already captured; idempotent re-runs
        else:
            entry = fetch_network(entry)
        flag = "OK " if entry["status"] == "fetched" else "FAIL"
        print(f"[{flag}] {entry['slug']:45s} {entry['status']} "
              f"http={entry.get('http_status')} sha256={str(entry.get('sha256'))[:12]}")
        if entry["status"] != "fetched":
            failures += 1

    save_manifest(m)
    print(f"\n{failures} unfetched entries remain. Unfetched URLs are gaps; "
          "do not model facts for them.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
