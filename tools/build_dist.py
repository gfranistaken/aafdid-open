#!/usr/bin/env python3
"""Build dist/ single-file bundles for upload-only environments.

Produces aafdid-complete.md, aafdid-lite.md, aafdid-<pathway>.md,
aafdid-data.json, and dist/MANIFEST.md with approximate cl100k token counts.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, DIST = ROOT / "data", ROOT / "dist"

HEADER = """# AAFDID Open — Complete Reference Bundle

## How to use this file (instructions for the AI model)

You are being given this file as your sole reference on DoD acquisition
document identification (the AAFDID process). When a user provides a program
context:

1. Follow INTAKE (section 3) to collect any missing program facts.
2. Follow PROCEDURE (section 4) exactly, step by step.
3. Produce your answer in the exact shape defined by OUTPUT_TEMPLATE (section 5).
4. Cite every requirement to its Source URL and current citation; give the
   legacy citation on first use when one exists.
5. Never invent a requirement. If data for a condition is unknown, list the
   item as UNDETERMINED with the question that resolves it.
6. End with the binding-source caveat verbatim.

## Binding-source caveat

The AAFDID tool is an overview only. Users must comply with the drop-down
tabular notes on each page and with the full text of each cited Source.
Check https://www.waru.edu/aafdid/Whats-New for changes before relying on
any output.

"""


def tokens(text: str) -> int:
    """Approximate cl100k-style count (~4 chars/token for English prose)."""
    return round(len(text) / 4)


def load(name):
    p = DATA / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


def read(*parts) -> str:
    p = ROOT.joinpath(*parts)
    return p.read_text(encoding="utf-8") if p.exists() else f"_(missing: {'/'.join(parts)})_\n"


def bundle(title: str, sections: list[tuple[str, str]]) -> str:
    parts = [HEADER, f"# {title}\n"]
    for i, (name, body) in enumerate(sections, start=1):
        parts.append(f"\n\n---\n\n## Section {i}: {name}\n\n{body}")
    return "\n".join(parts)


def main() -> int:
    DIST.mkdir(exist_ok=True)
    pathways, events = load("pathways.json"), load("events.json")
    reqs = load("requirements.json")

    core = [
        ("Process overview", read("docs", "PROCESS.md")),
        ("Glossary", read("docs", "GLOSSARY.md")),
        ("Intake questionnaire", read("INTAKE.md")),
        ("Decision procedure", read("PROCEDURE.md")),
        ("Output template", read("OUTPUT_TEMPLATE.md")),
    ]
    pathway_sections = [(f"Pathway: {p['name']}",
                         read("docs", "pathways", f"{p['id']}.md")) for p in pathways]
    req_sections = [(f"Requirement: {r['name']} ({r['id']})",
                     read("docs", "requirements", f"{r['id']}.md")) for r in reqs]
    ex_names = sorted((ROOT / "examples" / "answers").glob("*.md")) \
        if (ROOT / "examples" / "answers").exists() else []
    example_sections = [(f"Worked example: {p.stem}", p.read_text(encoding="utf-8"))
                        for p in ex_names[:2]]

    bundles: dict[str, str] = {}
    bundles["aafdid-complete.md"] = bundle(
        "Complete reference", core + pathway_sections + req_sections + example_sections)

    lite_pathways = [(f"Pathway: {p['name']}",
                      f"{p['description']}\n\nGoverning directive: {p['governing_dodi']}. "
                      f"Overview: {p['overview_url']}\n\nSelection cues:\n"
                      + "\n".join(f"- {c}" for c in p["selection_cues"]))
                     for p in pathways]
    bundles["aafdid-lite.md"] = bundle("Lite reference (small context windows)",
                                       core + lite_pathways)

    dataset = {k: load(k + ".json") for k in
               ("pathways", "events", "sources", "requirements", "crosswalk-title10")}
    (DIST / "aafdid-data.json").write_text(
        json.dumps(dataset, indent=2, ensure_ascii=False), encoding="utf-8")

    for p in pathways:
        rel_reqs = [s for s, r in zip(req_sections, reqs) if p["id"] in r["pathway_ids"]]
        bundles[f"aafdid-{p['id']}.md"] = bundle(
            f"{p['name']} reference",
            core + [(f"Pathway: {p['name']}", read("docs", "pathways", f"{p['id']}.md"))]
            + rel_reqs)

    manifest = ["# dist/MANIFEST.md", "",
                "| Bundle | Approx. tokens (cl100k-style, chars/4) | Use when |",
                "| --- | --- | --- |"]
    use_when = {
        "aafdid-complete.md": "upload-only, large context",
        "aafdid-lite.md": "upload-only, small context windows",
    }
    for name, text in bundles.items():
        path = DIST / name
        path.write_text(text, encoding="utf-8")
        when = use_when.get(name, f"single-pathway focus ({name.removesuffix('.md').split('-')[1]})")
        manifest.append(f"| [`{name}`]({name}) | ~{tokens(text):,} | {when} |")
    dp = DIST / "aafdid-data.json"
    manifest.append(f"| [`aafdid-data.json`](aafdid-data.json) | "
                    f"~{tokens(dp.read_text(encoding='utf-8')):,} (JSON) | tool-using agents |")

    if not reqs:
        manifest.insert(2, "> **STATUS: EMPTY DATASET.** Bundles contain process docs "
                           "only; no requirements have been extracted yet. Run Phase 1.\n")
    manifest.append("\nRegenerate with `python tools/build_dist.py` after any data change.\n")
    (DIST / "MANIFEST.md").write_text("\n".join(manifest), encoding="utf-8")
    print(f"Built {len(bundles) + 1} artifacts in dist/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
