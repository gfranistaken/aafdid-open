# AAFDID Open — Complete Reference Bundle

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


# Defense Business Systems reference



---

## Section 1: Process overview

# PROCESS.md — The AAFDID process

> **Verification status:** this page describes the process as established by
> the operator's ground-truth brief and the AAFDID site's self-description.
> Statements marked *(verify)* should be re-checked against fetched pages when
> Phase 1 completes. The requirement dataset itself contains **only** observed
> facts; nothing here substitutes for the cited Sources.

## 1. What AAFDID is

AAFDID — the **Adaptive Acquisition Framework Document Identification tool**
(hosted by the Warfighting Acquisition University, formerly the Defense
Acquisition University) at `https://www.waru.edu/aafdid` — is a web tool that
answers one question: *for a program on this pathway, at this lifecycle event,
with these characteristics — which documents and information requirements
apply, who approves them, and under what authority?*

The site states it is an **overview**: users must comply with the drop-down
tabular notes on each row and with the full text of each cited Source. This
repository encodes that stance as data: the dataset-level flag
`authoritative: false`, and every requirement record carries `source_ids`
pointing at its binding source.

## 2. From MDID to AAFDID

AAFDID is the successor to MDID (the Milestone Decision Identification tool).
*(verify exact transition dates on /aafdid/aafdid-background.)* The renumbering
of Title 10 (see §6) is a major practical reason both current and legacy
citations circulate in program offices.

## 3. Pathways and their governing directives

| id | Name | DoDI |
| --- | --- | --- |
| uca | Urgent Capability Acquisition | DoDI 5000.81 |
| mta | Middle Tier of Acquisition | DoDI 5000.80 |
| mca | Major Capability Acquisition | DoDI 5000.85 |
| swa | Software Acquisition | DoDI 5000.87 |
| dbs | Defense Business Systems | DoDI 5000.75 |
| aos | Acquisition of Services | DoDI 5000.74 |

AoS requirement tables are "Coming soon" on AAFDID:
`requirements_status: not_yet_published`; this repo will not synthesize them.

## 4. How tailoring works

Each table row carries an authority type:

- **Statutory** — rooted in U.S. Code. Cannot be tailored away or waived by
  program choice; compliance is a legal obligation. In this repo,
  `tailorable` is never true for statutory items.
- **Regulatory** — rooted in DoD directives/instructions. May be tailored or
  waived by the authority named in the row (often the MDA), per the note text.
- **Mixed** — the source table marks the row itself as carrying both
  statutory and regulatory content (e.g. a strategy document with some
  statutory sub-elements and some regulatory ones). `tailorable` is left
  unstated (`null`) for mixed rows rather than assumed either way.

When the source does not state an authority type, records use
`authority_type: "unspecified"` and the gap is logged in
`data/DATASET_CARD.md`. We do not infer.

## 5. Approved documents go to AIR

Approved documents are submitted to the **Acquisition Information Repository
(AIR)** — see `/aafdid/AIR-Overview` *(verify details post-extraction)*.
Several requirements are satisfied only once the approved document is in AIR;
models answering from this dataset must mention AIR submission where the
source rows indicate it.

## 6. Reading a table row (and what we capture)

An AAFDID requirements-table row typically carries: document/requirement name;
applicability conditions (often including dollar thresholds expressed in
specific FY dollars); the triggering milestone/event; approver; recipients;
authority citations; and **expandable note text containing much of the
applicability and approver detail**. Our extractor captures every row plus its
note text (`notes`, verbatim). If a note cannot be captured the row is stored
with `note_captured: false` and appears in `EXTRACTION_REPORT.md` — never
silently omitted.

## 7. Title 10 renumbering

Title 10 was renumbered; AAFDID maintains overview pages
(`/aafdid/title-10-overview`, `/aafdid/title-10-changes`) mapping legacy →
current sections. This repo stores that mapping in
`data/crosswalk-title10.json` (`{legacy, current, title, effective_note}`),
and every source carrying a renumbered citation lists both
(`citation_current`, `citation_legacy`). Answers must cite the current number
first, with the legacy number parenthetically on first use.



