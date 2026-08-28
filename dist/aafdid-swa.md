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


# Software Acquisition reference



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

## Section 6: Pathway: Software Acquisition

# Software Acquisition (SWA)

Governing directive: **DoDI 5000.87**

DoDI 5000.87 Overview. The Software Acquisition Pathway (SWP) is authorized pursuant to FY20 National Defense Authorization Act (NDAA) Section 800 that directs SWP programs are not to be treated as MDAPs, and is intended to balance speed with rigor: (3) TREATMENT NOT AS MAJOR DEFENSE ACQUISITION PROGRAM.— Software acquired or developed using the authority under this section shall not be treated as a major defense acquisition program for purposes of section 2430 of title 10, United States Code, or Department of Defense Directive 5000.01 without the specific direction of the Under Secretary of Defense for Acquisition and Sustainment or a Senior Acquisition Executive. SWP values working software over comprehensive documentation but requires proper planning and coordination of strategies and designs commensurate with size and risk. Documentation isn't developed for compliance purposes to pass the next milestone (as there are none in the SWP), but rather to proceed with managed risk and continuous improvement throughout development.

DoDI 5000.87 Statutory Requirements. The Software Pathway intent is to reduce bureaucracy to maximize taxpayer investment and accelerate capability to our Warfighters. In turn, the desire approached is to reduce the documentation requirements and focus the program's efforts on planning and producing working software to enable rapid and continuous delivery. It is recognized that there are some statutory and regulatory information requirements that must be met such as a Component cost position, cybersecurity strategy, or bandwidth requirements review. (Note: a hybrid pathway adoption may require statutory requirements for associated hardware of the parent program). However, we take the view that many of the statutory requirements are information requirements that can be included in the Acquisition Strategy and not as stand-alone documents. (The team has not assessed the distinction between application and embedded software acquisition/pathway use wherein certain safety requirements may apply; e.g., nuclear surety.) DoDI 5000.87 Regulatory Requirements. Regulatory documents should be developed only if deemed essential to program execution. Some document content will be combined. Many regulatory information requirements are covered in the CNS, User Agreement, Acquisition Strategy, and Cost Estimates. Some regulatory information may still be required on a case by case basis, based on capabilities being delivered (e.g., waveform assessment if delivering new or modified signal formats). Decision Authorities as have discretion in the regulatory arena on what to require and when to require it.

## Events in sequence

| # | Event | Kind | Decision authority |
| --- | --- | --- | --- |
| 0 | Entering the Planning Phase (`swa.entering_planning_phase`) | phase_entry | — |
| 1 | Entering the Execution Phase (`swa.entering_execution_phase`) | phase_entry | — |
| 2 | During the Execution Phase (`swa.during_execution_phase`) | recurring | — |
| 3 | Each Decision Point (`swa.each_decision_point`) | conditional | DA |

## Requirements at Entering the Planning Phase (`swa.entering_planning_phase`)

- [`req.swa.acquisition-decision-memorandum-adm-signed-by-decision-autho`](requirements/req.swa.acquisition-decision-memorandum-adm-signed-by-decision-autho.md) Acquisition Decision Memorandum (ADM) signed by Decision Authority authorizing use of SWP — *regulatory*
- [`req.swa.draft-capability-needs-statement`](requirements/req.swa.draft-capability-needs-statement.md) Draft Capability Needs Statement — *regulatory*

## Requirements at Entering the Execution Phase (`swa.entering_execution_phase`)

- [`req.swa.acquisition-strategy-acquisition-approach-risk-management-bu`](requirements/req.swa.acquisition-strategy-acquisition-approach-risk-management-bu.md) Acquisition Strategy (acquisition approach, risk management, business strategy, contract strategy, IP strategy, logistics/sustainment, etc.) — *mixed*
- [`req.swa.bandwidth-requirements-review-part-of-isp-or-other-related-d`](requirements/req.swa.bandwidth-requirements-review-part-of-isp-or-other-related-d.md) Bandwidth Requirements Review (part of ISP or other related document) — *mixed*
- [`req.swa.capability-needs-statement`](requirements/req.swa.capability-needs-statement.md) Capability Needs Statement — *regulatory*
- [`req.swa.clinger-cohen-act-cca-compliance-see-cca-table`](requirements/req.swa.clinger-cohen-act-cca-compliance-see-cca-table.md) Clinger Cohen Act (CCA) Compliance (see CCA table) — *statutory*
- [`req.swa.cost-analysis-requirements-document`](requirements/req.swa.cost-analysis-requirements-document.md) Cost Analysis Requirements Document — *regulatory*
- [`req.swa.cybersecurity-strategy-may-be-part-of-acquisition-strategy-o`](requirements/req.swa.cybersecurity-strategy-may-be-part-of-acquisition-strategy-o.md) Cybersecurity Strategy (may be part of Acquisition Strategy or standalone document) — *statutory*
- [`req.swa.intellectual-property-strategy-may-be-part-of-acquisition-st`](requirements/req.swa.intellectual-property-strategy-may-be-part-of-acquisition-st.md) Intellectual Property Strategy (may be part of Acquisition Strategy) — *regulatory*
- [`req.swa.market-research-part-of-acquisition-strategy`](requirements/req.swa.market-research-part-of-acquisition-strategy.md) Market Research (Part of Acquisition Strategy) — *regulatory*
- [`req.swa.product-support-strategy-including-business-case-analysis-ma`](requirements/req.swa.product-support-strategy-including-business-case-analysis-ma.md) Product Support Strategy including Business Case Analysis (may be part of Acquisition Strategy) — *regulatory*
- [`req.swa.program-cost-estimate-and-independent-cost-estimate`](requirements/req.swa.program-cost-estimate-and-independent-cost-estimate.md) Program Cost Estimate and Independent Cost Estimate — *unspecified*
- [`req.swa.test-strategy-may-be-part-of-acquisition-strategy`](requirements/req.swa.test-strategy-may-be-part-of-acquisition-strategy.md) Test Strategy (may be part of Acquisition Strategy) — *regulatory*
- [`req.swa.user-agreement`](requirements/req.swa.user-agreement.md) User Agreement — *regulatory*

