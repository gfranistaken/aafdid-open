#!/usr/bin/env python3
"""Build docs/ retrieval corpus from data/: one Markdown file per requirement,
one per pathway. Idempotent; regenerates everything from data/ alone.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, DOCS = ROOT / "data", ROOT / "docs"


def load(name):
    p = DATA / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


def req_doc(r: dict, sources_by_id: dict) -> str:
    cites = []
    for sid in r["source_ids"]:
        s = sources_by_id.get(sid)
        if not s:
            continue
        line = f"- Current: `{s['citation_current']}` — {s['title']} <{s['url']}>"
        cites.append(line)
        for leg in s.get("citation_legacy", []):
            cites.append(f"  - Legacy (renumbered): `{leg}`")
    prov = r["provenance"]
    note = r.get("notes")
    note_block = ("> " + note.replace("\n", "\n> ")) if note else \
        "_No note text captured (note_captured: false) — consult the source page directly._"
    tail = f" Threshold: {r['threshold_note']}." if r.get("threshold_note") else ""
    return f"""# {r['id']} — {r['name']}

| Field | Value |
| --- | --- |
| Pathways | {', '.join(r['pathway_ids'])} |
| Events | {', '.join(r['events']) or '(recurring / unconditional)'} |
| Authority | {r['authority_type']} |
| Tailorable | {r['tailorable'] if r['tailorable'] is not None else 'unstated'} |
| Waiver authority | {r['waiver_authority'] or 'unstated'} |
| Approver | {r['approver'] or 'unstated'} |
| Recipients | {', '.join(r['recipients']) or 'unstated'} |

**Applicability (prose):** {r['applicability_prose']}{tail}

## Plain language

{r['plain_language_summary']}

## Sources

{chr(10).join(cites)}

## Verbatim note from AAFDID table row

{note_block}

## Excerpt (verbatim)

> {r['source_excerpt']}

---

Provenance: [{prov['source_url']}]({prov['source_url']}) · table "{prov['table_name']}"
· row {prov['row_index']} · retrieved {prov['retrieved_at']} ·
hash `{prov['row_hash']}` · note_captured: {str(prov['note_captured']).lower()}
"""


def pathway_doc(p: dict, events: list[dict], reqs: list[dict]) -> str:
    ev = sorted([e for e in events if e["pathway_id"] == p["id"]],
                key=lambda e: e["sequence"])
    lines = [f"# {p['name']} ({p['id'].upper()})", "",
             f"Governing directive: **{p['governing_dodi']}**", "",
             p["description"], "", p["lifecycle_summary"], ""]
    if p.get("resources_url"):
        lines.append(f"Resources: <{p['resources_url']}>")
        lines.append("")
    lines += ["## Events in sequence", "",
              "| # | Event | Kind | Decision authority |", "| --- | --- | --- | --- |"]
    for e in ev:
        lines.append(f"| {e['sequence']} | {e['name']} (`{e['id']}`) | {e['kind']} | "
                     f"{e['decision_authority'] or '—'} |")
    lines.append("")
    for e in ev:
        group = [r for r in reqs if p["id"] in r["pathway_ids"] and e["id"] in r["events"]]
        if not group:
            continue
        lines.append(f"## Requirements at {e['name']} (`{e['id']}`)")
        lines.append("")
        for r in group:
            lines.append(f"- [`{r['id']}`](requirements/{r['id']}.md) {r['name']} "
                         f"— *{r['authority_type']}*")
        lines.append("")
    rec = [r for r in reqs if p["id"] in r["pathway_ids"]
           and any(i.startswith("recurring.") for i in r["events"])]
    if rec:
        lines.append("## Recurring requirements")
        lines.append("")
        for r in rec:
            lines.append(f"- [`{r['id']}`](requirements/{r['id']}.md) {r['name']}")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    pathways, events = load("pathways.json"), load("events.json")
    sources, reqs = load("sources.json"), load("requirements.json")
    src_by_id = {s["id"]: s for s in sources}

    (DOCS / "requirements").mkdir(parents=True, exist_ok=True)
    (DOCS / "pathways").mkdir(parents=True, exist_ok=True)
    for old in (DOCS / "requirements").glob("*.md"):
        old.unlink()
    for old in (DOCS / "pathways").glob("*.md"):
        old.unlink()

    for r in reqs:
        out = DOCS / "requirements" / f"{r['id']}.md"
        out.write_text(req_doc(r, src_by_id), encoding="utf-8")
    for p in pathways:
        out = DOCS / "pathways" / f"{p['id']}.md"
        out.write_text(pathway_doc(p, events, reqs), encoding="utf-8")

    print(f"Built {len(reqs)} requirement docs and {len(pathways)} pathway docs.")
    if not reqs:
        print("data/ is empty — run Phase 1 extraction first (tools/fetch_source.py).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
