#!/usr/bin/env python3
"""Re-fetch all previously fetched URLs, compare sha256, and write DRIFT.md.

Run by .github/workflows/drift.yml weekly. A changed hash means the source
moved and data/ may be stale: open/refresh an issue, re-run Phase 1-2.
"""
from __future__ import annotations

import json
import sys
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "raw"

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")


def main() -> int:
    manifest = json.loads((RAW / "manifest.json").read_text(encoding="utf-8"))
    lines = ["# Source drift report",
             f"_Generated {datetime.now(timezone.utc).isoformat(timespec='seconds')}_", "",
             "| Slug | Status | Detail |", "| --- | --- | --- |"]
    changed = 0
    for e in manifest["entries"]:
        if e.get("status") != "fetched" or not e.get("sha256"):
            continue
        req = urllib.request.Request(e["url"], headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                import hashlib
                new = hashlib.sha256(resp.read()).hexdigest()
            if new == e["sha256"]:
                lines.append(f"| {e['slug']} | unchanged | |")
            else:
                changed += 1
                lines.append(f"| {e['slug']} | **CHANGED** | old `{e['sha256'][:12]}…` "
                             f"new `{new[:12]}…` — re-extract this page |")
        except Exception as exc:  # noqa: BLE001
            lines.append(f"| {e['slug']} | refetch_error | {exc} |")
    lines.append("")
    lines.append(f"**{changed} source(s) changed.**" if changed
                 else "No changes detected.")
    (ROOT / "DRIFT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"DRIFT.md written; {changed} changed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
