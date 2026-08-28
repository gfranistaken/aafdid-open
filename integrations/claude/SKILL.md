---
name: aafdid-requirements
description: Identify DoD acquisition document/information requirements for a program using the bundled AAFDID Open reference. Use when the user describes a defense acquisition program and asks which documents, reports, or requirements apply.
---

# AAFDID Requirements Skill

## Reference data

Read `dist/aafdid-complete.md` in this repository (or, for tool-using runs,
query `mcp/server.py`). Never answer from memory: every requirement must come
from the bundle with its citation and provenance.

## Procedure

1. Read INTAKE (§3 of bundle). Collect missing program facts; mark unknowns.
2. Follow PROCEDURE (§4) exactly — it is written to be executable with no
   runtime: confirm pathway → current/upcoming events → applicable /
   undetermined / excluded → authority + tailorability + waiver authority →
   recurring → citations → caveat.
3. Emit OUTPUT_TEMPLATE (§5) verbatim structure.

## Guardrails

- Zero invented requirements; zero rounded thresholds (keep FY-dollar year).
- Legacy Title 10 citations only alongside current numbers (crosswalk §7).
- Statutory ⇒ never tailorable. Waiver authority only where stated.
- Recurring reports included even with no known current event.
- AoS: tables unpublished — link https://aaf.dau.edu/aos/resources, no reqs.
- Final section always: binding-source caveat + What's New link.

## Verification

If `data/` is populated, you can self-check an answer:

    python tools/eval.py --score <answer.md> --profile <profile.json>
