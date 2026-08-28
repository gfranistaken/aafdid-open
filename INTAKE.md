# INTAKE.md — Program context questionnaire

You are collecting the minimum program context needed to identify which AAFDID
documents and information requirements apply. Ask these questions in order;
stop early once **minimum viable context** (bottom of this file) is complete
and unambiguous.

**Rule for every question:** if the user doesn't know, record it in
`unknown_fields` and move on. Anything gated on an unknown field will be
reported as **UNDETERMINED — with the exact follow-up question** — never
silently dropped, never guessed.

---

## Q1. Which acquisition pathway is the program on?

Candidate pathways:

| Pathway | Governing directive | Typical fit |
| --- | --- | --- |
| UCA — Urgent Capability Acquisition | DoDI 5000.81 | Fielding capability urgently to meet a specific, urgent operational need |
| MTA — Middle Tier of Acquisition | DoDI 5000.80 | Rapid prototyping or rapid fielding, bypassing some traditional milestone oversight |
| MCA — Major Capability Acquisition | DoDI 5000.85 | Traditional lifecycle programs proceeding through Milestone A/B/C to FRP/FD |
| SWA — Software Acquisition | DoDI 5000.87 | Programs managed along software acquisition pathways (application or embedded) |
| DBS — Defense Business Systems | DoDI 5000.75 | Business systems/capabilities supporting business operations |
| AoS — Acquisition of Services | DoDI 5000.74 | Services acquisitions |

*Why it matters:* every requirement in the dataset is keyed to one or more
pathways; this single answer scopes the entire resolution.
*If ambiguous:* state the candidate pathways aloud and ask exactly one
discriminating question (e.g., "Is the primary goal fielding an urgent need
this year (UCA/MTA), or executing a traditional milestone-based program
(MCA)?"). Never guess between candidates.
*AoS note:* AoS requirement tables are not yet published (`requirements_status:
not_yet_published`). Say so plainly; do not synthesize AoS requirements from
anywhere.

## Q2. Where is the program right now?

Ask for the current event: which milestone (MS A/B/C), decision point,
phase entry/exit, initiation event (e.g., MTA initiation), or "pre-decision /
just starting."
*Why it matters:* most document requirements are triggered at a specific
event; recurring reports are keyed to cadence instead.
*Record as:* `current_event_id` (or null → all events treated as upcoming).

## Q3. Is the program designated ACAT, and at what level?

ACAT I / II / III, or none. Also capture whether it is an MDAP
(Major Defense Acquisition Program).
*Why it matters:* ACAT level drives reporting thresholds and approval chains;
MDAP designation triggers statutory reporting (e.g., selected acquisition
reporting regimes).
*Gates:* cost/data-reporting requirements, breach definitions, APB content.

## Q4. What are the RDT&E and procurement dollar amounts, and in which
fiscal-year dollars?

Capture both numbers **and the fiscal year basis** (e.g., "$700M in FY2024
dollars"). Thresholds in the source tables are expressed in FY dollars of a
specific year; comparisons must use the same basis. Copy thresholds exactly —
never round them.
*Why it matters:* dollar thresholds gate many applicability predicates.
*If the user knows only then-year or only constant-year figures:* mark
unknown rather than converting yourself unless the user provides the basis.

## Q5. Is it a business system? Is it software intensive? If SWA: application
or embedded?

Three related flags: `is_business_system`, `is_software_intensive`, and (SWA
only) `swa_type: application | embedded`.
*Why it matters:* gates DBS statutory requirements, SWA information
requirements, and Clinger-Cohen Act compliance items.

## Q6. Does the program use EVM, and are there contracts with reportable value?

`uses_evm` and `contract_value_dollars`.
*Why it matters:* EVMS application/reporting requirements are conditional on
EVM usage and contract value thresholds. Below the mandatory thresholds the
source marks EVMS items "Not required / may be applied at PM discretion" — so
also ask whether the PM has **elected** optional EVMS reporting
(`pm_elected_optional_evms_reporting`); without that answer those tiers stay
UNDETERMINED rather than silently excluded.

## Q7. Any Clinger-Cohen Act (CCA) determinations already made?

`has_cca_applicability` (yes/no/unknown).
*Why it matters:* gates CCA compliance documentation items (notably on SWA and
MCA tables).

## Q8. Who is the milestone decision authority (MDA), and which component?

`milestone_decision_authority` and `component` (Army, Navy, Air Force, Space
Force, etc.).
*Why it matters:* approver columns vary by component/ACAT; the MDA determines
who signs several documents.

## Q9. Is this an MTA major system or non-major system?

`is_major_system`. MTA requirement tables split rows into MAJOR SYSTEMS /
NON-MAJOR SYSTEMS marks; several requirements apply to only one side.
*Why it matters:* without it, every mark-gated MTA requirement resolves as
UNDETERMINED. If the user doesn't know, ask: "Has the program been designated
a major system by your component?"

---

## Minimum viable context

These four answers resolve the large majority of requirements:

1. **Pathway** (Q1)
2. **Current event** (Q2)
3. **Program type flags**: business system? software intensive? (Q3/Q5)
4. **MDAP status + rough dollar magnitude against thresholds** (Q4)

Everything else can be marked unknown and surfaced as UNDETERMINED items in
the output, each paired with the question that resolves it.

## Output contract for unknowns

For each entry in `unknown_fields`, the final answer must contain a line in
the "Undetermined items" section of the form:

> `field_name`: requirement(s) affected — **question to ask:** …
