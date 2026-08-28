# DATASET_CARD — aafdid-open data/

## Coverage

Populated via **Option C** (`tools/ingest_local_json.py`) from the 18
pre-parsed JSON files in `aafdid-raw/` (browser print-to-PDF + local parse;
see `aafdid-raw/EXTRACTION_REPORT.md`). Network fetch (Option A) and manual
HTML/xlsx export (Option B) were both unavailable in this environment.

| Entity | Count | Status |
| --- | --- | --- |
| pathways.json | 6 | populated |
| events.json | 26 | populated |
| sources.json | 111 | populated (programmatically parsed citations; see caveats) |
| requirements.json | 243 | populated |
| crosswalk-title10.json | 88 | populated |

Requirements by pathway: MCA 135, SWA 44, MTA 44, DBS 16, UCA 4. AoS: 0
(requirement table not yet published on AAFDID — see below).

Retrieval date: entries covered by this ingest carry
`retrieval_mode: "browser_print_to_pdf"` in `raw/manifest.json`, with
`sha256` computed over the corresponding `aafdid-raw/*.json` file (not over an
HTML/PDF body — no such body is stored in this repo; the PDFs themselves were
not retained, only their parsed output). Remaining manifest entries (site
overview/background pages not yet printed, the three Excel exports, the AoS
resources link) remain `not_attempted`/`fetch_failed`; no requirement in
`data/` cites them.

## Known gaps (carried from aafdid-raw/EXTRACTION_REPORT.md)

1. **`mta.json` — right-edge truncation: FIXED 2026-08-27.** The original
   portrait print clipped the Approval Authority column and every note tail.
   The page was re-printed landscape (`raw_local/mta.pdf`) and re-parsed with
   `tools/parse_cols.py`; all 33 rows now carry a full approver and
   `note_captured: true`, with the same row set, marks, and authority types
   as the portrait extraction. The re-parse also taught `parse_cols.py` to
   merge name/note cells wrapped across a page break and to exclude repeated
   page-header words from note text (the old extraction leaked
   "MAJOR SYSTEMS NON-MAJOR SYSTEMS" fragments into some notes).
