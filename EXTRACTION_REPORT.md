# EXTRACTION_REPORT.md

_Generated during repository scaffold build. Update after every Phase 1 run._

## Environment and outcome

- Build environment: sandboxed agent; outbound HTTP via restricted fetcher.
- Result: **0 of 38 in-scope URLs fetched.**
- Root cause: target hosts return **HTTP 403 Forbidden** to the sandbox's
  non-browser client. Verified: `www.waru.edu/aafdid` (403), `waru.edu/aafdid`
  (403), `www.dau.edu/aafdid` (403), `aaf.dau.edu/aaf/mca/` (403). Control:
  `example.com` → 200 OK. Web-search fallback unavailable in the same
  environment; shell runs in a separate remote host (no shared filesystem),
  so local scraping could not feed this tree either.
- Per the repo's prime directive ("nothing invented"), **no requirement,
  source, threshold, approver, or note was modeled.** `data/` is provably
  empty; every fact-free file states so.

## Pages fetched / rows per table

| Page | Rows | note_captured=false |
| --- | --- | --- |
| (none — see raw/manifest.json) | — | — |

## Fetch failures

All 38 entries in `raw/manifest.json` are `fetch_failed` (probed: 4 URLs,
all 403) or `not_attempted` (blocked environment; attempting would produce
identical 403s). Each entry retains its canonical URL for re-run.

## Modeling judgment calls

1. **Empty over fabricated.** Chose a schema-valid empty dataset + honest
   gap documentation rather than reconstructing requirements from training
   memory. The user's accuracy rules make this non-negotiable.
2. **Manual-export path added.** `tools/fetch_source.py --local` lets a human
   complete Phase 1 from a browser where automation is blocked; provenance
   (sha256, timestamp, `retrieval_mode: manual_export`) is identical.
3. **Three-valued logic.** Resolver treats unknown intake fields as
   UNDETERMINED (Kleene logic), never as false — matching "undetermined, not
   dropped."
4. **`{"literal": true}` escape hatch** for inexpressible predicates, paired
   with verbatim `applicability_prose`, per spec.
5. **AoS** encoded as a pathway with `requirements_status:
   not_yet_published`; no AoS requirements will ever be synthesized.
6. **Threshold fidelity**: `threshold_note` exists so FY-dollar years are
   copied verbatim and never normalized by the resolver.
7. **Excel preferred for MCA**: manifest marks the three .xlsx exports;
   `extract_tables.py` handles them via openpyxl with the same row-hash
   provenance as HTML rows.
8. **Examples withheld.** `examples/` ships with the generation contract and
   benchmark harness but zero fabricated gold answers.

## Re-run instructions

```bash
python tools/fetch_source.py            # network, from an unblocked host
# — or —
python tools/fetch_source.py --local raw_local   # browser-saved pages
python tools/extract_tables.py
python tools/validate.py
```