## Requirements at During the Execution Phase (`swa.during_execution_phase`)

- [`req.swa.clinger-cohen-act-cca-compliance-see-cca-table-2`](requirements/req.swa.clinger-cohen-act-cca-compliance-see-cca-table-2.md) Clinger Cohen Act (CCA) Compliance (see CCA table) — *statutory*
- [`req.swa.contractor-business-data-report-ctrs-with-250m`](requirements/req.swa.contractor-business-data-report-ctrs-with-250m.md) Contractor Business Data Report (CTRs with $250M) — *regulatory*
- [`req.swa.contractor-cost-data-report-100m-contracts`](requirements/req.swa.contractor-cost-data-report-100m-contracts.md) Contractor Cost Data Report ($100M+ contracts) — *regulatory*
- [`req.swa.core-logistics-determination-cld-core-logistics-and-sustaini`](requirements/req.swa.core-logistics-determination-cld-core-logistics-and-sustaini.md) Core Logistics Determination (CLD)/Core Logistics and Sustaining Workloads Estimate (CLSWE) — *statutory*
- [`req.swa.dot-e-report-on-initial-operational-test-and-evaluation-iot-`](requirements/req.swa.dot-e-report-on-initial-operational-test-and-evaluation-iot-.md) DOT&E Report on Initial Operational Test and Evaluation (IOT&E) — *statutory*
- [`req.swa.maintenance-and-repair-parts-data-report-100m-programs`](requirements/req.swa.maintenance-and-repair-parts-data-report-100m-programs.md) Maintenance and Repair Parts Data Report ($100M+ Programs) — *regulatory*
- [`req.swa.operational-test-plan`](requirements/req.swa.operational-test-plan.md) Operational Test Plan — *statutory*
- [`req.swa.periodic-updates-to-cost-estimate-and-card`](requirements/req.swa.periodic-updates-to-cost-estimate-and-card.md) Periodic updates to cost estimate and CARD — *regulatory*
- [`req.swa.periodic-updates-to-strategies-acquisition-contracting-test-`](requirements/req.swa.periodic-updates-to-strategies-acquisition-contracting-test-.md) Periodic updates to strategies (acquisition, contracting, test, cybersecurity, IP, product support) — *mixed*
- [`req.swa.post-implementation-review`](requirements/req.swa.post-implementation-review.md) Post Implementation Review — *statutory*
- [`req.swa.product-roadmap-or-equivalent`](requirements/req.swa.product-roadmap-or-equivalent.md) Product Roadmap or equivalent — *regulatory*
- [`req.swa.program-backlog-or-equivalent`](requirements/req.swa.program-backlog-or-equivalent.md) Program Backlog or equivalent — *regulatory*
- [`req.swa.program-metrics`](requirements/req.swa.program-metrics.md) Program Metrics — *regulatory*
- [`req.swa.semi-annual-data-reporting-to-ousd-a-s`](requirements/req.swa.semi-annual-data-reporting-to-ousd-a-s.md) Semi-Annual Data Reporting to OUSD(A&S) — *regulatory*
- [`req.swa.software-resources-data-report-100m-programs`](requirements/req.swa.software-resources-data-report-100m-programs.md) Software Resources Data Report ($100M+ Programs) — *regulatory*
- [`req.swa.system-architecture`](requirements/req.swa.system-architecture.md) System Architecture — *regulatory*
- [`req.swa.technical-data-report-100m-programs`](requirements/req.swa.technical-data-report-100m-programs.md) Technical Data Report ($100M+ Programs) — *regulatory*
- [`req.swa.value-assessment-at-least-annually`](requirements/req.swa.value-assessment-at-least-annually.md) Value Assessment (at least annually) — *regulatory*

## Requirements at Each Decision Point (`swa.each_decision_point`)

- [`req.swa.program-protection-plan`](requirements/req.swa.program-protection-plan.md) Program Protection Plan — *regulatory*



---

## Section 7: Requirement: Conduct an analysis of alternatives (req.swa.conduct-an-analysis-of-alternatives)