2. **`mta.json` — one row name split** across a page break ("Test
   Strategy/Assessment of" + "Test results" is one requirement); the parser
   now merges these automatically.
3. **`mca_cca.json` — footnote superscripts** captured as `footnote_refs` per
   row, but positional mapping to rows was not verified against the page
   image. `footnote_refs` were not carried into `requirements.json` (they sit
   in `data/rows/mca-cca-compliance.json` only) to avoid asserting an
   unverified row-to-footnote mapping as fact.
4. **AoS** — AAFDID has no requirements table yet; `aos` pathway carries
   `requirements_status: "not_yet_published"` and zero requirements. Never
   synthesized.
5. **No overview page captured for UCA, MTA, MCA, or DBS** (only SWA and AoS
   overview pages were printed). Those four pathways' `description` /
   `lifecycle_summary` fields in `data/pathways.json` are therefore built only
   from structural facts actually present in their requirement tables (column
   headers, event sequences) plus this project's own pre-existing
   `docs/PROCESS.md` / `docs/GLOSSARY.md` / `INTAKE.md` (which already
   documented each pathway's governing DoDI before this extraction), not from
   fetched overview prose. This is stated explicitly in each affected
   pathway's `lifecycle_summary`.
6. **Whats-New / aafdid-background / AIR-Overview / title-10-overview** pages
   — not printed; not cited anywhere in `data/`.

## Rows excluded as parser artifacts

Logged here per the contribution rule (never silently dropped):

- `mta_program_info.json`: one row named literally `"REQUIREMENT"` — a
  mis-parsed repeated column-header band, not a data row.
- `dbs.json`: one closing row `name: "None"`, `decision_point: "N/A"` — the
  table's trailing "no further requirement" marker, not a data row. (The 17
  count in `aafdid-raw/EXTRACTION_REPORT.md` includes this row; 16
  requirements were built.)

## Modeling conventions specific to this ingest

- **`authority_type: "mixed"`** was added to `schema/requirement.schema.json`
  (previously only `statutory`/`regulatory`/`unspecified`) because the source
  tables themselves mark ~32 rows across MCA/MTA/SWA as carrying both
  statutory and regulatory content (parsed from cells containing both words).
  `tailorable` is left `null` (unstated) for `mixed` rows, same as
  `regulatory`/`unspecified` — never asserted tailorable for anything
  statutory-flavored.
- **`tailorable`** is set to `false` only when `authority_type == "statutory"`
  (per `docs/PROCESS.md` §4, a pre-existing project rule); `null` (unstated)
  in every other case. No row-level tailoring text was parsed into a `true`
  value anywhere.
- **Event names are expanded from column-header abbreviations** captured via
  positional PDF geometry in `tools/parse_mca.py`/`tools/parse_cols.py` (e.g.
  `ms_a` → "Milestone A", `mdd` → "Materiel Development Decision (MDD)"), not
  from verbatim-extracted table headers (the parser never captured header
  text for grid tables — it maps fixed x-ranges to pre-known column keys).
  Expansions use standard, publicly-documented DoD 5000-series milestone
  nomenclature; MTA/SWA/DBS/UCA event names are built directly from verbatim
  column values that *were* captured (`due`/`execution_phase`/
  `decision_point` text), so those are lower-risk.
- **Applicability fields beyond the original intake set.** Two predicate
  fields referenced by requirements were not part of the scaffold intake
  contract: `is_major_system` (MTA major/non-major marks — `mta.json`,
  `mta_program_info.json`) and `pm_elected_optional_evms_reporting` (the
  below-threshold EVMS application/reporting tiers, which the source marks
  "Not required" / "may be applied at PM discretion", not mandatory). Both are
  now declared in `schema/program-profile.schema.json` and covered by
  `INTAKE.md` questions (Q6 amendment and new Q9). Until a profile supplies
  them, `tools/resolve.py`'s three-valued logic keeps every gated requirement
  **UNDETERMINED**, never falsely `applicable`.
- **EVMS threshold tiers**: the mandatory tiers (`≥ $20M`, `≥ $100M`, etc.)
  are modeled as `uses_evm == true AND <contract-value predicate>`; the
  below-threshold "Not required" tier additionally requires
  `pm_elected_optional_evms_reporting == true` so it is never reported as a
  mandatory item (see above). Dollar thresholds are copied verbatim into
  `threshold_note` (e.g. `"< $20M (then-year dollars)"`, preserving the
  then-year-dollars basis stated in each table's notes) and reproduced
  exactly in the applicability predicate's numeric `value`.
- **CSDR thresholds** (`mca_csdr.json`): several rows state disjunctive,
  multi-condition thresholds by ACAT tier and program type (not a single
  clean number). Rather than risk mis-encoding that logic as a predicate,
  these rows use `applicability: {"literal": true}` with the full verbatim
  `when_required` text preserved in `notes`/`source_excerpt`, and
  `threshold_note` is populated only where the source states one clean
  "exceed $X million" figure (the Contractor Business Data Report row);
  otherwise `threshold_note` is `null` and the exact multi-condition text
  lives in `notes` instead.
- **CCA Compliance tables** (`mca_cca.json`, `swa_cca.json`): each row has an
  `action` + `documentation` column pair, not a per-row legal citation — the
  `documentation` column names an *evidencing artifact* (e.g. "ICD, AoA,
  APB"), not a source. Rather than mis-parse that artifact list as if it were
  a citation, every row in each of these two tables shares one fixed source
  record (`cca.mca` / `cca.swa`, kind `other`, citation "Clinger-Cohen Act
  (CCA)" per this repo's own `docs/GLOSSARY.md` definition) and the
  `documentation` text is kept verbatim in the requirement's `notes` field
  ("Evidenced by: …").
- **Source-citation parsing is programmatic and imperfect.** `sources.json`
  is built by regex over each row's raw citation string (10/15/40 U.S.C.,
  DoDI, Public Law, FAR/DFARS, DI-MGMT, EIA, OMB Circular A-11, FISMA). Where
  a string matches none of these patterns, one catch-all `kind: "other"`
  source is created from the verbatim text (never dropped) — but multi-
  citation strings that partially match may not be fully atomized (e.g. "10
  U.S.C. sections 4251, 4252, and 4153" — a `sections` prefix the regex
  doesn't special-case — is kept as one `other` source rather than three
  separate `us_code` entries). `source.url` on every generated source points
  to the *AAFDID page that cited it*, not to an external U.S. Code/DoDI host
  — no external legal-text URL was fetched or guessed in this pass. Treat
  `notes`/`source_excerpt` on the owning requirement (verbatim) as
  authoritative over `sources.json`'s parsed `citation_current` for any
  edge case.
- **Legacy Title 10 citations**: extracted both from inline
  `{formerly NNNN}` annotations next to a current-section citation (the most
  reliable signal — tied to that specific citation occurrence) and
  cross-referenced against `data/crosswalk-title10.json`
  (`tools/ingest_local_json.py`'s `SourceRegistry` uses the crosswalk to fill
  in official section titles where available).
- **`data/rows/*.json`** mirror the shape `tools/extract_tables.py` would
  produce (Option A/B) so `tools/validate.py`'s provenance check works
  identically regardless of ingest path; `row_hash` is computed fresh over
  each row's modeled cells (not copied from `aafdid-raw`'s truncated
  16-character `pdf_sha256` prefixes, which are not valid full SHA-256
  values).

## Modeling conventions (general, from the original scaffold)

- `authoritative: false` at dataset level: AAFDID self-describes as an
  overview binding users to tabular notes + full Source text.
- `authority_type` is required; when the source table does not state it,
  records use `"unspecified"`. `"mixed"` is used when the table marks the row
  as carrying both statutory and regulatory content (see above) — both cases
  are non-guesses, not inference.
- Applicability conditions that cannot be expressed as predicates are stored
  as `{"literal": true}` with verbatim prose alongside — never dropped.
- Legacy Title 10 citations always accompanied by crosswalk entries in
  `data/crosswalk-title10.json`.

## Known debt (fix before calling v0.2 final)

1. **Editorial text inside verbatim `notes`.** The ingest appends explanatory
   or marker text to the `notes` field: a mid-note sentence explaining the
   `pm_elected_optional_evms_reporting` gate (EVMS below-threshold rows).
   (The MTA truncation suffix is gone as of the 2026-08-27 re-extraction.)
   `notes` is contractually verbatim; the annotation must move to a separate
   field (e.g. `extraction_annotations`, added optionally to
   `requirement.schema.json`) in `tools/ingest_local_json.py`, then re-run the
   ingest + builds.
2. **Fragile requirement ids.** Several ids are name-derived slugs that are
   unstable or uninformative (`req.mca.100m`, `req.mca.20m-100m`,
   `req.dbs.confirmation-of-…-and-` with trailing hyphen, source typo preserved
   in `req.mta.multi-year-procurment-…`). Unique today; plan a deterministic id
   scheme + alias map before any external consumer depends on ids.
3. **Grid-column mapping unverified against page images.** Grid tables' columns
   were mapped from fixed x-ranges to pre-known keys; a mis-assigned range
   would misplace a whole column of marks. Spot-check ~10 rows per grid table
   against the PDFs before treating event assignments as verified.