---

## Section 2: Glossary

# GLOSSARY.md — acronyms used in this repository

One line each. Definitions are definitional expansions only; thresholds and
applicability rules live in the requirement records with their sources.

- **AAF** — Adaptive Acquisition Framework: the family of DoD acquisition pathways and policies.
- **AAFDID** — Adaptive Acquisition Framework Document Identification tool (waru.edu/aafdid).
- **ACAT** — Acquisition Category: program classification level (I/II/III) driving oversight and reporting.
- **AIR** — Acquisition Information Repository: where approved acquisition documents are submitted/stored.
- **AoA** — Analysis of Alternatives.
- **AoS** — Acquisition of Services pathway (DoDI 5000.74).
- **APB** — Acquisition Program Baseline: key cost/schedule/performance parameters of a program.
- **ATP** — Authority to Proceed: decision point authorizing work to begin (commonly DBS).
- **CCA** — Clinger-Cohen Act: statute governing IT investment management; drives IT/capital-planning documentation.
- **CSDR** — Cost and Software Data Reporting: contractor cost/software data reporting system.
- **DAU** — Defense Acquisition University (renamed Warfighting Acquisition University; waru.edu).
- **DBS** — Defense Business Systems pathway (DoDI 5000.75).
- **DoDI** — Department of Defense Instruction.
- **EVM** — Earned Value Management.
- **EVMS** — Earned Value Management System.
- **FD** — Full Deployment: final deployment event for major capability programs.
- **FRP** — Full-Rate Production (and Deployment): production decision following LRIP.
- **LRIP** — Low-Rate Initial Production.
- **MCA** — Major Capability Acquisition pathway (DoDI 5000.85).
- **MDD** — Materiel Development Decision: entry event for MCA.
- **MDA** — Milestone Decision Authority: official empowered to approve milestones/waivers.
- **MDAP** — Major Defense Acquisition Program: statutorily designated class of major programs.
- **MDID** — Milestone Decision Identification tool; predecessor of AAFDID.
- **MS A/B/C** — Milestones A, B, C of the MCA lifecycle.
- **MTA** — Middle Tier of Acquisition pathway (DoDI 5000.80); rapid prototyping / rapid fielding.
- **SWA** — Software Acquisition pathway (DoDI 5000.87); application or embedded software.
- **SRDR** — Software Resources Data Report.
- **UCA** — Urgent Capability Acquisition pathway (DoDI 5000.81).
- **USC** — United States Code (e.g., Title 10, Armed Forces).



---

## Section 3: Intake questionnaire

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



---

## Section 4: Decision procedure

# PROCEDURE.md — Decision procedure for answering an AAFDID question

Follow these steps in order. This procedure needs no tools: everything it
consumes is present in the bundled dataset (pathways, events, sources,
requirements with applicability predicates). When using the JSON dataset via
tooling, the resolver implements exactly this logic; when answering without
tools, execute it by reading.

**Prime directive:** nothing invented. A wrong requirement is worse than a
missing one. Gaps are recorded as gaps.

---

## Step 1 — Confirm or infer the pathway

Take the user's context (INTAKE Q1). If exactly one pathway fits, lock it in
and say why in one sentence. If two or more plausibly fit, **do not pick one**:
list the candidates, state the single discriminating question, and either get
the answer or produce parallel outputs clearly labeled per candidate.
If the user names AoS: state that its requirement tables are not yet published
in AAFDID (`requirements_status: not_yet_published`) and link
https://aaf.dau.edu/aos/resources. Produce no AoS requirements.

## Step 2 — Identify current and upcoming events

Locate the pathway's event list (ordered by sequence). Mark where the program
sits today (`current_event_id`). All later events are *upcoming*. If the user
cannot place the program, list all events in order and let them point; if they
still cannot, treat the earliest event as the working assumption and label it
as such in the answer.

