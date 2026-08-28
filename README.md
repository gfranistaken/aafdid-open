# aafdid-open

**Unofficial, provenance-tracked, open dataset of the Adaptive Acquisition
Framework Document Identification (AAFDID) tool** — built so any LLM, with or
without tools or internet, can turn a program context into a complete,
correct, source-cited outlay of the AAFDID process and its data/information
requirements.

> ### STATUS: v0.2.0 — Phase 1 complete (243 requirements, 6 pathways)
> Network fetch and manual HTML/xlsx export were both unavailable (waru.edu
> returns HTTP 403 to every non-browser client this sandbox has, including
> Claude in Chrome). Pages were print-to-PDF'd by hand and parsed locally
> (`tools/parse_mca.py` / `tools/parse_cols.py`) into `aafdid-raw/*.json`,
> then modeled into `data/` via `tools/ingest_local_json.py` (**Option C** in
> the Phase 1 runbook below). AoS has zero requirements
> (`requirements_status: not_yet_published` — AAFDID itself has no AoS
> requirement table yet). See `aafdid-raw/EXTRACTION_REPORT.md` and
> `data/DATASET_CARD.md` for full coverage, gaps, and modeling caveats.
> **No requirement in this repo may exist without a captured, hashed source;
> none has been filled from memory.**

## What this is

- A normalized dataset (`data/*.json`) of pathways, lifecycle events,
  binding sources, and requirements — each with verbatim notes, exact
  thresholds (FY-dollar year preserved), approvers, applicability predicates,
  and full provenance (URL, table, row index, SHA-256 row hash).
- The decision procedure written as prose (`PROCEDURE.md`) so a model with no
  runtime can execute it identically to the code.
- An intake questionnaire (`INTAKE.md`), canonical answer shape
  (`OUTPUT_TEMPLATE.md`), worked gold examples (`examples/`), retrieval-
  optimized Markdown corpus (`docs/`), single-file bundles for upload-only
  environments (`dist/`), platform integrations, an MCP server, and CI that
  validates everything.

## What this is NOT

- **Not authoritative.** The AAFDID tool itself states it is an overview:
  users must comply with the drop-down tabular notes and the full text of each
  cited Source. This repo encodes that stance: every requirement points at its
  binding source; nothing here replaces it.
- Not affiliated with, endorsed by, or reviewed by DAU/WARU or DoD.

## Pick your entry point

| You are… | Use |
| --- | --- |
| An upload-only LLM environment | `dist/aafdid-complete.md` (or `-lite.md` for small windows) — see `dist/MANIFEST.md` for token counts |
| A tool-using agent | `data/aafdid-data.json` (built by `tools/build_dist.py`) + `mcp/server.py` |
| A crawler / RAG pipeline | `docs/**` + [`llms.txt`](llms.txt) |
| A human | `site/index.html` after `python tools/build_site.py`, or just read `INTAKE.md` → `PROCEDURE.md` |

## Data model

```mermaid
erDiagram
    PATHWAY ||--o{ EVENT : "has"
    PATHWAY ||--o{ REQUIREMENT : "scopes"
    EVENT ||--o{ REQUIREMENT : "triggers at"
    SOURCE ||--o{ REQUIREMENT : "binds"
    PROGRAM_PROFILE }o--|| PATHWAY : "selects"
    PROGRAM_PROFILE }o--o{ EVENT : "sits at"

    PATHWAY { string id PK string governing_dodi string requirements_status }
    EVENT { string id PK string pathway_id FK int sequence }
    REQUIREMENT { string id PK json applicability_ast string authority_type json provenance }
    SOURCE { string id PK string citation_current string citation_legacy }
    PROGRAM_PROFILE { string pathway_id json unknown_fields }
```

Applicability predicates are small ASTs (`all/any/not/eq/in/gte/lte/exists/
literal true`). Inexpressible conditions are encoded `{"literal": true}` with
verbatim prose alongside — never dropped.

## Phase 1 runbook (populating / re-extracting `data/`)

This repo's current `data/` was populated via **Option C** below. Options A
and B remain the documented paths for a network-reachable or browser-export
environment, and for re-extracting a specific page (as was done 2026-08-27 to
fix the MTA right-edge truncation: landscape re-print at `raw_local/mta.pdf`,
re-parsed with `tools/parse_cols.py`, re-ingested).

```bash
# Option A — network fetch (run where waru.edu is reachable):
python tools/fetch_source.py          # writes raw/<slug>.body + manifest hashes
python tools/extract_tables.py        # rows incl. expandable notes -> data/rows/
python tools/validate.py              # schema + referential + provenance gates
python tools/build_docs.py && python tools/build_dist.py && python tools/build_site.py

# Option B — manual export (bot-protected networks):
#   Save each page from your browser into raw_local/<slug>.html using the slugs
#   in raw/manifest.json (and .xlsx for the three exports), then:
python tools/fetch_source.py --local raw_local
python tools/extract_tables.py && python tools/validate.py

# Option C — pre-parsed local JSON (used to populate this repo's data/):
#   When even a saved HTML/xlsx export isn't obtainable (waru.edu also blocks
#   this sandbox's browser tool), pages were print-to-PDF'd by hand and parsed
#   with tools/parse_mca.py / tools/parse_cols.py into aafdid-raw/*.json (18
#   per-table files with row-level provenance; see aafdid-raw/EXTRACTION_REPORT.md).
#   tools/ingest_local_json.py models those rows directly into data/ and
#   raw/manifest.json, without going through raw/<slug>.body or data/rows/ from
#   Option A/B:
python tools/ingest_local_json.py
python tools/validate.py
```

For Options A/B, model the extracted rows into
`data/{pathways,events,sources,requirements}.json` against
`schema/*.schema.json`, fill `data/crosswalk-title10.json` from the title-10
pages, regenerate docs/dist/site, and add gold examples via `tools/resolve.py`
(see `examples/README.md`). Option C does the same modeling step
programmatically for the pages already covered by `aafdid-raw/*.json`; gold
examples under `examples/` are still a manual follow-up (none exist yet).

## Contribution rules

1. **Nothing invented**: every added fact needs a `raw/manifest.json` entry
   with sha256 and a row-level provenance hash. PRs adding uncited facts will
   be rejected.
2. Run `python tools/validate.py` and `python tools/eval.py` before submitting.
3. Verbatim means verbatim: thresholds keep their FY-dollar year; notes are
   copied exactly; if a note couldn't be captured set `note_captured: false`
   and list it in `EXTRACTION_REPORT.md`.
4. Conventional Commits; one logical change per commit.

## License

Data/docs/dist: CC0-1.0 (derived from U.S. Government work). Tools/MCP: MIT.
See `LICENSE`.