# req.swa.conduct-an-analysis-of-alternatives — Conduct an analysis of alternatives

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Software Acquisition programs subject to CCA determination.

## Plain language

Conduct an analysis of alternatives — a Clinger-Cohen Act compliance action, evidenced by Acquisition Strategy (Business Strategy section).

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: Acquisition Strategy (Business Strategy section)

## Excerpt (verbatim)

> Acquisition Strategy (Business Strategy section)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance](https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance) · table "CCA Compliance"
· row 0 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `4e85b607e015b57fbb603c007a49f5d8510e64b924924d855e40a6df6d3757e9` · note_captured: true



---

## Section 8: Requirement: Conduct an economic analysis that includes a calculation of the return on investment; or for non-AIS programs, conduct a life-cycle cost estimate. (req.swa.conduct-an-economic-analysis-that-includes-a-calculation-of-)

# req.swa.conduct-an-economic-analysis-that-includes-a-calculation-of- — Conduct an economic analysis that includes a calculation of the return on investment; or for non-AIS programs, conduct a life-cycle cost estimate.

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Software Acquisition programs subject to CCA determination.

## Plain language

Conduct an economic analysis that includes a calculation of the return on investment; or for non-AIS programs, conduct a life-cycle cost estimate. — a Clinger-Cohen Act compliance action, evidenced by Component Cost Estimate, Component Cost Position.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: Component Cost Estimate, Component Cost Position

## Excerpt (verbatim)

> Component Cost Estimate, Component Cost Position

---

Provenance: [https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance](https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance) · table "CCA Compliance"
· row 1 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `88ec648f55a74917777e5f34187aac58a28548fa7f33dcd79a76cc4124ee1208` · note_captured: true



---

## Section 9: Requirement: Determination that the acquisition supports core, priority functions of the DoD. (req.swa.determination-that-the-acquisition-supports-core-priority-fu)

# req.swa.determination-that-the-acquisition-supports-core-priority-fu — Determination that the acquisition supports core, priority functions of the DoD.

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Software Acquisition programs subject to CCA determination.

## Plain language

Determination that the acquisition supports core, priority functions of the DoD. — a Clinger-Cohen Act compliance action, evidenced by Capability Needs Statement (Capabilities section).

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: Capability Needs Statement (Capabilities section)

## Excerpt (verbatim)

> Capability Needs Statement (Capabilities section)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance](https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance) · table "CCA Compliance"
· row 2 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `e1a71cea9ef27b86afb4f98e6aa55b289d6d7b7ade71534a27e1f8822c5f5433` · note_captured: true



---

## Section 10: Requirement: Determine that no private sector or government source can better support the function (req.swa.determine-that-no-private-sector-or-government-source-can-be)

# req.swa.determine-that-no-private-sector-or-government-source-can-be — Determine that no private sector or government source can better support the function

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Software Acquisition programs subject to CCA determination.

## Plain language

Determine that no private sector or government source can better support the function — a Clinger-Cohen Act compliance action, evidenced by Acquisition Strategy.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: Acquisition Strategy

## Excerpt (verbatim)

> Acquisition Strategy

---

Provenance: [https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance](https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance) · table "CCA Compliance"
· row 3 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `38187f032779f877fb106968254ae31e46bc29c2b0337d66ccbcd829ad46dc81` · note_captured: true



---

## Section 11: Requirement: Develop clearly established measures and accountability for program progress. (req.swa.develop-clearly-established-measures-and-accountability-for-)

# req.swa.develop-clearly-established-measures-and-accountability-for- — Develop clearly established measures and accountability for program progress.

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Software Acquisition programs subject to CCA determination.

## Plain language

Develop clearly established measures and accountability for program progress. — a Clinger-Cohen Act compliance action, evidenced by Acquisition Strategy (Program Metrics, Value Assessment).

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: Acquisition Strategy (Program Metrics, Value Assessment)

## Excerpt (verbatim)

> Acquisition Strategy (Program Metrics, Value Assessment)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance](https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance) · table "CCA Compliance"
· row 4 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `0200868375193b198818aa21948151797af95fdff97e47d54179d22170856562` · note_captured: true



---

## Section 12: Requirement: Ensure that the acquisition is consistent with the DoD Information Enterprise policies and architecture, to include relevant standards. (req.swa.ensure-that-the-acquisition-is-consistent-with-the-dod-infor)

# req.swa.ensure-that-the-acquisition-is-consistent-with-the-dod-infor — Ensure that the acquisition is consistent with the DoD Information Enterprise policies and architecture, to include relevant standards.

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Software Acquisition programs subject to CCA determination.

## Plain language

Ensure that the acquisition is consistent with the DoD Information Enterprise policies and architecture, to include relevant standards. — a Clinger-Cohen Act compliance action, evidenced by System Architecture.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: System Architecture

## Excerpt (verbatim)

> System Architecture

---

Provenance: [https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance](https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance) · table "CCA Compliance"
· row 5 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `f91b1ed0941cd465dec7ca6839a693353863cee860e157a1fa29aeb59130d19c` · note_captured: true



---