## Step 3 — Filter requirements per event

For each relevant event (current first, then upcoming):

1. **Applicable** — requirements whose applicability predicate evaluates TRUE
   given the profile.
2. **Undetermined** — predicates that reference a field the profile marks
   unknown. List each with the exact question that resolves it.
3. **Notable exclusions** — requirements a reasonable person might expect here
   but whose predicate is FALSE for this profile (e.g., EVM reporting when the
   program doesn't use EVM). One line each with the reason. This prevents the
   reader from assuming omission = oversight.

## Step 4 — Annotate authority and flexibility

For every listed requirement, carry through:

- **authority_type** — statutory / regulatory / mixed / unspecified. If
  unspecified, say "source does not state" rather than guessing. `mixed`
  means the source table marks the row as carrying both statutory and
  regulatory content: report it as mixed and treat it as statutory for
  tailoring purposes unless the note text says otherwise.
- **tailorable** — whether the item may be tailored. Statutory items are never
  tailorable; `mixed` items follow the statutory rule unless their note text
  says otherwise. If tailorable is null (unstated), say so.
- **waiver_authority** — who can waive or approve deviations, verbatim from
  the note text where captured.

## Step 5 — Add recurring requirements

Regardless of events, append all applicable recurring requirements (reports
due monthly/quarterly/annually, event-aligned recurring deliverables). These
are the most commonly forgotten items in ad hoc answers.

## Step 6 — Cite everything

Every requirement line cites its Source: URL and current citation
(e.g., current Title 10 section number). On **first use** of any renumbered
citation, include the legacy citation parenthetically, e.g.,
"10 U.S.C. § 4201 (formerly § 2430)". Use the crosswalk entries; never cite a
legacy number alone.

## Step 7 — Close with caveats and actions

End every answer with:

1. The binding-source caveat, verbatim: *"AAFDID is an overview tool; comply
   with the drop-down tabular notes and the full text of each cited Source."*
2. Pointer to https://www.waru.edu/aafdid/Whats-New for changes since
   extraction.
3. Next three concrete actions for the program office.

## Common errors — check before finalizing

- ❌ Citing legacy §2430-series sections alone after the Title 10 renumbering.
  Always pair with the current number via the crosswalk.
- ❌ Rounding thresholds or dropping the FY-dollar year (">$525M" vs
  ">$525M in FY2020 dollars").
- ❌ Treating statutory items as tailorable, or inventing waiver authorities.
- ❌ Forgetting recurring reports because no "current event" was given.
- ❌ Forgetting that approved documents go to the Acquisition Information
  Repository (AIR) — submission there is part of satisfying several
  requirements.
- ❌ Synthesizing AoS requirements (table not yet published).
- ❌ Silently dropping undetermined items instead of listing them with their
  resolving questions.



---

## Section 5: Output template

# OUTPUT_TEMPLATE.md — Canonical answer shape

Every final answer MUST use exactly this structure, in this order, with these
section titles. Worked instances live in `examples/answers/`.

````markdown
# <Program name or descriptor> — AAFDID Requirements Outlay

## 1. Program snapshot
One compact block: pathway, ACAT/MDAP, software-intensive/business-system
flags, key dollar magnitudes (with FY basis), current event, MDA/component,
and the list of fields still UNKNOWN.

## 2. Pathway and why
The pathway id + governing DoDI, followed by 1–2 sentences on why it applies
(or, if ambiguous: the candidates, the discriminator used, and what remains
uncertain).

## 3. Lifecycle overview
The pathway's events in sequence order (table): Sequence · Event · Kind ·
Decision authority. Mark where the program currently sits.

## 4. Requirements by event
For the CURRENT event first, then each upcoming event, one table:

| Requirement | Authority | Due/When | Approver | Source |
| --- | --- | --- | --- | --- |

- "Authority": statutory / regulatory / mixed / unspecified. "Mixed" means the
  source table itself marks the item as carrying both statutory and
  regulatory content; treat it as statutory for tailoring purposes unless the
  note text says otherwise.
- "Due/When": the event timing or cadence; include thresholds verbatim with
  FY-dollar year when they gate the requirement.
- "Source": current citation + linked Source URL; legacy citation in
  parentheses on first use.
- Mark tailoring inline: ✏️ tailorable / 🔒 not tailorable / ➖ unstated.

## 5. Recurring requirements
Same table shape; grouped by cadence (monthly/quarterly/annual/event-driven).

## 6. Undetermined items and the question that resolves each
Bullet list. Each item: requirement name/id → **Question:** …
Nothing gated on an unknown may appear anywhere else in the answer.

## 7. Exclusions with reason
Requirements a reader might expect but that do NOT apply here, one line each:
name → reason (predicate false because …).

## 8. Next three actions
Concrete, ordered, imperative.

## 9. Caveat
> The AAFDID tool is an overview only; comply with the drop-down tabular notes
> and the full text of each cited Source. Check the AAFDID What's New page for
> changes: https://www.waru.edu/aafdid/Whats-New
````

Formatting rules:

1. No requirement may appear that is absent from the dataset. No dataset fact
   may be altered, rounded, or paraphrased into inexactness.
2. Every requirement row carries ≥1 citation. Zero-citation rows are invalid.
3. Unknown ≠ excluded: unknown fields route to §6, false predicates to §7.
4. If the dataset contains zero requirements for a requested pathway (e.g.,
   AoS), §4 says so explicitly rather than being left empty.



---

## Section 6: Pathway: Defense Business Systems

# Defense Business Systems (DBS)

Governing directive: **DoDI 5000.75**

Defense Business Systems: acquisition of business systems/capabilities supporting business operations, governed by 10 U.S.C. 2222 business process reengineering and enterprise architecture requirements.

No AAFDID overview page for DBS was captured in this extraction (see EXTRACTION_REPORT.md). Structurally, the DBS Statutory Requirements table shows execution phases Capability Need Identification -> Solution Analysis -> Functional Requirements & Acquisition Planning -> Acquisition Testing & Deployment -> Capability Support, gated by Authority to Proceed (ATP) decision points and Contract Award.

## Events in sequence

| # | Event | Kind | Decision authority |
| --- | --- | --- | --- |
| 0 | Solution Analysis ATP (`dbs.solution_analysis_atp`) | decision_point | — |
| 1 | Functional Requirements ATP (`dbs.functional_requirements_atp`) | decision_point | — |
| 2 | Acquisition ATP (`dbs.acquisition_atp`) | decision_point | — |
| 3 | Contract Award (`dbs.contract_award`) | milestone | — |
| 4 | Limited Deployment ATP(s) (`dbs.limited_deployment_atp`) | decision_point | — |
| 5 | Full Deployment ATP (`dbs.full_deployment_atp`) | decision_point | — |
| 6 | Capability Support ATP (`dbs.capability_support_atp`) | decision_point | — |

## Requirements at Solution Analysis ATP (`dbs.solution_analysis_atp`)

- [`req.dbs.business-enterprise-architecture`](requirements/req.dbs.business-enterprise-architecture.md) Business Enterprise Architecture — *statutory*
- [`req.dbs.capability-requirements`](requirements/req.dbs.capability-requirements.md) Capability Requirements — *statutory*

## Requirements at Functional Requirements ATP (`dbs.functional_requirements_atp`)

- [`req.dbs.business-process-reengineering`](requirements/req.dbs.business-process-reengineering.md) Business Process Reengineering — *statutory*

## Requirements at Acquisition ATP (`dbs.acquisition_atp`)

- [`req.dbs.cmo-certification`](requirements/req.dbs.cmo-certification.md) CMO Certification — *statutory*
- [`req.dbs.solution-approach-fulfills-market-research-analysis-of-alter`](requirements/req.dbs.solution-approach-fulfills-market-research-analysis-of-alter.md) Solution Approach (fulfills market research, analysis of alternatives, economic analysis) — *statutory*
- [`req.dbs.cybersecurity-strategy-for-mission-essential-and-mission-cri`](requirements/req.dbs.cybersecurity-strategy-for-mission-essential-and-mission-cri.md) Cybersecurity Strategy (for mission essential and mission critical IT) — *statutory*
- [`req.dbs.acquisition-strategy`](requirements/req.dbs.acquisition-strategy.md) Acquisition Strategy — *statutory*
- [`req.dbs.clinger-cohen-act-compliance-information-technology-manageme`](requirements/req.dbs.clinger-cohen-act-compliance-information-technology-manageme.md) Clinger-Cohen Act Compliance - Information Technology Management — *statutory*
- [`req.dbs.auditability-compliance`](requirements/req.dbs.auditability-compliance.md) Auditability Compliance — *statutory*

## Requirements at Contract Award (`dbs.contract_award`)

- [`req.dbs.clinger-cohen-act-compliance`](requirements/req.dbs.clinger-cohen-act-compliance.md) Clinger-Cohen Act Compliance — *statutory*

## Requirements at Limited Deployment ATP(s) (`dbs.limited_deployment_atp`)

- [`req.dbs.full-cca-compliance-at-first-limited-deployment-3-atp-confir`](requirements/req.dbs.full-cca-compliance-at-first-limited-deployment-3-atp-confir.md) Full CCA compliance at first Limited Deployment 3 ATP ; confirmation of compliance at additional ATPs — *statutory*

## Requirements at Full Deployment ATP (`dbs.full_deployment_atp`)

- [`req.dbs.confirmation-of-cca-compliance-initial-operational-test-and-`](requirements/req.dbs.confirmation-of-cca-compliance-initial-operational-test-and-.md) Confirmation of CCA compliance Initial Operational Test and Evaluation Report (for business systems on the DOT&E oversight list) — *statutory*

## Requirements at Capability Support ATP (`dbs.capability_support_atp`)

- [`req.dbs.capability-support-plan`](requirements/req.dbs.capability-support-plan.md) Capability Support Plan — *statutory*
- [`req.dbs.dot-e-report-on-iot-e-for-programs-on-dot-e-oversight-list`](requirements/req.dbs.dot-e-report-on-iot-e-for-programs-on-dot-e-oversight-list.md) DOT&E Report on IOT&E (for programs on DOT&E oversight list) — *statutory*
- [`req.dbs.test-and-evaluation-master-plan-for-programs-on-dot-e-oversi`](requirements/req.dbs.test-and-evaluation-master-plan-for-programs-on-dot-e-oversi.md) Test and Evaluation Master Plan (for programs on DOT&E oversight list) — *statutory*
- [`req.dbs.operational-test-plan-for-programs-on-dot-e-oversight-list`](requirements/req.dbs.operational-test-plan-for-programs-on-dot-e-oversight-list.md) Operational Test Plan (for programs on DOT&E oversight list) — *statutory*



---

## Section 7: Requirement: Business Enterprise Architecture (req.dbs.business-enterprise-architecture)

# req.dbs.business-enterprise-architecture — Business Enterprise Architecture

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.solution_analysis_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Capability Need Identification; decision point: Solution Analysis ATP.

## Plain language

Business Enterprise Architecture is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `10 U.S.C. § 2222` — Title 10 U.S.C. § 2222 <https://www.waru.edu/aafdid/DBS-Statutory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Business Enterprise Architecture

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 0 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `6b45794da393012b28f5dae93a99adb8ea24dd36983705b6642ce760671b96c3` · note_captured: true



---

## Section 8: Requirement: Capability Requirements (req.dbs.capability-requirements)

# req.dbs.capability-requirements — Capability Requirements

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.solution_analysis_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Capability Need Identification; decision point: Solution Analysis ATP.

## Plain language

Capability Requirements is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `10 U.S.C. § 2222` — Title 10 U.S.C. § 2222 <https://www.waru.edu/aafdid/DBS-Statutory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Capability Requirements

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 1 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `fbbeac00676a887300010a27cbd6c93acdb8a7dedabb06ec808be7861c2d9433` · note_captured: true



---

## Section 9: Requirement: Business Process Reengineering (req.dbs.business-process-reengineering)

# req.dbs.business-process-reengineering — Business Process Reengineering

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.functional_requirements_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Solution Analysis; decision point: Functional Requirements ATP.

## Plain language

Business Process Reengineering is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `10 U.S.C. § 2222` — Title 10 U.S.C. § 2222 <https://www.waru.edu/aafdid/DBS-Statutory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Business Process Reengineering

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 2 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `fd04b25c6999661a35b83cc3ee5a1454497b5da828e021ec1e5034e337afebe3` · note_captured: true



---

## Section 10: Requirement: CMO Certification (req.dbs.cmo-certification)

# req.dbs.cmo-certification — CMO Certification

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.acquisition_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Functional Requirements & Acquisition Planning; decision point: Acquisition ATP.

## Plain language

CMO Certification is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `10 U.S.C. § 2222` — Title 10 U.S.C. § 2222 <https://www.waru.edu/aafdid/DBS-Statutory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> CMO Certification

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 3 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `55e94cd57a5f5a3f4f92a2cd2eaed53e78985508665a30c1a974715369beec68` · note_captured: true



---

## Section 11: Requirement: Solution Approach (fulfills market research, analysis of alternatives, economic analysis) (req.dbs.solution-approach-fulfills-market-research-analysis-of-alter)

# req.dbs.solution-approach-fulfills-market-research-analysis-of-alter — Solution Approach (fulfills market research, analysis of alternatives, economic analysis)

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.acquisition_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Functional Requirements & Acquisition Planning; decision point: Acquisition ATP.

## Plain language

Solution Approach (fulfills market research, analysis of alternatives, economic analysis) is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `10 U.S.C. § 2222` — Title 10 U.S.C. § 2222 <https://www.waru.edu/aafdid/DBS-Statutory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Solution Approach (fulfills market research, analysis of alternatives, economic analysis)

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 4 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `bf40e58b8764692b742e0661683ca94e548caf5f408ca3c39563eef7f77866ce` · note_captured: true



---

## Section 12: Requirement: Cybersecurity Strategy (for mission essential and mission critical IT) (req.dbs.cybersecurity-strategy-for-mission-essential-and-mission-cri)

# req.dbs.cybersecurity-strategy-for-mission-essential-and-mission-cri — Cybersecurity Strategy (for mission essential and mission critical IT)

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.acquisition_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Functional Requirements & Acquisition Planning; decision point: Acquisition ATP.

## Plain language

Cybersecurity Strategy (for mission essential and mission critical IT) is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `Federal Information Security Modernization Act` — Federal Information Security Modernization Act <https://www.waru.edu/aafdid/DBS-Statutory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Cybersecurity Strategy (for mission essential and mission critical IT)

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 5 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `4956b36c088795ca0afb2adc7284948e332fce8b7c6a18d3017aaeaab2377711` · note_captured: true



---

## Section 13: Requirement: Acquisition Strategy (req.dbs.acquisition-strategy)

# req.dbs.acquisition-strategy — Acquisition Strategy

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.acquisition_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Functional Requirements & Acquisition Planning; decision point: Acquisition ATP.

## Plain language

Acquisition Strategy is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `10 U.S.C. § 2222` — Title 10 U.S.C. § 2222 <https://www.waru.edu/aafdid/DBS-Statutory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Acquisition Strategy

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 6 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `b7da4230c84524d29983db8b355b0c2b736fa86d607e692f6501bd7be8714d97` · note_captured: true



---

## Section 14: Requirement: Clinger-Cohen Act Compliance - Information Technology Management (req.dbs.clinger-cohen-act-compliance-information-technology-manageme)

# req.dbs.clinger-cohen-act-compliance-information-technology-manageme — Clinger-Cohen Act Compliance - Information Technology Management

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.acquisition_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Functional Requirements & Acquisition Planning; decision point: Acquisition ATP.

## Plain language

Clinger-Cohen Act Compliance - Information Technology Management is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `Title 40, Subtitle III (Division D, E)` — Title 40, Subtitle III (Division D, E) <https://www.waru.edu/aafdid/DBS-Statutory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Clinger-Cohen Act Compliance - Information Technology Management

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 7 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `eb5c5d3335451d577961b2b8853fbe7c6889887e109db37b5732b2979117a898` · note_captured: true



---

## Section 15: Requirement: Auditability Compliance (req.dbs.auditability-compliance)

# req.dbs.auditability-compliance — Auditability Compliance

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.acquisition_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Functional Requirements & Acquisition Planning; decision point: Acquisition ATP.

## Plain language

Auditability Compliance is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `10 U.S.C. § 2222` — Title 10 U.S.C. § 2222 <https://www.waru.edu/aafdid/DBS-Statutory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Auditability Compliance

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 8 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `b9a22cf640e2ffbfaff73962e23bf20b09a241ec40864beb0f531a3225a439ce` · note_captured: true



---

## Section 16: Requirement: Clinger-Cohen Act Compliance (req.dbs.clinger-cohen-act-compliance)

# req.dbs.clinger-cohen-act-compliance — Clinger-Cohen Act Compliance

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.contract_award |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Functional Requirements & Acquisition Planning; decision point: Contract Award.

## Plain language

Clinger-Cohen Act Compliance is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `Title 40, Subtitle III (Division D, E)` — Title 40, Subtitle III (Division D, E) <https://www.waru.edu/aafdid/DBS-Statutory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Clinger-Cohen Act Compliance

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 9 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `46ff906e89c2cb9dd6f433015e58e6fa03516057760856c76f3c767381aca652` · note_captured: true



---

## Section 17: Requirement: Full CCA compliance at first Limited Deployment 3 ATP ; confirmation of compliance at additional ATPs (req.dbs.full-cca-compliance-at-first-limited-deployment-3-atp-confir)

# req.dbs.full-cca-compliance-at-first-limited-deployment-3-atp-confir — Full CCA compliance at first Limited Deployment 3 ATP ; confirmation of compliance at additional ATPs

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.limited_deployment_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Functional Requirements & Acquisition Planning; decision point: Limited Deployment ATP(s).

## Plain language

Full CCA compliance at first Limited Deployment 3 ATP ; confirmation of compliance at additional ATPs is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `Title 40, Subtitle III (Division D, E)` — Title 40, Subtitle III (Division D, E) <https://www.waru.edu/aafdid/DBS-Statutory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Full CCA compliance at first Limited Deployment 3 ATP ; confirmation of compliance at additional ATPs

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 10 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `7e5060bd27ba864e5405b4cc7781dad18ca7f13e6ba14c6f921b6b1f8699dd70` · note_captured: true



---

## Section 18: Requirement: Confirmation of CCA compliance Initial Operational Test and Evaluation Report (for business systems on the DOT&E oversight list) (req.dbs.confirmation-of-cca-compliance-initial-operational-test-and-)

# req.dbs.confirmation-of-cca-compliance-initial-operational-test-and- — Confirmation of CCA compliance Initial Operational Test and Evaluation Report (for business systems on the DOT&E oversight list)

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.full_deployment_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Functional Requirements & Acquisition Planning; decision point: Full Deployment ATP.

## Plain language

Confirmation of CCA compliance Initial Operational Test and Evaluation Report (for business systems on the DOT&E oversight list) is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `Title 40, Subtitle III (Division D, E)` — Title 40, Subtitle III (Division D, E) <https://www.waru.edu/aafdid/DBS-Statutory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Confirmation of CCA compliance Initial Operational Test and Evaluation Report (for business systems on the DOT&E oversight list)

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 11 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `846e8a2ef0b08d1b126411fc54b080e220acec32784f4dc00bc0416678dfa77a` · note_captured: true



---

## Section 19: Requirement: Capability Support Plan (req.dbs.capability-support-plan)

# req.dbs.capability-support-plan — Capability Support Plan

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.capability_support_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Acquisition Testing & Deployment; decision point: Capability Support ATP.

## Plain language

Capability Support Plan is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `10 U.S.C. § 2222` — Title 10 U.S.C. § 2222 <https://www.waru.edu/aafdid/DBS-Statutory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Capability Support Plan

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 12 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `61bc60fefa793cb9a9c454250f0558341e6d0828bf6fd5bedd3b20d0d009b99a` · note_captured: true



---

## Section 20: Requirement: DOT&E Report on IOT&E (for programs on DOT&E oversight list) (req.dbs.dot-e-report-on-iot-e-for-programs-on-dot-e-oversight-list)

# req.dbs.dot-e-report-on-iot-e-for-programs-on-dot-e-oversight-list — DOT&E Report on IOT&E (for programs on DOT&E oversight list)

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.capability_support_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Acquisition Testing & Deployment; decision point: Capability Support ATP.

## Plain language

DOT&E Report on IOT&E (for programs on DOT&E oversight list) is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `10 U.S.C. § 139` — Title 10 U.S.C. § 139 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> DOT&E Report on IOT&E (for programs on DOT&E oversight list)

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 13 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `89151c108dabd0411d470c8a3fbbda013664903a2791b8752e9063d28d4eb0a0` · note_captured: true



---

## Section 21: Requirement: Test and Evaluation Master Plan (for programs on DOT&E oversight list) (req.dbs.test-and-evaluation-master-plan-for-programs-on-dot-e-oversi)

# req.dbs.test-and-evaluation-master-plan-for-programs-on-dot-e-oversi — Test and Evaluation Master Plan (for programs on DOT&E oversight list)

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.capability_support_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Acquisition Testing & Deployment; decision point: Capability Support ATP.

## Plain language

Test and Evaluation Master Plan (for programs on DOT&E oversight list) is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `10 U.S.C. § 139` — Title 10 U.S.C. § 139 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Test and Evaluation Master Plan (for programs on DOT&E oversight list)

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 14 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `4f5790f5c876173185d6f49443558ebeaf2036d1515214b16f9c99df40a283d8` · note_captured: true



---

## Section 22: Requirement: Operational Test Plan (for programs on DOT&E oversight list) (req.dbs.operational-test-plan-for-programs-on-dot-e-oversight-list)

# req.dbs.operational-test-plan-for-programs-on-dot-e-oversight-list — Operational Test Plan (for programs on DOT&E oversight list)

| Field | Value |
| --- | --- |
| Pathways | dbs |
| Events | dbs.capability_support_atp |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Execution phase: Acquisition Testing & Deployment; decision point: Capability Support ATP.

## Plain language

Operational Test Plan (for programs on DOT&E oversight list) is a statutory information/document requirement under the Defense Business Systems (DBS) pathway.

## Sources

- Current: `10 U.S.C. § 139` — Title 10 U.S.C. § 139 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Operational Test Plan (for programs on DOT&E oversight list)

---

Provenance: [https://www.waru.edu/aafdid/DBS-Statutory-Requirements](https://www.waru.edu/aafdid/DBS-Statutory-Requirements) · table "DBS — Statutory Requirements"
· row 15 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `4adbf37962277b2fb34a7481757f45f1e76512e45bdb42198e27d38930ecb99d` · note_captured: true
