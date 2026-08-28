#!/usr/bin/env python3
"""Validate data/ against schemas + referential integrity + provenance.

Python 3.11; stdlib + jsonschema. Non-zero exit on any failure.
Checks:
  1. Each data/*.json validates against schema/<entity>.schema.json (2020-12).
  2. Unique ids within each entity.
  3. Referential integrity: requirement.pathway_ids / events / source_ids all
     resolve to existing pathway / event / source records.
  4. Provenance-in-manifest: every requirement.provenance.row_hash exists in
     data/rows/*.json or matches a manifest sha256, and provenance.source_url
     is a fetched manifest entry.
  5. Crosswalk: legacy Title 10 citations on sources must appear in
     data/crosswalk-title10.json.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
DATA, SCHEMA = ROOT / "data", ROOT / "schema"

TEN_USC = re.compile(r"10\s*U\.?S\.?C\.?\s*§?\s*(\d{3,4})", re.I)


def load(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def main() -> int:
    errors: list[str] = []

    def check(cond: bool, msg: str) -> None:
        if not cond:
            errors.append(msg)

    pathways = load(DATA / "pathways.json")
    events = load(DATA / "events.json")
    sources = load(DATA / "sources.json")
    reqs = load(DATA / "requirements.json")
    crosswalk = load(DATA / "crosswalk-title10.json")

    # 1. Schema validation -------------------------------------------------
    for name, rows, schema_file in (
        ("pathways", pathways, "pathway.schema.json"),
        ("events", events, "event.schema.json"),
        ("sources", sources, "source.schema.json"),
        ("requirements", reqs, "requirement.schema.json"),
    ):
        v = Draft202012Validator(load(SCHEMA / schema_file))
        for i, row in enumerate(rows):
            for err in v.iter_errors(row):
                errors.append(f"{name}[{i}] id={row.get('id', '?')}: {err.message}")

    # Profiles (optional dir) ---------------------------------------------
    profiles_dir = ROOT / "examples" / "profiles"
    pv = Draft202012Validator(load(SCHEMA / "program-profile.schema.json"))
    if profiles_dir.exists():
        for p in sorted(profiles_dir.glob("*.json")):
            for err in pv.iter_errors(load(p)):
                errors.append(f"profile {p.name}: {err.message}")

    # 2. Unique ids ---------------------------------------------------------
    for name, rows in (("pathways", pathways), ("events", events),
                       ("sources", sources), ("requirements", reqs)):
        ids = [r.get("id") for r in rows]
        dupes = {i for i in ids if ids.count(i) > 1}
        check(not dupes, f"{name}: duplicate ids {sorted(dupes)}")

    # 3. Referential integrity ----------------------------------------------
    path_ids = {p["id"] for p in pathways}
    event_ids = {e["id"] for e in events}
    source_ids = {s["id"] for s in sources}
    for r in reqs:
        for pid in r["pathway_ids"]:
            check(pid in path_ids, f"{r['id']}: unknown pathway_id '{pid}'")
        for eid in r["events"]:
            check(eid in event_ids, f"{r['id']}: unknown event id '{eid}'")
        for sid in r["source_ids"]:
            check(sid in source_ids, f"{r['id']}: unknown source id '{sid}'")
    for e in events:
        check(e["pathway_id"] in path_ids, f"event {e['id']}: unknown pathway")

    # 4. Provenance-in-manifest ----------------------------------------------
    manifest = load(ROOT / "raw" / "manifest.json")
    by_url = {e["url"]: e for e in manifest["entries"]}
    row_hashes = {e["sha256"] for e in manifest["entries"] if e.get("sha256")}
    rows_dir = DATA / "rows"
    if rows_dir.exists():
        for f in rows_dir.glob("*.json"):
            doc = load(f)
            for t in doc.get("tables", []):
                for rr in t.get("rows", []):
                    row_hashes.add(rr["row_hash"])
    for r in reqs:
        prov = r["provenance"]
        entry = by_url.get(prov["source_url"])
        check(entry is not None,
              f"{r['id']}: provenance.source_url not in raw/manifest.json")
        if entry:
            check(entry.get("status") == "fetched",
                  f"{r['id']}: provenance URL was never successfully fetched")
        check(prov["row_hash"] in row_hashes,
              f"{r['id']}: provenance.row_hash not found in rows/ or manifest "
              "(fact without observed origin)")

    # 5. Crosswalk coverage ----------------------------------------------------
    crosswalk_legacy = [c.get("legacy", "") for c in crosswalk]
    for s in sources:
        for leg in s.get("citation_legacy", []):
            m = TEN_USC.search(leg)
            if m:
                hit = any(m.group(1) in c for c in crosswalk_legacy)
                check(hit, f"source {s['id']}: legacy citation '{leg}' missing from "
                           "data/crosswalk-title10.json")

    # Report -----------------------------------------------------------------
    n_rows = sum(len(r) for r in (pathways, events, sources, reqs))
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s)) across "
              f"{n_rows} records:\n")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"Validation OK: {len(pathways)} pathways, {len(events)} events, "
          f"{len(sources)} sources, {len(reqs)} requirements, "
          f"{len(crosswalk)} crosswalk entries.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
