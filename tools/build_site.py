#!/usr/bin/env python3
"""Build site/index.html: a single-file, print-friendly navigator.

No external JS or CSS. Data-driven; renders an honest empty-state when data/
has no requirements yet.
"""
from __future__ import annotations

import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, SITE = ROOT / "data", ROOT / "site"

CSS = """
:root { --ink:#111; --mut:#666; --line:#ddd; --bg:#fafafa; }
* { box-sizing:border-box; }
body { font:16px/1.55 Georgia,serif; color:var(--ink); max-width:960px;
       margin:2rem auto; padding:0 1rem; background:#fff; }
h1,h2,h3 { font-family:Helvetica,Arial,sans-serif; line-height:1.2; }
table { border-collapse:collapse; width:100%; margin:1rem 0; }
th,td { border:1px solid var(--line); padding:.4rem .6rem; text-align:left;
        vertical-align:top; }
th { background:var(--bg); }
code,pre { font-family:ui-monospace,Menlo,Consolas,monospace; font-size:.9em;
           background:var(--bg); padding:.1rem .3rem; }
pre { padding:.8rem; overflow-x:auto; border:1px solid var(--line); }
.muted { color:var(--mut); }
.banner { background:#fff3cd; border:1px solid #ffe08a; padding:.8rem 1rem;
          margin-bottom:1.5rem; }
details { margin:.4rem 0; } summary { cursor:pointer; font-weight:bold; }
@media print { body{margin:0;max-width:none} details{display:block}
               summary{list-style:none} nav{display:none} }
"""

EMPTY_BANNER = """
<div class="banner"><strong>Empty dataset.</strong> No requirements have been
extracted yet — this page currently shows structure only. Run Phase 1
(<code>python tools/fetch_source.py</code>, then
<code>python tools/extract_tables.py</code>) and rebuild.</div>
"""


def esc(x) -> str:
    return html.escape(str(x)) if x is not None else "—"


def load(name):
    p = DATA / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


def main() -> int:
    pathways, events = load("pathways.json"), load("events.json")
    reqs = load("requirements.json")
    banner = "" if reqs else EMPTY_BANNER

    parts = [f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AAFDID Open — requirement navigator</title><style>{CSS}</style></head>
<body>{banner}<h1>AAFDID Open</h1>
<p class="muted">Unofficial, community-maintained extraction of the Adaptive
Acquisition Framework Document Identification tool (waru.edu/aafdid).
The tool itself is authoritative and binding; this mirror is not.
See <a href="https://www.waru.edu/aafdid/Whats-New">What's New</a>.</p>
<nav><h2>Pathways</h2><ul>"""]

    for p in sorted(pathways, key=lambda x: x["id"]):
        pid = p["id"]
        parts.append(f'<li><a href="#p-{pid}">{esc(p["name"])} '
                     f'({esc(p["governing_dodi"])})</a></li>')
    if not pathways:
        parts.append("<li class='muted'>No pathways extracted yet.</li>")
    parts.append("</ul></nav>")

    sources = load("sources.json")
    src_by_id = {s["id"]: s for s in sources}
    for p in sorted(pathways, key=lambda x: x["id"]):
        parts.append(f"<section id='p-{p['id']}'><h2>{esc(p['name'])}</h2>"
                     f"<p>{esc(p['description'])}</p>"
                     f"<p class='muted'>Overview: <a href='{esc(p['overview_url'])}'>"
                     f"{esc(p['overview_url'])}</a> · AAF: "
                     f"<a href='{esc(p['aaf_url'])}'>{esc(p['aaf_url'])}</a></p>")
        ev = sorted([e for e in events if e["pathway_id"] == p["id"]],
                    key=lambda e: e["sequence"])
        if ev:
            parts.append("<table><tr><th>#</th><th>Event</th><th>Kind</th>"
                         "<th>Decision authority</th></tr>")
            for e in ev:
                parts.append(f"<tr><td>{e['sequence']}</td><td>{esc(e['name'])}"
                             f"</td><td>{esc(e['kind'])}</td>"
                             f"<td>{esc(e['decision_authority'])}</td></tr>")
            parts.append("</table>")
        for r in [r for r in reqs if p["id"] in r["pathway_ids"]]:
            srcs = "; ".join(esc(s.get("citation_current", sid))
                             for sid in r["source_ids"]
                             for s in [src_by_id.get(sid)] if s)
            parts.append(f"<details><summary>{esc(r['name'])} "
                         f"<span class='muted'>[{esc(r['authority_type'])}]</span>"
                         f"</summary><p>{esc(r['plain_language_summary'])}</p>"
                         f"<p class='muted'>Sources: {srcs}</p>"
                         f"<pre>{esc(r.get('notes') or '(no note captured)')}</pre>"
                         f"</details>")
        parts.append("</section>")

    if not reqs:
        parts.append("<p class='muted'>Requirements will be listed here once "
                     "extraction completes.</p>")
    parts.append("</body></html>")

    SITE.mkdir(exist_ok=True)
    out = SITE / "index.html"
    out.write_text("\n".join(parts), encoding="utf-8")
    print(f"Wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