## Section 13: Requirement: Ensure that the program has a Cybersecurity Strategy that is consistent with DoD policies, standards and architectures, to include relevant standards. (req.swa.ensure-that-the-program-has-a-cybersecurity-strategy-that-is)

# req.swa.ensure-that-the-program-has-a-cybersecurity-strategy-that-is — Ensure that the program has a Cybersecurity Strategy that is consistent with DoD policies, standards and architectures, to include relevant standards.

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Software Acquisition programs subject to CCA determination.

## Plain language

Ensure that the program has a Cybersecurity Strategy that is consistent with DoD policies, standards and architectures, to include relevant standards. — a Clinger-Cohen Act compliance action, evidenced by Cybersecurity Strategy.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: Cybersecurity Strategy

## Excerpt (verbatim)

> Cybersecurity Strategy

---

Provenance: [https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance](https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance) · table "CCA Compliance"
· row 6 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `076608aba6a48bb1c6caa197401d9cf77787e8868bb7e4ad458d3d0e0dc69959` · note_captured: true



---

## Section 14: Requirement: Ensure, to the maximum extent practicable, (1) modular contracting has been used, and (2) the program is being implemented in phased, successive increments, each of which meets part of the mission need and delivers measurable benefit, independent of.... (req.swa.ensure-to-the-maximum-extent-practicable-1-modular-contracti)

# req.swa.ensure-to-the-maximum-extent-practicable-1-modular-contracti — Ensure, to the maximum extent practicable, (1) modular contracting has been used, and (2) the program is being implemented in phased, successive increments, each of which meets part of the mission need and delivers measurable benefit, independent of....

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Software Acquisition programs subject to CCA determination.

## Plain language

Ensure, to the maximum extent practicable, (1) modular contracting has been used, and (2) the program is being implemented in phased, successive increments, each of which meets part of the mission need and delivers measurable benefit, independent of.... — a Clinger-Cohen Act compliance action, evidenced by Acquisition Strategy (Contracting Strategy section).

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: Acquisition Strategy (Contracting Strategy section)

## Excerpt (verbatim)

> Acquisition Strategy (Contracting Strategy section)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance](https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance) · table "CCA Compliance"
· row 7 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `36f1f2f02e5c492ff254102fe8e0b4be72f3af55f49f4d124cb944f342ded7e8` · note_captured: true



---

## Section 15: Requirement: Establish outcome-based performance measures linked to strategic goals (req.swa.establish-outcome-based-performance-measures-linked-to-strat)

# req.swa.establish-outcome-based-performance-measures-linked-to-strat — Establish outcome-based performance measures linked to strategic goals

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Software Acquisition programs subject to CCA determination.

## Plain language

Establish outcome-based performance measures linked to strategic goals — a Clinger-Cohen Act compliance action, evidenced by Capability Needs Statement (Performance Attributes section).

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: Capability Needs Statement (Performance Attributes section)

## Excerpt (verbatim)

> Capability Needs Statement (Performance Attributes section)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance](https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance) · table "CCA Compliance"
· row 8 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `bc86ae98e6cc932832bd1f477cf0bd278ebab1b029d0ce8420b0a9dc57946248` · note_captured: true



---

## Section 16: Requirement: Redesign the processes that the system supports to reduce costs, improve effectiveness and maximize the use of (req.swa.redesign-the-processes-that-the-system-supports-to-reduce-co)

# req.swa.redesign-the-processes-that-the-system-supports-to-reduce-co — Redesign the processes that the system supports to reduce costs, improve effectiveness and maximize the use of

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Software Acquisition programs subject to CCA determination.

## Plain language

Redesign the processes that the system supports to reduce costs, improve effectiveness and maximize the use of — a Clinger-Cohen Act compliance action, evidenced by Capability Needs Statement (Program Summary section).

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: Capability Needs Statement (Program Summary section)

## Excerpt (verbatim)

> Capability Needs Statement (Program Summary section)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance](https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance) · table "CCA Compliance"
· row 9 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `5624fb038e00b4238a5e59d11ea1bbfe96a52623db1cf0d5bc74720ba7a80311` · note_captured: true



---

## Section 17: Requirement: Register Mission-Critical and Mission-Essential systems with the DoD CIO. (req.swa.register-mission-critical-and-mission-essential-systems-with)

# req.swa.register-mission-critical-and-mission-essential-systems-with — Register Mission-Critical and Mission-Essential systems with the DoD CIO.

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Software Acquisition programs subject to CCA determination.

## Plain language

Register Mission-Critical and Mission-Essential systems with the DoD CIO. — a Clinger-Cohen Act compliance action, evidenced by DoD Information Technology Portfolio Repository.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: DoD Information Technology Portfolio Repository

## Excerpt (verbatim)

> DoD Information Technology Portfolio Repository

---

Provenance: [https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance](https://www.waru.edu/aafdid/SWA-Clinger-Cohen-Act-Compliance) · table "CCA Compliance"
· row 10 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `6f8b9755956e9e45a019ff60a00b7b59fca48c9ee490e85346a77a5e6f6e6f88` · note_captured: true



---

## Section 18: Requirement: Program Protection Plan (req.swa.program-protection-plan)

# req.swa.program-protection-plan — Program Protection Plan

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.each_decision_point |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Each Decision Point. Type: Regulatory.

## Plain language

Program Protection Plan is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.83` — DoDI 5000.83 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Program Protection Plan

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 0 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `e0a50e9c47562831c367b24c95c09d4408ac4e190f1ede084f1564c291b06b02` · note_captured: true



---

## Section 19: Requirement: Acquisition Decision Memorandum (ADM) signed by Decision Authority authorizing use of SWP (req.swa.acquisition-decision-memorandum-adm-signed-by-decision-autho)

# req.swa.acquisition-decision-memorandum-adm-signed-by-decision-autho — Acquisition Decision Memorandum (ADM) signed by Decision Authority authorizing use of SWP

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.entering_planning_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Entering the Planning Phase. Type: Regulatory.

## Plain language

Acquisition Decision Memorandum (ADM) signed by Decision Authority authorizing use of SWP is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Acquisition Decision Memorandum (ADM) signed by Decision Authority authorizing use of SWP

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 1 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `249ff0c80585c74d06fc22845f8b458894457314dd8e1165acd951e1e7b025db` · note_captured: true



---

## Section 20: Requirement: Draft Capability Needs Statement (req.swa.draft-capability-needs-statement)

# req.swa.draft-capability-needs-statement — Draft Capability Needs Statement

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.entering_planning_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Entering the Planning Phase. Type: Regulatory.

## Plain language

Draft Capability Needs Statement is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Draft Capability Needs Statement

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 2 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `012370fbcbeb42deff09c4e800a746d3ad2abc3e4efe3c61a80ffa1faecb58d0` · note_captured: true



---

## Section 21: Requirement: Acquisition Strategy (acquisition approach, risk management, business strategy, contract strategy, IP strategy, logistics/sustainment, etc.) (req.swa.acquisition-strategy-acquisition-approach-risk-management-bu)

# req.swa.acquisition-strategy-acquisition-approach-risk-management-bu — Acquisition Strategy (acquisition approach, risk management, business strategy, contract strategy, IP strategy, logistics/sustainment, etc.)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.entering_execution_phase |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Entering the Execution Phase. Type: Statutory for major programs (> ACAT II) Regulatory for others.

## Plain language

Acquisition Strategy (acquisition approach, risk management, business strategy, contract strategy, IP strategy, logistics/sustainment, etc.) is a mixed statutory/regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Acquisition Strategy (acquisition approach, risk management, business strategy, contract strategy, IP strategy, logistics/sustainment, etc.)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 3 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `f20e082f1c2ca71907c1bc616c5df88d4abaf0adbb725895fa1a150e0802411b` · note_captured: true



---

## Section 22: Requirement: Bandwidth Requirements Review (part of ISP or other related document) (req.swa.bandwidth-requirements-review-part-of-isp-or-other-related-d)

# req.swa.bandwidth-requirements-review-part-of-isp-or-other-related-d — Bandwidth Requirements Review (part of ISP or other related document)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.entering_execution_phase |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Entering the Execution Phase. Type: Statutory for programs (> ACAT II) Regulatory for Others.

## Plain language

Bandwidth Requirements Review (part of ISP or other related document) is a mixed statutory/regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `P.L. 110-417 § 1047` — Public Law 110-417 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Bandwidth Requirements Review (part of ISP or other related document)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 4 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `3d20710407d70a2c076f7873d488541aa1353daf13975936fc0ff6b442ce751d` · note_captured: true



---

## Section 23: Requirement: Capability Needs Statement (req.swa.capability-needs-statement)

# req.swa.capability-needs-statement — Capability Needs Statement

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.entering_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Entering the Execution Phase. Type: Regulatory.

## Plain language

Capability Needs Statement is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Capability Needs Statement

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 5 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `fae7b4c6ac22328f007aa0fbf1cf5c7f00e0ee4d5703d9f769a9932d5c9b2836` · note_captured: true



---

## Section 24: Requirement: Clinger Cohen Act (CCA) Compliance (see CCA table) (req.swa.clinger-cohen-act-cca-compliance-see-cca-table)

# req.swa.clinger-cohen-act-cca-compliance-see-cca-table — Clinger Cohen Act (CCA) Compliance (see CCA table)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.entering_execution_phase |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Entering the Execution Phase. Type: Statutory.

## Plain language

Clinger Cohen Act (CCA) Compliance (see CCA table) is a statutory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.82` — DoDI 5000.82 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Clinger Cohen Act (CCA) Compliance (see CCA table)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 6 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `47c9526c80f06150243f42d39dfe29f0c5c530dd5793679e11a65a5d80f0e1dd` · note_captured: true



---

## Section 25: Requirement: Cost Analysis Requirements Document (req.swa.cost-analysis-requirements-document)

# req.swa.cost-analysis-requirements-document — Cost Analysis Requirements Document

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.entering_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Entering the Execution Phase. Type: Regulatory.

## Plain language

Cost Analysis Requirements Document is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Cost Analysis Requirements Document

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 7 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `5ea06103b7d081fb7a536eca7887cb3bb45aa41bf0e96c36d90e2e87d8bb7747` · note_captured: true



---

## Section 26: Requirement: Cybersecurity Strategy (may be part of Acquisition Strategy or standalone document) (req.swa.cybersecurity-strategy-may-be-part-of-acquisition-strategy-o)

# req.swa.cybersecurity-strategy-may-be-part-of-acquisition-strategy-o — Cybersecurity Strategy (may be part of Acquisition Strategy or standalone document)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.entering_execution_phase |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Entering the Execution Phase. Type: Statutory for Mission Critical and Mission Essential IT programs.

## Plain language

Cybersecurity Strategy (may be part of Acquisition Strategy or standalone document) is a statutory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `40 U.S.C. § 1131` — Title 40 U.S.C. § 1131 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Cybersecurity Strategy (may be part of Acquisition Strategy or standalone document)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 8 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `5d2305d537e61b7466598957f294137dafef99c357e30aa8a639f31cbb78b38a` · note_captured: true



---

## Section 27: Requirement: Intellectual Property Strategy (may be part of Acquisition Strategy) (req.swa.intellectual-property-strategy-may-be-part-of-acquisition-st)

# req.swa.intellectual-property-strategy-may-be-part-of-acquisition-st — Intellectual Property Strategy (may be part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.entering_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Entering the Execution Phase. Type: Regulatory.

## Plain language

Intellectual Property Strategy (may be part of Acquisition Strategy) is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Intellectual Property Strategy (may be part of Acquisition Strategy)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 9 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `916b8e883d3305d26da94212bfc21c6926c41ea0c7de471e4afb1b68962c05c7` · note_captured: true



---

## Section 28: Requirement: Market Research (Part of Acquisition Strategy) (req.swa.market-research-part-of-acquisition-strategy)

# req.swa.market-research-part-of-acquisition-strategy — Market Research (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.entering_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Entering the Execution Phase. Type: Regulatory.

## Plain language

Market Research (Part of Acquisition Strategy) is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `10 U.S.C. § 3453` — Title 10 U.S.C. § 3453 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2377`
- Current: `41 U.S.C. § 3306` — Title 41 U.S.C. § 3306 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Market Research (Part of Acquisition Strategy)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 10 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `0410c066009ce0207e0a63eddbd945ac6556df59078149f1346470508fd27f60` · note_captured: true



---

## Section 29: Requirement: Product Support Strategy including Business Case Analysis (may be part of Acquisition Strategy) (req.swa.product-support-strategy-including-business-case-analysis-ma)

# req.swa.product-support-strategy-including-business-case-analysis-ma — Product Support Strategy including Business Case Analysis (may be part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.entering_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Entering the Execution Phase. Type: Regulatory.

## Plain language

Product Support Strategy including Business Case Analysis (may be part of Acquisition Strategy) is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Product Support Strategy including Business Case Analysis (may be part of Acquisition Strategy)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 11 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `ece48d36e3b645b5148f50e90431497a8a3537f4ec558fc36d656c9839dba41a` · note_captured: true



---

## Section 30: Requirement: Program Cost Estimate and Independent Cost Estimate (req.swa.program-cost-estimate-and-independent-cost-estimate)

# req.swa.program-cost-estimate-and-independent-cost-estimate — Program Cost Estimate and Independent Cost Estimate

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.entering_execution_phase |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Entering the Execution Phase. Type: CAPE ICE for programs > ACAT II unless delegated.

## Plain language

Program Cost Estimate and Independent Cost Estimate is an information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>
- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Program Cost Estimate and Independent Cost Estimate

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 12 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `ea5ba1da31afd8b9926ce39f715f3f8c5a4767a31521ab6da18645c654535edc` · note_captured: true



---

## Section 31: Requirement: Test Strategy (may be part of Acquisition Strategy) (req.swa.test-strategy-may-be-part-of-acquisition-strategy)

# req.swa.test-strategy-may-be-part-of-acquisition-strategy — Test Strategy (may be part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.entering_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Entering the Execution Phase. Type: Regulatory Programs on DOT&E Oversight list may require a TEMP.

## Plain language

Test Strategy (may be part of Acquisition Strategy) is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Test Strategy (may be part of Acquisition Strategy)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 13 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `adc3dd119add8540c38a29325bec4e5bff1c3b188ce7fef77000fdad6a660f99` · note_captured: true



---

## Section 32: Requirement: User Agreement (req.swa.user-agreement)

# req.swa.user-agreement — User Agreement

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.entering_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: Entering the Execution Phase. Type: Regulatory.

## Plain language

User Agreement is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> User Agreement

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 14 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `08f7b17c1b1237a37cefcf14ab36dd97e71f1005abec358dfc376d1fd51cc587` · note_captured: true



---

## Section 33: Requirement: Clinger Cohen Act (CCA) Compliance (see CCA table) (req.swa.clinger-cohen-act-cca-compliance-see-cca-table-2)

# req.swa.clinger-cohen-act-cca-compliance-see-cca-table-2 — Clinger Cohen Act (CCA) Compliance (see CCA table)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Statutory.

## Plain language

Clinger Cohen Act (CCA) Compliance (see CCA table) is a statutory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.82` — DoDI 5000.82 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Clinger Cohen Act (CCA) Compliance (see CCA table)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 15 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `a1f3e5738488286a453b2c7cb37835eb77be189de4032deb5186e4cd80e3a2af` · note_captured: true



---

## Section 34: Requirement: Contractor Business Data Report (CTRs with $250M) (req.swa.contractor-business-data-report-ctrs-with-250m)

# req.swa.contractor-business-data-report-ctrs-with-250m — Contractor Business Data Report (CTRs with $250M)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Regulatory.

## Plain language

Contractor Business Data Report (CTRs with $250M) is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Contractor Business Data Report (CTRs with $250M)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 16 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `7ae1613f6273ae374f031473a90d60e413221949e07bd6b575fc2f8b3af67af6` · note_captured: true



---

## Section 35: Requirement: Contractor Cost Data Report ($100M+ contracts) (req.swa.contractor-cost-data-report-100m-contracts)

# req.swa.contractor-cost-data-report-100m-contracts — Contractor Cost Data Report ($100M+ contracts)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Regulatory.

## Plain language

Contractor Cost Data Report ($100M+ contracts) is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Contractor Cost Data Report ($100M+ contracts)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 17 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `3b45cb57b67ba25860a850dd427397c06674d5ef75de88bbdb0b61ded756851d` · note_captured: true



---

## Section 36: Requirement: Core Logistics Determination (CLD)/Core Logistics and Sustaining Workloads Estimate (CLSWE) (req.swa.core-logistics-determination-cld-core-logistics-and-sustaini)

# req.swa.core-logistics-determination-cld-core-logistics-and-sustaini — Core Logistics Determination (CLD)/Core Logistics and Sustaining Workloads Estimate (CLSWE)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Statutory for programs with “software maintenance".

## Plain language

Core Logistics Determination (CLD)/Core Logistics and Sustaining Workloads Estimate (CLSWE) is a statutory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `10 U.S.C. § 2464` — Title 10 U.S.C. § 2464 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Core Logistics Determination (CLD)/Core Logistics and Sustaining Workloads Estimate (CLSWE)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 18 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `a282ec2553de0fb4cb6070dfb3564913842f3068dd23c28b80059e4fcd6ee67d` · note_captured: true



---

## Section 37: Requirement: DOT&E Report on Initial Operational Test and Evaluation (IOT&E) (req.swa.dot-e-report-on-initial-operational-test-and-evaluation-iot-)

# req.swa.dot-e-report-on-initial-operational-test-and-evaluation-iot- — DOT&E Report on Initial Operational Test and Evaluation (IOT&E)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Statutory for programs on the DOT&E Oversight List.

## Plain language

DOT&E Report on Initial Operational Test and Evaluation (IOT&E) is a statutory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `10 U.S.C. § 4171` — Title 10 U.S.C. § 4171 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2399`
- Current: `10 U.S.C. § 139` — Title 10 U.S.C. § 139 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> DOT&E Report on Initial Operational Test and Evaluation (IOT&E)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 19 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `535d2ca1df9f71ee6a8dc1541fe30e3611d68788ee023c5ae2a7aa0ec9fcbb65` · note_captured: true



---

## Section 38: Requirement: Maintenance and Repair Parts Data Report ($100M+ Programs) (req.swa.maintenance-and-repair-parts-data-report-100m-programs)

# req.swa.maintenance-and-repair-parts-data-report-100m-programs — Maintenance and Repair Parts Data Report ($100M+ Programs)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Regulatory.

## Plain language

Maintenance and Repair Parts Data Report ($100M+ Programs) is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Maintenance and Repair Parts Data Report ($100M+ Programs)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 20 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `4b37494dd642cd921be0ddc31c175bdfe3a13ef96fa7a3c9d5be90b9fb677515` · note_captured: true



---

## Section 39: Requirement: Operational Test Plan (req.swa.operational-test-plan)

# req.swa.operational-test-plan — Operational Test Plan

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Statutory for programs on the DOT&E Oversight List.

## Plain language

Operational Test Plan is a statutory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `10 U.S.C. § 4171` — Title 10 U.S.C. § 4171 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2399`

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Operational Test Plan

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 21 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `2adb528f0f40e2aee9cb54b1dcf1d67a5dbc8fbb600f6d706797769708fa44e0` · note_captured: true



---

## Section 40: Requirement: Periodic updates to cost estimate and CARD (req.swa.periodic-updates-to-cost-estimate-and-card)

# req.swa.periodic-updates-to-cost-estimate-and-card — Periodic updates to cost estimate and CARD

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Regulatory.

## Plain language

Periodic updates to cost estimate and CARD is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Periodic updates to cost estimate and CARD

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 22 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `c7849aa1c5c5e8138719875d12373283ae3649fe94100d34fcd227bc18beb336` · note_captured: true



---

## Section 41: Requirement: Periodic updates to strategies (acquisition, contracting, test, cybersecurity, IP, product support) (req.swa.periodic-updates-to-strategies-acquisition-contracting-test-)

# req.swa.periodic-updates-to-strategies-acquisition-contracting-test- — Periodic updates to strategies (acquisition, contracting, test, cybersecurity, IP, product support)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Statutory/ Regulatory.

## Plain language

Periodic updates to strategies (acquisition, contracting, test, cybersecurity, IP, product support) is a mixed statutory/regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Periodic updates to strategies (acquisition, contracting, test, cybersecurity, IP, product support)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 23 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `31d1931b1eda7fd02c2e91056a8e3fcb14a3518eabd91e557832daa442a575b1` · note_captured: true



---

## Section 42: Requirement: Post Implementation Review (req.swa.post-implementation-review)

# req.swa.post-implementation-review — Post Implementation Review

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Statutory.

## Plain language

Post Implementation Review is a statutory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `40 U.S.C. § 1131` — Title 40 U.S.C. § 1131 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.82` — DoDI 5000.82 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Post Implementation Review

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 24 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `69d720ea6398977756c1cd8c75c17293f1f38903c535f61537fa8dafdcaf7791` · note_captured: true



---

## Section 43: Requirement: Product Roadmap or equivalent (req.swa.product-roadmap-or-equivalent)

# req.swa.product-roadmap-or-equivalent — Product Roadmap or equivalent

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Regulatory.

## Plain language

Product Roadmap or equivalent is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Product Roadmap or equivalent

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 25 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `f89afec2cbe4a3b21b98a595be842ee1b7e97f9e47a72064c78c08222fc56dea` · note_captured: true



---

## Section 44: Requirement: Program Backlog or equivalent (req.swa.program-backlog-or-equivalent)

# req.swa.program-backlog-or-equivalent — Program Backlog or equivalent

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Regulatory.

## Plain language

Program Backlog or equivalent is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Program Backlog or equivalent

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 26 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `adad75d41fc62d58750eddf4db03825a7727a33a400101454d2166fcac99b6f7` · note_captured: true



---

## Section 45: Requirement: Program Metrics (req.swa.program-metrics)

# req.swa.program-metrics — Program Metrics

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Regulatory.

## Plain language

Program Metrics is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Program Metrics

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 27 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `adb6cde593411549871829b244bbde3b734488b437036f408a142339424befc5` · note_captured: true



---

## Section 46: Requirement: Semi-Annual Data Reporting to OUSD(A&S) (req.swa.semi-annual-data-reporting-to-ousd-a-s)

# req.swa.semi-annual-data-reporting-to-ousd-a-s — Semi-Annual Data Reporting to OUSD(A&S)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Regulatory.

## Plain language

Semi-Annual Data Reporting to OUSD(A&S) is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Semi-Annual Data Reporting to OUSD(A&S)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 28 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `86393cf074fc718c74edac5aad305a0e1484c3fdbb89121e74523d28018414c0` · note_captured: true



---

## Section 47: Requirement: Software Resources Data Report ($100M+ Programs) (req.swa.software-resources-data-report-100m-programs)

# req.swa.software-resources-data-report-100m-programs — Software Resources Data Report ($100M+ Programs)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Regulatory.

## Plain language

Software Resources Data Report ($100M+ Programs) is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Software Resources Data Report ($100M+ Programs)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 29 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `94905737e8bb52fe3a2990ff9ecceab4515966412f8a9078e52bf8b02181880a` · note_captured: true



---

## Section 48: Requirement: System Architecture (req.swa.system-architecture)

# req.swa.system-architecture — System Architecture

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Regulatory.

## Plain language

System Architecture is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> System Architecture

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 30 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `b84c9d136257b86df1ab6b788aab908111c62c38cc154c8f63efaacd73e8ebfa` · note_captured: true



---

## Section 49: Requirement: Technical Data Report ($100M+ Programs) (req.swa.technical-data-report-100m-programs)

# req.swa.technical-data-report-100m-programs — Technical Data Report ($100M+ Programs)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Regulatory.

## Plain language

Technical Data Report ($100M+ Programs) is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Technical Data Report ($100M+ Programs)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 31 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `ef2371baae5662932730fbaf0569ba789e2d7d2cb82103c38c775286240aa153` · note_captured: true



---

## Section 50: Requirement: Value Assessment (at least annually) (req.swa.value-assessment-at-least-annually)

# req.swa.value-assessment-at-least-annually — Value Assessment (at least annually)

| Field | Value |
| --- | --- |
| Pathways | swa |
| Events | swa.during_execution_phase |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Due: During the Execution Phase. Type: Regulatory.

## Plain language

Value Assessment (at least annually) is a regulatory information/document requirement under the Software Acquisition (SWA) pathway.

## Sources

- Current: `DoDI 5000.87` — DoDI 5000.87 <https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Value Assessment (at least annually)

---

Provenance: [https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements](https://www.waru.edu/aafdid/SWA-Application-and-Embedded-SW-Information-Requirements) · table "SWA — Application and Embedded SW Information Requirements"
· row 32 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `4aed2c3e2dcd12b930b289fe1966c7ab0e2bfd6d1f5a67cdaa69d199d1ba9b0b` · note_captured: true
