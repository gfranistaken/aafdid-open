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


# Major Capability Acquisition reference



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

## Section 6: Pathway: Major Capability Acquisition

# Major Capability Acquisition (MCA)

Governing directive: **DoDI 5000.85**

Major Capability Acquisition: the traditional milestone-based acquisition lifecycle (Milestones A/B/C to Full-Rate Production/Full Deployment) for MDAPs and other ACAT-designated programs.

No AAFDID overview page for MCA was captured in this extraction (see EXTRACTION_REPORT.md). Structurally, the Milestone and Phase Information Requirements table shows the sequence Materiel Development Decision -> Milestone A -> CDD Validation -> Development RFP Release -> Milestone B -> Milestone C -> Full-Rate Production/Full Deployment Decision, plus an 'other' column for items applying outside those points and a set of recurring statutory/regulatory reports (DAES, MSAR, UCR) for MDAPs.

## Events in sequence

| # | Event | Kind | Decision authority |
| --- | --- | --- | --- |
| 0 | Materiel Development Decision (MDD) (`mca.mdd`) | decision_point | MDA |
| 1 | Milestone A (`mca.ms_a`) | milestone | MDA |
| 2 | Capability Development Document (CDD) Validation (`mca.cdd_val`) | decision_point | — |
| 3 | Development RFP Release Decision Point (`mca.dev_rfp_rel`) | decision_point | MDA |
| 4 | Milestone B (`mca.ms_b`) | milestone | MDA |
| 5 | Milestone C (`mca.ms_c`) | milestone | MDA |
| 6 | Full-Rate Production / Full Deployment Decision (`mca.frp_dec`) | milestone | MDA |
| 7 | Other (as required) (`mca.other`) | conditional | — |
| 99 | Recurring reporting (ongoing) (`recurring.mca`) | recurring | — |

## Requirements at Materiel Development Decision (MDD) (`mca.mdd`)

- [`req.mca.acquisition-decision-memorandum-adm`](requirements/req.mca.acquisition-decision-memorandum-adm.md) Acquisition Decision Memorandum (ADM) — *mixed*
- [`req.mca.affordability-analysis`](requirements/req.mca.affordability-analysis.md) Affordability Analysis — *regulatory*
- [`req.mca.aoa-study-guidance-and-aoa-study-plan`](requirements/req.mca.aoa-study-guidance-and-aoa-study-plan.md) AoA Study Guidance and AoA Study Plan — *mixed*
- [`req.mca.cybersecurity-strategy`](requirements/req.mca.cybersecurity-strategy.md) CYBERSECURITY STRATEGY — *mixed*
- [`req.mca.initial-capabilities-document-icd`](requirements/req.mca.initial-capabilities-document-icd.md) Initial Capabilities Document (ICD) — *regulatory*
- [`req.mca.market-research-part-of-acquisition-strategy`](requirements/req.mca.market-research-part-of-acquisition-strategy.md) MARKET RESEARCH (Part of Acquisition Strategy) — *mixed*
- [`req.mca.validated-on-line-life-cycle-threat-volt-report`](requirements/req.mca.validated-on-line-life-cycle-threat-volt-report.md) Validated On-line Life- cycle Threat (VOLT) Report — *regulatory*

## Requirements at Milestone A (`mca.ms_a`)

- [`req.mca.10-u-s-c-4251-milestone-a-compliance`](requirements/req.mca.10-u-s-c-4251-milestone-a-compliance.md) 10 U.S.C. 4251 MILESTONE A COMPLIANCE — *statutory*
- [`req.mca.acquisition-approach-part-of-acquisition-strategy`](requirements/req.mca.acquisition-approach-part-of-acquisition-strategy.md) ACQUISITION APPROACH (Part of Acquisition Strategy) — *statutory*
- [`req.mca.acquisition-decision-memorandum-adm`](requirements/req.mca.acquisition-decision-memorandum-adm.md) Acquisition Decision Memorandum (ADM) — *mixed*
- [`req.mca.acquisition-strategy`](requirements/req.mca.acquisition-strategy.md) ACQUISITION STRATEGY — *mixed*
- [`req.mca.affordability-analysis`](requirements/req.mca.affordability-analysis.md) Affordability Analysis — *regulatory*
- [`req.mca.analysis-of-alternatives-aoa`](requirements/req.mca.analysis-of-alternatives-aoa.md) ANALYSIS OF ALTERNATIVES (AoA) — *statutory*
- [`req.mca.benefits-analysis-and-determination-part-of-acquisition-stra`](requirements/req.mca.benefits-analysis-and-determination-part-of-acquisition-stra.md) BENEFITS ANALYSIS AND DETERMINATION (Part of Acquisition Strategy) — *statutory*
- [`req.mca.business-strategy-part-of-acquisition-strategy`](requirements/req.mca.business-strategy-part-of-acquisition-strategy.md) BUSINESS STRATEGY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.capability-development-document-cdd`](requirements/req.mca.capability-development-document-cdd.md) Capability Development Document (CDD) — *regulatory*
- [`req.mca.clinger-cohen-act-cca-compliance`](requirements/req.mca.clinger-cohen-act-cca-compliance.md) CLINGER-COHEN ACT (CCA) COMPLIANCE — *mixed*
- [`req.mca.concept-of-operations-operational-mode-summary-mission-profi`](requirements/req.mca.concept-of-operations-operational-mode-summary-mission-profi.md) Concept of Operations/Operational Mode Summary/Mission Profile (CONOPS/OMS/MP) — *regulatory*
- [`req.mca.contracting-strategy-part-of-acquisition-strategy`](requirements/req.mca.contracting-strategy-part-of-acquisition-strategy.md) CONTRACTING STRATEGY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.cooperative-opportunities-part-of-acquisition-strategy`](requirements/req.mca.cooperative-opportunities-part-of-acquisition-strategy.md) COOPERATIVE OPPORTUNITIES (Part of Acquisition Strategy) — *statutory*
- [`req.mca.cost-analysis-requirements-description-card`](requirements/req.mca.cost-analysis-requirements-description-card.md) Cost Analysis Requirements Description (CARD) — *regulatory*
- [`req.mca.cybersecurity-strategy`](requirements/req.mca.cybersecurity-strategy.md) CYBERSECURITY STRATEGY — *mixed*
- [`req.mca.dod-component-cost-estimate`](requirements/req.mca.dod-component-cost-estimate.md) DoD Component Cost Estimate — *regulatory*
- [`req.mca.dod-component-cost-position`](requirements/req.mca.dod-component-cost-position.md) DoD Component Cost Position — *regulatory*
- [`req.mca.exit-criteria`](requirements/req.mca.exit-criteria.md) Exit Criteria — *regulatory*
- [`req.mca.frequency-allocation-application-dd-form-1494`](requirements/req.mca.frequency-allocation-application-dd-form-1494.md) FREQUENCY ALLOCATION APPLICATION (DD FORM 1494) — *statutory*
- [`req.mca.full-funding-certification-memorandum`](requirements/req.mca.full-funding-certification-memorandum.md) Full Funding Certification Memorandum — *regulatory*
- [`req.mca.independent-cost-estimate-ice`](requirements/req.mca.independent-cost-estimate-ice.md) INDEPENDENT COST ESTIMATE (ICE) — *statutory*
- [`req.mca.industrial-base-capability-considerations-part-of-acquisitio`](requirements/req.mca.industrial-base-capability-considerations-part-of-acquisitio.md) INDUSTRIAL BASE CAPABILITY CONSIDERATIONS (Part of Acquisition Strategy) — *mixed*
- [`req.mca.intellectual-property-ip-strategy-part-of-acquisition-strate`](requirements/req.mca.intellectual-property-ip-strategy-part-of-acquisition-strate.md) INTELLECTUAL PROPERTY (IP) STRATEGY (Part of Acquisition Strategy) — *mixed*
- [`req.mca.item-unique-identification-implementation-plan`](requirements/req.mca.item-unique-identification-implementation-plan.md) Item Unique Identification Implementation Plan — *regulatory*
- [`req.mca.life-cycle-mission-data-plan`](requirements/req.mca.life-cycle-mission-data-plan.md) Life-Cycle Mission Data Plan — *mixed*
- [`req.mca.life-cycle-sustainment-plan`](requirements/req.mca.life-cycle-sustainment-plan.md) LIFE-CYCLE SUSTAINMENT PLAN — *mixed*
- [`req.mca.market-research-part-of-acquisition-strategy`](requirements/req.mca.market-research-part-of-acquisition-strategy.md) MARKET RESEARCH (Part of Acquisition Strategy) — *mixed*
- [`req.mca.milestone-summary-report`](requirements/req.mca.milestone-summary-report.md) MILESTONE SUMMARY REPORT — *statutory*
- [`req.mca.mobile-electrical-power-systems-meps`](requirements/req.mca.mobile-electrical-power-systems-meps.md) Mobile Electrical Power Systems (MEPS) — *regulatory*
- [`req.mca.modular-open-systems-approach-mosa-part-of-acquisition-strat`](requirements/req.mca.modular-open-systems-approach-mosa-part-of-acquisition-strat.md) MODULAR OPEN SYSTEMS APPROACH (MOSA) (Part of Acquisition Strategy) — *mixed*
- [`req.mca.multi-year-procurement-part-of-acquisition-strategy`](requirements/req.mca.multi-year-procurement-part-of-acquisition-strategy.md) MULTI-YEAR PROCUREMENT (Part of Acquisition Strategy) — *statutory*
- [`req.mca.navwar-compliance-determination`](requirements/req.mca.navwar-compliance-determination.md) NAVWAR Compliance Determination — *regulatory*
- [`req.mca.product-support-including-sustainment-logistics-and-maintena`](requirements/req.mca.product-support-including-sustainment-logistics-and-maintena.md) PRODUCT SUPPORT (INCLUDING SUSTAINMENT, LOGISTICS, AND MAINTENANCE) (Part of Acquisition Strategy) — *statutory*
- [`req.mca.product-support-strategy-pss`](requirements/req.mca.product-support-strategy-pss.md) PRODUCT SUPPORT STRATEGY (PSS) — *mixed*
- [`req.mca.program-cost-fielding-and-performance-goals`](requirements/req.mca.program-cost-fielding-and-performance-goals.md) PROGRAM COST, FIELDING, AND PERFORMANCE GOALS — *statutory*
- [`req.mca.program-protection-plan-ppp`](requirements/req.mca.program-protection-plan-ppp.md) Program Protection Plan (PPP) — *regulatory*
- [`req.mca.reliability-and-maintainability-part-of-acquisition-strategy`](requirements/req.mca.reliability-and-maintainability-part-of-acquisition-strategy.md) RELIABILITY AND MAINTAINABILITY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.replaced-system-sustainment-plan`](requirements/req.mca.replaced-system-sustainment-plan.md) REPLACED SYSTEM SUSTAINMENT PLAN — *statutory*
- [`req.mca.request-for-proposal-rfp`](requirements/req.mca.request-for-proposal-rfp.md) Request for Proposal (RFP) — *regulatory*
- [`req.mca.risk-management-part-of-acquisition-strategy`](requirements/req.mca.risk-management-part-of-acquisition-strategy.md) RISK MANAGEMENT (Part of Acquisition Strategy) — *statutory*
- [`req.mca.should-cost-target`](requirements/req.mca.should-cost-target.md) Should Cost Target — *regulatory*
- [`req.mca.small-business-innovation-research-sbir-small-business-techn`](requirements/req.mca.small-business-innovation-research-sbir-small-business-techn.md) SMALL BUSINESS INNOVATION RESEARCH (SBIR)/SMALL BUSINESS TECHNOLOGY TRANSFER (STTR) PROGRAM TECHNOLOGIES (Part of Acquisition Strategy) — *statutory*
- [`req.mca.spectrum-supportability-risk-assessment-ssra`](requirements/req.mca.spectrum-supportability-risk-assessment-ssra.md) Spectrum Supportability Risk Assessment (SSRA) — *regulatory*
- [`req.mca.systems-engineering-plan-sep`](requirements/req.mca.systems-engineering-plan-sep.md) Systems Engineering Plan (SEP) — *regulatory*
- [`req.mca.technology-targeting-risk-assessment`](requirements/req.mca.technology-targeting-risk-assessment.md) Technology Targeting Risk Assessment — *regulatory*
- [`req.mca.termination-liability-estimate-part-of-acquisition-strategy`](requirements/req.mca.termination-liability-estimate-part-of-acquisition-strategy.md) TERMINATION LIABILITY ESTIMATE (Part of Acquisition Strategy) — *statutory*
- [`req.mca.test-and-evaluation-master-plan-temp`](requirements/req.mca.test-and-evaluation-master-plan-temp.md) Test and Evaluation Master Plan (TEMP) — *regulatory*
- [`req.mca.validated-on-line-life-cycle-threat-volt-report`](requirements/req.mca.validated-on-line-life-cycle-threat-volt-report.md) Validated On-line Life- cycle Threat (VOLT) Report — *regulatory*

## Requirements at Capability Development Document (CDD) Validation (`mca.cdd_val`)

- [`req.mca.capability-development-document-cdd`](requirements/req.mca.capability-development-document-cdd.md) Capability Development Document (CDD) — *regulatory*

## Requirements at Development RFP Release Decision Point (`mca.dev_rfp_rel`)

- [`req.mca.acquisition-approach-part-of-acquisition-strategy`](requirements/req.mca.acquisition-approach-part-of-acquisition-strategy.md) ACQUISITION APPROACH (Part of Acquisition Strategy) — *statutory*
- [`req.mca.acquisition-decision-memorandum-adm`](requirements/req.mca.acquisition-decision-memorandum-adm.md) Acquisition Decision Memorandum (ADM) — *mixed*
- [`req.mca.acquisition-program-baseline-apb`](requirements/req.mca.acquisition-program-baseline-apb.md) ACQUISITION PROGRAM BASELINE (APB) — *mixed*
- [`req.mca.acquisition-strategy`](requirements/req.mca.acquisition-strategy.md) ACQUISITION STRATEGY — *mixed*
- [`req.mca.affordability-analysis`](requirements/req.mca.affordability-analysis.md) Affordability Analysis — *regulatory*
- [`req.mca.analysis-of-alternatives-aoa`](requirements/req.mca.analysis-of-alternatives-aoa.md) ANALYSIS OF ALTERNATIVES (AoA) — *statutory*
- [`req.mca.bandwidth-requirements-review`](requirements/req.mca.bandwidth-requirements-review.md) BANDWIDTH REQUIREMENTS REVIEW — *mixed*
- [`req.mca.benefits-analysis-and-determination-part-of-acquisition-stra`](requirements/req.mca.benefits-analysis-and-determination-part-of-acquisition-stra.md) BENEFITS ANALYSIS AND DETERMINATION (Part of Acquisition Strategy) — *statutory*
- [`req.mca.business-strategy-part-of-acquisition-strategy`](requirements/req.mca.business-strategy-part-of-acquisition-strategy.md) BUSINESS STRATEGY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.capability-development-document-cdd`](requirements/req.mca.capability-development-document-cdd.md) Capability Development Document (CDD) — *regulatory*
- [`req.mca.concept-of-operations-operational-mode-summary-mission-profi`](requirements/req.mca.concept-of-operations-operational-mode-summary-mission-profi.md) Concept of Operations/Operational Mode Summary/Mission Profile (CONOPS/OMS/MP) — *regulatory*
- [`req.mca.contract-type-determination-part-of-acquisition-strategy`](requirements/req.mca.contract-type-determination-part-of-acquisition-strategy.md) CONTRACT-TYPE DETERMINATION (Part of Acquisition Strategy) — *statutory*
- [`req.mca.contracting-strategy-part-of-acquisition-strategy`](requirements/req.mca.contracting-strategy-part-of-acquisition-strategy.md) CONTRACTING STRATEGY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.cooperative-opportunities-part-of-acquisition-strategy`](requirements/req.mca.cooperative-opportunities-part-of-acquisition-strategy.md) COOPERATIVE OPPORTUNITIES (Part of Acquisition Strategy) — *statutory*
- [`req.mca.core-logistics-determination-core-logistics-and-sustaining-w`](requirements/req.mca.core-logistics-determination-core-logistics-and-sustaining-w.md) CORE LOGISTICS DETERMINATION / CORE LOGISTICS AND SUSTAINING WORKLOADS ESTIMATE — *mixed*
- [`req.mca.cost-analysis-requirements-description-card`](requirements/req.mca.cost-analysis-requirements-description-card.md) Cost Analysis Requirements Description (CARD) — *regulatory*
- [`req.mca.cybersecurity-strategy`](requirements/req.mca.cybersecurity-strategy.md) CYBERSECURITY STRATEGY — *mixed*
- [`req.mca.development-rfp-release-cost-assessment`](requirements/req.mca.development-rfp-release-cost-assessment.md) Development RFP Release Cost Assessment — *regulatory*
- [`req.mca.dt-e-program-assessment`](requirements/req.mca.dt-e-program-assessment.md) DT&E Program Assessment — *regulatory*
- [`req.mca.exit-criteria`](requirements/req.mca.exit-criteria.md) Exit Criteria — *regulatory*
- [`req.mca.full-funding-certification-memorandum`](requirements/req.mca.full-funding-certification-memorandum.md) Full Funding Certification Memorandum — *regulatory*
- [`req.mca.industrial-base-capability-considerations-part-of-acquisitio`](requirements/req.mca.industrial-base-capability-considerations-part-of-acquisitio.md) INDUSTRIAL BASE CAPABILITY CONSIDERATIONS (Part of Acquisition Strategy) — *mixed*
- [`req.mca.information-support-plan-isp`](requirements/req.mca.information-support-plan-isp.md) Information Support Plan (ISP) — *regulatory*
- [`req.mca.intellectual-property-ip-strategy-part-of-acquisition-strate`](requirements/req.mca.intellectual-property-ip-strategy-part-of-acquisition-strate.md) INTELLECTUAL PROPERTY (IP) STRATEGY (Part of Acquisition Strategy) — *mixed*
- [`req.mca.item-unique-identification-implementation-plan`](requirements/req.mca.item-unique-identification-implementation-plan.md) Item Unique Identification Implementation Plan — *regulatory*
- [`req.mca.life-cycle-mission-data-plan`](requirements/req.mca.life-cycle-mission-data-plan.md) Life-Cycle Mission Data Plan — *mixed*
- [`req.mca.low-rate-initial-production-lrip-quantity`](requirements/req.mca.low-rate-initial-production-lrip-quantity.md) LOW-RATE INITIAL PRODUCTION (LRIP) QUANTITY — *mixed*
- [`req.mca.market-research-part-of-acquisition-strategy`](requirements/req.mca.market-research-part-of-acquisition-strategy.md) MARKET RESEARCH (Part of Acquisition Strategy) — *mixed*
- [`req.mca.modular-open-systems-approach-mosa-part-of-acquisition-strat`](requirements/req.mca.modular-open-systems-approach-mosa-part-of-acquisition-strat.md) MODULAR OPEN SYSTEMS APPROACH (MOSA) (Part of Acquisition Strategy) — *mixed*
- [`req.mca.multi-year-procurement-part-of-acquisition-strategy`](requirements/req.mca.multi-year-procurement-part-of-acquisition-strategy.md) MULTI-YEAR PROCUREMENT (Part of Acquisition Strategy) — *statutory*
- [`req.mca.product-support-strategy-pss`](requirements/req.mca.product-support-strategy-pss.md) PRODUCT SUPPORT STRATEGY (PSS) — *mixed*
- [`req.mca.program-dt-e-assessment`](requirements/req.mca.program-dt-e-assessment.md) Program DT&E Assessment — *regulatory*
- [`req.mca.reliability-and-maintainability-part-of-acquisition-strategy`](requirements/req.mca.reliability-and-maintainability-part-of-acquisition-strategy.md) RELIABILITY AND MAINTAINABILITY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.request-for-proposal-rfp`](requirements/req.mca.request-for-proposal-rfp.md) Request for Proposal (RFP) — *regulatory*
- [`req.mca.risk-management-part-of-acquisition-strategy`](requirements/req.mca.risk-management-part-of-acquisition-strategy.md) RISK MANAGEMENT (Part of Acquisition Strategy) — *statutory*
- [`req.mca.should-cost-target`](requirements/req.mca.should-cost-target.md) Should Cost Target — *regulatory*
- [`req.mca.systems-engineering-plan-sep`](requirements/req.mca.systems-engineering-plan-sep.md) Systems Engineering Plan (SEP) — *regulatory*
- [`req.mca.technology-readiness-assessment-tra`](requirements/req.mca.technology-readiness-assessment-tra.md) TECHNOLOGY READINESS ASSESSMENT (TRA) — *statutory*
- [`req.mca.termination-liability-estimate-part-of-acquisition-strategy`](requirements/req.mca.termination-liability-estimate-part-of-acquisition-strategy.md) TERMINATION LIABILITY ESTIMATE (Part of Acquisition Strategy) — *statutory*
- [`req.mca.test-and-evaluation-master-plan-temp`](requirements/req.mca.test-and-evaluation-master-plan-temp.md) Test and Evaluation Master Plan (TEMP) — *regulatory*
- [`req.mca.validated-on-line-life-cycle-threat-volt-report`](requirements/req.mca.validated-on-line-life-cycle-threat-volt-report.md) Validated On-line Life- cycle Threat (VOLT) Report — *regulatory*

## Requirements at Milestone B (`mca.ms_b`)

- [`req.mca.10-u-s-c-4252-milestone-b-compliance`](requirements/req.mca.10-u-s-c-4252-milestone-b-compliance.md) 10 U.S.C. 4252 MILESTONE B COMPLIANCE — *mixed*
- [`req.mca.acquisition-approach-part-of-acquisition-strategy`](requirements/req.mca.acquisition-approach-part-of-acquisition-strategy.md) ACQUISITION APPROACH (Part of Acquisition Strategy) — *statutory*
- [`req.mca.acquisition-decision-memorandum-adm`](requirements/req.mca.acquisition-decision-memorandum-adm.md) Acquisition Decision Memorandum (ADM) — *mixed*
- [`req.mca.acquisition-program-baseline-apb`](requirements/req.mca.acquisition-program-baseline-apb.md) ACQUISITION PROGRAM BASELINE (APB) — *mixed*
- [`req.mca.acquisition-strategy`](requirements/req.mca.acquisition-strategy.md) ACQUISITION STRATEGY — *mixed*
- [`req.mca.affordability-analysis`](requirements/req.mca.affordability-analysis.md) Affordability Analysis — *regulatory*
- [`req.mca.bandwidth-requirements-review`](requirements/req.mca.bandwidth-requirements-review.md) BANDWIDTH REQUIREMENTS REVIEW — *mixed*
- [`req.mca.benefits-analysis-and-determination-part-of-acquisition-stra`](requirements/req.mca.benefits-analysis-and-determination-part-of-acquisition-stra.md) BENEFITS ANALYSIS AND DETERMINATION (Part of Acquisition Strategy) — *statutory*
- [`req.mca.business-strategy-part-of-acquisition-strategy`](requirements/req.mca.business-strategy-part-of-acquisition-strategy.md) BUSINESS STRATEGY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.clinger-cohen-act-cca-compliance`](requirements/req.mca.clinger-cohen-act-cca-compliance.md) CLINGER-COHEN ACT (CCA) COMPLIANCE — *mixed*
- [`req.mca.contract-type-determination-part-of-acquisition-strategy`](requirements/req.mca.contract-type-determination-part-of-acquisition-strategy.md) CONTRACT-TYPE DETERMINATION (Part of Acquisition Strategy) — *statutory*
- [`req.mca.contracting-strategy-part-of-acquisition-strategy`](requirements/req.mca.contracting-strategy-part-of-acquisition-strategy.md) CONTRACTING STRATEGY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.cooperative-opportunities-part-of-acquisition-strategy`](requirements/req.mca.cooperative-opportunities-part-of-acquisition-strategy.md) COOPERATIVE OPPORTUNITIES (Part of Acquisition Strategy) — *statutory*
- [`req.mca.core-logistics-determination-core-logistics-and-sustaining-w`](requirements/req.mca.core-logistics-determination-core-logistics-and-sustaining-w.md) CORE LOGISTICS DETERMINATION / CORE LOGISTICS AND SUSTAINING WORKLOADS ESTIMATE — *mixed*
- [`req.mca.cost-analysis-requirements-description-card`](requirements/req.mca.cost-analysis-requirements-description-card.md) Cost Analysis Requirements Description (CARD) — *regulatory*
- [`req.mca.cybersecurity-strategy`](requirements/req.mca.cybersecurity-strategy.md) CYBERSECURITY STRATEGY — *mixed*
- [`req.mca.depot-source-of-repair-dsor-determination`](requirements/req.mca.depot-source-of-repair-dsor-determination.md) Depot Source of Repair (DSOR) Determination — *regulatory*
- [`req.mca.dod-component-cost-estimate`](requirements/req.mca.dod-component-cost-estimate.md) DoD Component Cost Estimate — *regulatory*
- [`req.mca.dod-component-cost-position`](requirements/req.mca.dod-component-cost-position.md) DoD Component Cost Position — *regulatory*
- [`req.mca.dt-e-program-assessment`](requirements/req.mca.dt-e-program-assessment.md) DT&E Program Assessment — *regulatory*
- [`req.mca.dt-e-sufficiency-assessment`](requirements/req.mca.dt-e-sufficiency-assessment.md) DT&E SUFFICIENCY ASSESSMENT — *statutory*
- [`req.mca.exit-criteria`](requirements/req.mca.exit-criteria.md) Exit Criteria — *regulatory*
- [`req.mca.frequency-allocation-application-dd-form-1494`](requirements/req.mca.frequency-allocation-application-dd-form-1494.md) FREQUENCY ALLOCATION APPLICATION (DD FORM 1494) — *statutory*
- [`req.mca.full-funding-certification-memorandum`](requirements/req.mca.full-funding-certification-memorandum.md) Full Funding Certification Memorandum — *regulatory*
- [`req.mca.independent-cost-estimate-ice`](requirements/req.mca.independent-cost-estimate-ice.md) INDEPENDENT COST ESTIMATE (ICE) — *statutory*
- [`req.mca.independent-logistics-assessment`](requirements/req.mca.independent-logistics-assessment.md) INDEPENDENT LOGISTICS ASSESSMENT — *statutory*
- [`req.mca.independent-technical-risk-assessment-itra`](requirements/req.mca.independent-technical-risk-assessment-itra.md) INDEPENDENT TECHNICAL RISK ASSESSMENT (ITRA) — *mixed*
- [`req.mca.industrial-base-capability-considerations-part-of-acquisitio`](requirements/req.mca.industrial-base-capability-considerations-part-of-acquisitio.md) INDUSTRIAL BASE CAPABILITY CONSIDERATIONS (Part of Acquisition Strategy) — *mixed*
- [`req.mca.intellectual-property-ip-strategy-part-of-acquisition-strate`](requirements/req.mca.intellectual-property-ip-strategy-part-of-acquisition-strate.md) INTELLECTUAL PROPERTY (IP) STRATEGY (Part of Acquisition Strategy) — *mixed*
- [`req.mca.item-unique-identification-implementation-plan`](requirements/req.mca.item-unique-identification-implementation-plan.md) Item Unique Identification Implementation Plan — *regulatory*
- [`req.mca.life-cycle-mission-data-plan`](requirements/req.mca.life-cycle-mission-data-plan.md) Life-Cycle Mission Data Plan — *mixed*
- [`req.mca.life-cycle-sustainment-plan`](requirements/req.mca.life-cycle-sustainment-plan.md) LIFE-CYCLE SUSTAINMENT PLAN — *mixed*
- [`req.mca.low-rate-initial-production-lrip-quantity`](requirements/req.mca.low-rate-initial-production-lrip-quantity.md) LOW-RATE INITIAL PRODUCTION (LRIP) QUANTITY — *mixed*
- [`req.mca.milestone-summary-report`](requirements/req.mca.milestone-summary-report.md) MILESTONE SUMMARY REPORT — *statutory*
- [`req.mca.mobile-electrical-power-systems-meps`](requirements/req.mca.mobile-electrical-power-systems-meps.md) Mobile Electrical Power Systems (MEPS) — *regulatory*
- [`req.mca.modular-open-systems-approach-mosa-part-of-acquisition-strat`](requirements/req.mca.modular-open-systems-approach-mosa-part-of-acquisition-strat.md) MODULAR OPEN SYSTEMS APPROACH (MOSA) (Part of Acquisition Strategy) — *mixed*
- [`req.mca.multi-year-procurement-part-of-acquisition-strategy`](requirements/req.mca.multi-year-procurement-part-of-acquisition-strategy.md) MULTI-YEAR PROCUREMENT (Part of Acquisition Strategy) — *statutory*
- [`req.mca.navwar-compliance-determination`](requirements/req.mca.navwar-compliance-determination.md) NAVWAR Compliance Determination — *regulatory*
- [`req.mca.peshe-and-nepa-e-o-12114-compliance-schedule`](requirements/req.mca.peshe-and-nepa-e-o-12114-compliance-schedule.md) PESHE AND NEPA/E.O. 12114 COMPLIANCE SCHEDULE — *statutory*
- [`req.mca.preliminary-design-review-pdr-assessment`](requirements/req.mca.preliminary-design-review-pdr-assessment.md) PRELIMINARY DESIGN REVIEW (PDR) ASSESSMENT — *statutory*
- [`req.mca.product-support-including-sustainment-logistics-and-maintena`](requirements/req.mca.product-support-including-sustainment-logistics-and-maintena.md) PRODUCT SUPPORT (INCLUDING SUSTAINMENT, LOGISTICS, AND MAINTENANCE) (Part of Acquisition Strategy) — *statutory*
- [`req.mca.product-support-strategy-pss`](requirements/req.mca.product-support-strategy-pss.md) PRODUCT SUPPORT STRATEGY (PSS) — *mixed*
- [`req.mca.program-dt-e-assessment`](requirements/req.mca.program-dt-e-assessment.md) Program DT&E Assessment — *regulatory*
- [`req.mca.program-protection-plan-ppp`](requirements/req.mca.program-protection-plan-ppp.md) Program Protection Plan (PPP) — *regulatory*
- [`req.mca.reliability-and-maintainability-part-of-acquisition-strategy`](requirements/req.mca.reliability-and-maintainability-part-of-acquisition-strategy.md) RELIABILITY AND MAINTAINABILITY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.replaced-system-sustainment-plan`](requirements/req.mca.replaced-system-sustainment-plan.md) REPLACED SYSTEM SUSTAINMENT PLAN — *statutory*
- [`req.mca.risk-management-part-of-acquisition-strategy`](requirements/req.mca.risk-management-part-of-acquisition-strategy.md) RISK MANAGEMENT (Part of Acquisition Strategy) — *statutory*
- [`req.mca.should-cost-target`](requirements/req.mca.should-cost-target.md) Should Cost Target — *regulatory*
- [`req.mca.spectrum-supportability-risk-assessment-ssra`](requirements/req.mca.spectrum-supportability-risk-assessment-ssra.md) Spectrum Supportability Risk Assessment (SSRA) — *regulatory*
- [`req.mca.systems-engineering-plan-sep`](requirements/req.mca.systems-engineering-plan-sep.md) Systems Engineering Plan (SEP) — *regulatory*
- [`req.mca.technology-readiness-assessment-tra`](requirements/req.mca.technology-readiness-assessment-tra.md) TECHNOLOGY READINESS ASSESSMENT (TRA) — *statutory*
- [`req.mca.termination-liability-estimate-part-of-acquisition-strategy`](requirements/req.mca.termination-liability-estimate-part-of-acquisition-strategy.md) TERMINATION LIABILITY ESTIMATE (Part of Acquisition Strategy) — *statutory*
- [`req.mca.test-and-evaluation-master-plan-temp`](requirements/req.mca.test-and-evaluation-master-plan-temp.md) Test and Evaluation Master Plan (TEMP) — *regulatory*
- [`req.mca.waveform-analysis-application`](requirements/req.mca.waveform-analysis-application.md) Waveform Analysis Application — *regulatory*

## Requirements at Milestone C (`mca.ms_c`)

- [`req.mca.10-u-s-c-4253-milestone-c-compliance`](requirements/req.mca.10-u-s-c-4253-milestone-c-compliance.md) 10 U.S.C. 4253 MILESTONE C COMPLIANCE — *statutory*
- [`req.mca.acquisition-approach-part-of-acquisition-strategy`](requirements/req.mca.acquisition-approach-part-of-acquisition-strategy.md) ACQUISITION APPROACH (Part of Acquisition Strategy) — *statutory*
- [`req.mca.acquisition-decision-memorandum-adm`](requirements/req.mca.acquisition-decision-memorandum-adm.md) Acquisition Decision Memorandum (ADM) — *mixed*
- [`req.mca.acquisition-program-baseline-apb`](requirements/req.mca.acquisition-program-baseline-apb.md) ACQUISITION PROGRAM BASELINE (APB) — *mixed*
- [`req.mca.acquisition-strategy`](requirements/req.mca.acquisition-strategy.md) ACQUISITION STRATEGY — *mixed*
- [`req.mca.affordability-analysis`](requirements/req.mca.affordability-analysis.md) Affordability Analysis — *regulatory*
- [`req.mca.analysis-of-alternatives-aoa`](requirements/req.mca.analysis-of-alternatives-aoa.md) ANALYSIS OF ALTERNATIVES (AoA) — *statutory*
- [`req.mca.bandwidth-requirements-review`](requirements/req.mca.bandwidth-requirements-review.md) BANDWIDTH REQUIREMENTS REVIEW — *mixed*
- [`req.mca.benefits-analysis-and-determination-part-of-acquisition-stra`](requirements/req.mca.benefits-analysis-and-determination-part-of-acquisition-stra.md) BENEFITS ANALYSIS AND DETERMINATION (Part of Acquisition Strategy) — *statutory*
- [`req.mca.business-strategy-part-of-acquisition-strategy`](requirements/req.mca.business-strategy-part-of-acquisition-strategy.md) BUSINESS STRATEGY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.capability-development-document-cdd`](requirements/req.mca.capability-development-document-cdd.md) Capability Development Document (CDD) — *regulatory*
- [`req.mca.clinger-cohen-act-cca-compliance`](requirements/req.mca.clinger-cohen-act-cca-compliance.md) CLINGER-COHEN ACT (CCA) COMPLIANCE — *mixed*
- [`req.mca.concept-of-operations-operational-mode-summary-mission-profi`](requirements/req.mca.concept-of-operations-operational-mode-summary-mission-profi.md) Concept of Operations/Operational Mode Summary/Mission Profile (CONOPS/OMS/MP) — *regulatory*
- [`req.mca.contract-type-determination-part-of-acquisition-strategy`](requirements/req.mca.contract-type-determination-part-of-acquisition-strategy.md) CONTRACT-TYPE DETERMINATION (Part of Acquisition Strategy) — *statutory*
- [`req.mca.contracting-strategy-part-of-acquisition-strategy`](requirements/req.mca.contracting-strategy-part-of-acquisition-strategy.md) CONTRACTING STRATEGY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.cooperative-opportunities-part-of-acquisition-strategy`](requirements/req.mca.cooperative-opportunities-part-of-acquisition-strategy.md) COOPERATIVE OPPORTUNITIES (Part of Acquisition Strategy) — *statutory*
- [`req.mca.core-logistics-determination-core-logistics-and-sustaining-w`](requirements/req.mca.core-logistics-determination-core-logistics-and-sustaining-w.md) CORE LOGISTICS DETERMINATION / CORE LOGISTICS AND SUSTAINING WORKLOADS ESTIMATE — *mixed*
- [`req.mca.cost-analysis-requirements-description-card`](requirements/req.mca.cost-analysis-requirements-description-card.md) Cost Analysis Requirements Description (CARD) — *regulatory*
- [`req.mca.cybersecurity-strategy`](requirements/req.mca.cybersecurity-strategy.md) CYBERSECURITY STRATEGY — *mixed*
- [`req.mca.depot-source-of-repair-dsor-determination`](requirements/req.mca.depot-source-of-repair-dsor-determination.md) Depot Source of Repair (DSOR) Determination — *regulatory*
- [`req.mca.dod-component-cost-estimate`](requirements/req.mca.dod-component-cost-estimate.md) DoD Component Cost Estimate — *regulatory*
- [`req.mca.dod-component-cost-position`](requirements/req.mca.dod-component-cost-position.md) DoD Component Cost Position — *regulatory*
- [`req.mca.dt-e-program-assessment`](requirements/req.mca.dt-e-program-assessment.md) DT&E Program Assessment — *regulatory*
- [`req.mca.dt-e-sufficiency-assessment`](requirements/req.mca.dt-e-sufficiency-assessment.md) DT&E SUFFICIENCY ASSESSMENT — *statutory*
- [`req.mca.exit-criteria`](requirements/req.mca.exit-criteria.md) Exit Criteria — *regulatory*
- [`req.mca.frequency-allocation-application-dd-form-1494`](requirements/req.mca.frequency-allocation-application-dd-form-1494.md) FREQUENCY ALLOCATION APPLICATION (DD FORM 1494) — *statutory*
- [`req.mca.full-funding-certification-memorandum`](requirements/req.mca.full-funding-certification-memorandum.md) Full Funding Certification Memorandum — *regulatory*
- [`req.mca.general-equipment-valuation-part-of-acquisition-strategy`](requirements/req.mca.general-equipment-valuation-part-of-acquisition-strategy.md) GENERAL EQUIPMENT VALUATION (Part of Acquisition Strategy) — *statutory*
- [`req.mca.independent-cost-estimate-ice`](requirements/req.mca.independent-cost-estimate-ice.md) INDEPENDENT COST ESTIMATE (ICE) — *statutory*
- [`req.mca.independent-logistics-assessment`](requirements/req.mca.independent-logistics-assessment.md) INDEPENDENT LOGISTICS ASSESSMENT — *statutory*
- [`req.mca.industrial-base-capability-considerations-part-of-acquisitio`](requirements/req.mca.industrial-base-capability-considerations-part-of-acquisitio.md) INDUSTRIAL BASE CAPABILITY CONSIDERATIONS (Part of Acquisition Strategy) — *mixed*
- [`req.mca.information-support-plan-isp`](requirements/req.mca.information-support-plan-isp.md) Information Support Plan (ISP) — *regulatory*
- [`req.mca.intellectual-property-ip-strategy-part-of-acquisition-strate`](requirements/req.mca.intellectual-property-ip-strategy-part-of-acquisition-strate.md) INTELLECTUAL PROPERTY (IP) STRATEGY (Part of Acquisition Strategy) — *mixed*
- [`req.mca.item-unique-identification-implementation-plan`](requirements/req.mca.item-unique-identification-implementation-plan.md) Item Unique Identification Implementation Plan — *regulatory*
- [`req.mca.life-cycle-mission-data-plan`](requirements/req.mca.life-cycle-mission-data-plan.md) Life-Cycle Mission Data Plan — *mixed*
- [`req.mca.life-cycle-sustainment-plan`](requirements/req.mca.life-cycle-sustainment-plan.md) LIFE-CYCLE SUSTAINMENT PLAN — *mixed*
- [`req.mca.milestone-summary-report`](requirements/req.mca.milestone-summary-report.md) MILESTONE SUMMARY REPORT — *statutory*
- [`req.mca.mobile-electrical-power-systems-meps`](requirements/req.mca.mobile-electrical-power-systems-meps.md) Mobile Electrical Power Systems (MEPS) — *regulatory*
- [`req.mca.modular-open-systems-approach-mosa-part-of-acquisition-strat`](requirements/req.mca.modular-open-systems-approach-mosa-part-of-acquisition-strat.md) MODULAR OPEN SYSTEMS APPROACH (MOSA) (Part of Acquisition Strategy) — *mixed*
- [`req.mca.multi-year-procurement-part-of-acquisition-strategy`](requirements/req.mca.multi-year-procurement-part-of-acquisition-strategy.md) MULTI-YEAR PROCUREMENT (Part of Acquisition Strategy) — *statutory*
- [`req.mca.navwar-compliance-determination`](requirements/req.mca.navwar-compliance-determination.md) NAVWAR Compliance Determination — *regulatory*
- [`req.mca.peshe-and-nepa-e-o-12114-compliance-schedule`](requirements/req.mca.peshe-and-nepa-e-o-12114-compliance-schedule.md) PESHE AND NEPA/E.O. 12114 COMPLIANCE SCHEDULE — *statutory*
- [`req.mca.preservation-and-storage-of-unique-tooling-plan`](requirements/req.mca.preservation-and-storage-of-unique-tooling-plan.md) PRESERVATION AND STORAGE OF UNIQUE TOOLING PLAN — *statutory*
- [`req.mca.product-support-including-sustainment-logistics-and-maintena`](requirements/req.mca.product-support-including-sustainment-logistics-and-maintena.md) PRODUCT SUPPORT (INCLUDING SUSTAINMENT, LOGISTICS, AND MAINTENANCE) (Part of Acquisition Strategy) — *statutory*
- [`req.mca.product-support-strategy-pss`](requirements/req.mca.product-support-strategy-pss.md) PRODUCT SUPPORT STRATEGY (PSS) — *mixed*
- [`req.mca.program-dt-e-assessment`](requirements/req.mca.program-dt-e-assessment.md) Program DT&E Assessment — *regulatory*
- [`req.mca.program-protection-plan-ppp`](requirements/req.mca.program-protection-plan-ppp.md) Program Protection Plan (PPP) — *regulatory*
- [`req.mca.reliability-and-maintainability-part-of-acquisition-strategy`](requirements/req.mca.reliability-and-maintainability-part-of-acquisition-strategy.md) RELIABILITY AND MAINTAINABILITY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.request-for-proposal-rfp`](requirements/req.mca.request-for-proposal-rfp.md) Request for Proposal (RFP) — *regulatory*
- [`req.mca.risk-management-part-of-acquisition-strategy`](requirements/req.mca.risk-management-part-of-acquisition-strategy.md) RISK MANAGEMENT (Part of Acquisition Strategy) — *statutory*
- [`req.mca.should-cost-target`](requirements/req.mca.should-cost-target.md) Should Cost Target — *regulatory*
- [`req.mca.small-business-innovation-research-sbir-small-business-techn`](requirements/req.mca.small-business-innovation-research-sbir-small-business-techn.md) SMALL BUSINESS INNOVATION RESEARCH (SBIR)/SMALL BUSINESS TECHNOLOGY TRANSFER (STTR) PROGRAM TECHNOLOGIES (Part of Acquisition Strategy) — *statutory*
- [`req.mca.spectrum-supportability-risk-assessment-ssra`](requirements/req.mca.spectrum-supportability-risk-assessment-ssra.md) Spectrum Supportability Risk Assessment (SSRA) — *regulatory*
- [`req.mca.systems-engineering-plan-sep`](requirements/req.mca.systems-engineering-plan-sep.md) Systems Engineering Plan (SEP) — *regulatory*
- [`req.mca.technology-readiness-assessment-tra`](requirements/req.mca.technology-readiness-assessment-tra.md) TECHNOLOGY READINESS ASSESSMENT (TRA) — *statutory*
- [`req.mca.termination-liability-estimate-part-of-acquisition-strategy`](requirements/req.mca.termination-liability-estimate-part-of-acquisition-strategy.md) TERMINATION LIABILITY ESTIMATE (Part of Acquisition Strategy) — *statutory*
- [`req.mca.test-and-evaluation-master-plan-temp`](requirements/req.mca.test-and-evaluation-master-plan-temp.md) Test and Evaluation Master Plan (TEMP) — *regulatory*
- [`req.mca.validated-on-line-life-cycle-threat-volt-report`](requirements/req.mca.validated-on-line-life-cycle-threat-volt-report.md) Validated On-line Life- cycle Threat (VOLT) Report — *regulatory*
- [`req.mca.waveform-analysis-application`](requirements/req.mca.waveform-analysis-application.md) Waveform Analysis Application — *regulatory*

## Requirements at Full-Rate Production / Full Deployment Decision (`mca.frp_dec`)

- [`req.mca.acquisition-approach-part-of-acquisition-strategy`](requirements/req.mca.acquisition-approach-part-of-acquisition-strategy.md) ACQUISITION APPROACH (Part of Acquisition Strategy) — *statutory*
- [`req.mca.acquisition-decision-memorandum-adm`](requirements/req.mca.acquisition-decision-memorandum-adm.md) Acquisition Decision Memorandum (ADM) — *mixed*
- [`req.mca.acquisition-program-baseline-apb`](requirements/req.mca.acquisition-program-baseline-apb.md) ACQUISITION PROGRAM BASELINE (APB) — *mixed*
- [`req.mca.acquisition-strategy`](requirements/req.mca.acquisition-strategy.md) ACQUISITION STRATEGY — *mixed*
- [`req.mca.affordability-analysis`](requirements/req.mca.affordability-analysis.md) Affordability Analysis — *regulatory*
- [`req.mca.business-strategy-part-of-acquisition-strategy`](requirements/req.mca.business-strategy-part-of-acquisition-strategy.md) BUSINESS STRATEGY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.clinger-cohen-act-cca-compliance`](requirements/req.mca.clinger-cohen-act-cca-compliance.md) CLINGER-COHEN ACT (CCA) COMPLIANCE — *mixed*
- [`req.mca.contracting-strategy-part-of-acquisition-strategy`](requirements/req.mca.contracting-strategy-part-of-acquisition-strategy.md) CONTRACTING STRATEGY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.cooperative-opportunities-part-of-acquisition-strategy`](requirements/req.mca.cooperative-opportunities-part-of-acquisition-strategy.md) COOPERATIVE OPPORTUNITIES (Part of Acquisition Strategy) — *statutory*
- [`req.mca.cost-analysis-requirements-description-card`](requirements/req.mca.cost-analysis-requirements-description-card.md) Cost Analysis Requirements Description (CARD) — *regulatory*
- [`req.mca.cybersecurity-strategy`](requirements/req.mca.cybersecurity-strategy.md) CYBERSECURITY STRATEGY — *mixed*
- [`req.mca.dod-component-cost-estimate`](requirements/req.mca.dod-component-cost-estimate.md) DoD Component Cost Estimate — *regulatory*
- [`req.mca.dod-component-cost-position`](requirements/req.mca.dod-component-cost-position.md) DoD Component Cost Position — *regulatory*
- [`req.mca.dod-component-live-fire-test-and-evaluation-lft-e-report`](requirements/req.mca.dod-component-live-fire-test-and-evaluation-lft-e-report.md) DoD Component Live Fire Test and Evaluation (LFT&E) Report — *regulatory*
- [`req.mca.dot-e-report-on-initial-operational-test-and-evaluation-iot-`](requirements/req.mca.dot-e-report-on-initial-operational-test-and-evaluation-iot-.md) DOT&E REPORT ON INITIAL OPERATIONAL TEST AND EVALUATION (IOT&E) — *statutory*
- [`req.mca.full-funding-certification-memorandum`](requirements/req.mca.full-funding-certification-memorandum.md) Full Funding Certification Memorandum — *regulatory*
- [`req.mca.general-equipment-valuation-part-of-acquisition-strategy`](requirements/req.mca.general-equipment-valuation-part-of-acquisition-strategy.md) GENERAL EQUIPMENT VALUATION (Part of Acquisition Strategy) — *statutory*
- [`req.mca.independent-cost-estimate-ice`](requirements/req.mca.independent-cost-estimate-ice.md) INDEPENDENT COST ESTIMATE (ICE) — *statutory*
- [`req.mca.independent-logistics-assessment`](requirements/req.mca.independent-logistics-assessment.md) INDEPENDENT LOGISTICS ASSESSMENT — *statutory*
- [`req.mca.independent-technical-risk-assessment-itra`](requirements/req.mca.independent-technical-risk-assessment-itra.md) INDEPENDENT TECHNICAL RISK ASSESSMENT (ITRA) — *mixed*
- [`req.mca.industrial-base-capability-considerations-part-of-acquisitio`](requirements/req.mca.industrial-base-capability-considerations-part-of-acquisitio.md) INDUSTRIAL BASE CAPABILITY CONSIDERATIONS (Part of Acquisition Strategy) — *mixed*
- [`req.mca.information-technology-and-national-security-system-interope`](requirements/req.mca.information-technology-and-national-security-system-interope.md) Information Technology and National Security System Interoperability Certification — *regulatory*
- [`req.mca.intellectual-property-ip-strategy-part-of-acquisition-strate`](requirements/req.mca.intellectual-property-ip-strategy-part-of-acquisition-strate.md) INTELLECTUAL PROPERTY (IP) STRATEGY (Part of Acquisition Strategy) — *mixed*
- [`req.mca.lft-e-report`](requirements/req.mca.lft-e-report.md) LFT&E REPORT — *statutory*
- [`req.mca.life-cycle-mission-data-plan`](requirements/req.mca.life-cycle-mission-data-plan.md) Life-Cycle Mission Data Plan — *mixed*
- [`req.mca.life-cycle-sustainment-plan`](requirements/req.mca.life-cycle-sustainment-plan.md) LIFE-CYCLE SUSTAINMENT PLAN — *mixed*
- [`req.mca.mobile-electrical-power-systems-meps`](requirements/req.mca.mobile-electrical-power-systems-meps.md) Mobile Electrical Power Systems (MEPS) — *regulatory*
- [`req.mca.modular-open-systems-approach-mosa-part-of-acquisition-strat`](requirements/req.mca.modular-open-systems-approach-mosa-part-of-acquisition-strat.md) MODULAR OPEN SYSTEMS APPROACH (MOSA) (Part of Acquisition Strategy) — *mixed*
- [`req.mca.multi-year-procurement-part-of-acquisition-strategy`](requirements/req.mca.multi-year-procurement-part-of-acquisition-strategy.md) MULTI-YEAR PROCUREMENT (Part of Acquisition Strategy) — *statutory*
- [`req.mca.operational-test-agency-ota-report-of-ot-e-results`](requirements/req.mca.operational-test-agency-ota-report-of-ot-e-results.md) Operational Test Agency (OTA) Report of OT&E Results — *regulatory*
- [`req.mca.operational-test-plan-otp`](requirements/req.mca.operational-test-plan-otp.md) OPERATIONAL TEST PLAN (OTP) — *mixed*
- [`req.mca.peshe-and-nepa-e-o-12114-compliance-schedule`](requirements/req.mca.peshe-and-nepa-e-o-12114-compliance-schedule.md) PESHE AND NEPA/E.O. 12114 COMPLIANCE SCHEDULE — *statutory*
- [`req.mca.product-support-including-sustainment-logistics-and-maintena`](requirements/req.mca.product-support-including-sustainment-logistics-and-maintena.md) PRODUCT SUPPORT (INCLUDING SUSTAINMENT, LOGISTICS, AND MAINTENANCE) (Part of Acquisition Strategy) — *statutory*
- [`req.mca.product-support-strategy-pss`](requirements/req.mca.product-support-strategy-pss.md) PRODUCT SUPPORT STRATEGY (PSS) — *mixed*
- [`req.mca.program-protection-plan-ppp`](requirements/req.mca.program-protection-plan-ppp.md) Program Protection Plan (PPP) — *regulatory*
- [`req.mca.reliability-and-maintainability-part-of-acquisition-strategy`](requirements/req.mca.reliability-and-maintainability-part-of-acquisition-strategy.md) RELIABILITY AND MAINTAINABILITY (Part of Acquisition Strategy) — *statutory*
- [`req.mca.request-for-proposal-rfp`](requirements/req.mca.request-for-proposal-rfp.md) Request for Proposal (RFP) — *regulatory*
- [`req.mca.risk-management-part-of-acquisition-strategy`](requirements/req.mca.risk-management-part-of-acquisition-strategy.md) RISK MANAGEMENT (Part of Acquisition Strategy) — *statutory*
- [`req.mca.should-cost-target`](requirements/req.mca.should-cost-target.md) Should Cost Target — *regulatory*
- [`req.mca.systems-engineering-plan-sep`](requirements/req.mca.systems-engineering-plan-sep.md) Systems Engineering Plan (SEP) — *regulatory*
- [`req.mca.termination-liability-estimate-part-of-acquisition-strategy`](requirements/req.mca.termination-liability-estimate-part-of-acquisition-strategy.md) TERMINATION LIABILITY ESTIMATE (Part of Acquisition Strategy) — *statutory*
- [`req.mca.test-and-evaluation-master-plan-temp`](requirements/req.mca.test-and-evaluation-master-plan-temp.md) Test and Evaluation Master Plan (TEMP) — *regulatory*
- [`req.mca.validated-on-line-life-cycle-threat-volt-report`](requirements/req.mca.validated-on-line-life-cycle-threat-volt-report.md) Validated On-line Life- cycle Threat (VOLT) Report — *regulatory*
- [`req.mca.waveform-analysis-application`](requirements/req.mca.waveform-analysis-application.md) Waveform Analysis Application — *regulatory*

## Requirements at Other (as required) (`mca.other`)

- [`req.mca.acquisition-decision-memorandum-adm`](requirements/req.mca.acquisition-decision-memorandum-adm.md) Acquisition Decision Memorandum (ADM) — *mixed*
- [`req.mca.acquisition-program-baseline-apb`](requirements/req.mca.acquisition-program-baseline-apb.md) ACQUISITION PROGRAM BASELINE (APB) — *mixed*
- [`req.mca.analysis-of-alternatives-aoa`](requirements/req.mca.analysis-of-alternatives-aoa.md) ANALYSIS OF ALTERNATIVES (AoA) — *statutory*
- [`req.mca.capability-development-document-cdd`](requirements/req.mca.capability-development-document-cdd.md) Capability Development Document (CDD) — *regulatory*
- [`req.mca.clinger-cohen-act-cca-compliance`](requirements/req.mca.clinger-cohen-act-cca-compliance.md) CLINGER-COHEN ACT (CCA) COMPLIANCE — *mixed*
- [`req.mca.cost-analysis-requirements-description-card`](requirements/req.mca.cost-analysis-requirements-description-card.md) Cost Analysis Requirements Description (CARD) — *regulatory*
- [`req.mca.critical-design-review-cdr-assessment`](requirements/req.mca.critical-design-review-cdr-assessment.md) Critical Design Review (CDR) Assessment — *regulatory*
- [`req.mca.dod-component-cost-estimate`](requirements/req.mca.dod-component-cost-estimate.md) DoD Component Cost Estimate — *regulatory*
- [`req.mca.dod-component-cost-position`](requirements/req.mca.dod-component-cost-position.md) DoD Component Cost Position — *regulatory*
- [`req.mca.dod-component-live-fire-test-and-evaluation-lft-e-report`](requirements/req.mca.dod-component-live-fire-test-and-evaluation-lft-e-report.md) DoD Component Live Fire Test and Evaluation (LFT&E) Report — *regulatory*
- [`req.mca.dt-e-program-assessment`](requirements/req.mca.dt-e-program-assessment.md) DT&E Program Assessment — *regulatory*
- [`req.mca.independent-cost-estimate-ice`](requirements/req.mca.independent-cost-estimate-ice.md) INDEPENDENT COST ESTIMATE (ICE) — *statutory*
- [`req.mca.independent-logistics-assessment`](requirements/req.mca.independent-logistics-assessment.md) INDEPENDENT LOGISTICS ASSESSMENT — *statutory*
- [`req.mca.independent-technical-risk-assessment-itra`](requirements/req.mca.independent-technical-risk-assessment-itra.md) INDEPENDENT TECHNICAL RISK ASSESSMENT (ITRA) — *mixed*
- [`req.mca.information-support-plan-isp`](requirements/req.mca.information-support-plan-isp.md) Information Support Plan (ISP) — *regulatory*
- [`req.mca.lft-e-report`](requirements/req.mca.lft-e-report.md) LFT&E REPORT — *statutory*
- [`req.mca.life-cycle-sustainment-plan`](requirements/req.mca.life-cycle-sustainment-plan.md) LIFE-CYCLE SUSTAINMENT PLAN — *mixed*
- [`req.mca.operational-test-agency-ota-report-of-ot-e-results`](requirements/req.mca.operational-test-agency-ota-report-of-ot-e-results.md) Operational Test Agency (OTA) Report of OT&E Results — *regulatory*
- [`req.mca.operational-test-plan-otp`](requirements/req.mca.operational-test-plan-otp.md) OPERATIONAL TEST PLAN (OTP) — *mixed*
- [`req.mca.post-implementation-review-pir`](requirements/req.mca.post-implementation-review-pir.md) POST IMPLEMENTATION REVIEW (PIR) — *statutory*
- [`req.mca.preservation-and-storage-of-unique-tooling-plan`](requirements/req.mca.preservation-and-storage-of-unique-tooling-plan.md) PRESERVATION AND STORAGE OF UNIQUE TOOLING PLAN — *statutory*
- [`req.mca.product-support-strategy-pss`](requirements/req.mca.product-support-strategy-pss.md) PRODUCT SUPPORT STRATEGY (PSS) — *mixed*
- [`req.mca.program-cost-fielding-and-performance-goals`](requirements/req.mca.program-cost-fielding-and-performance-goals.md) PROGRAM COST, FIELDING, AND PERFORMANCE GOALS — *statutory*
- [`req.mca.program-dt-e-assessment`](requirements/req.mca.program-dt-e-assessment.md) Program DT&E Assessment — *regulatory*
- [`req.mca.program-protection-plan-ppp`](requirements/req.mca.program-protection-plan-ppp.md) Program Protection Plan (PPP) — *regulatory*
- [`req.mca.spectrum-supportability-risk-assessment-ssra`](requirements/req.mca.spectrum-supportability-risk-assessment-ssra.md) Spectrum Supportability Risk Assessment (SSRA) — *regulatory*
- [`req.mca.sustainment-review`](requirements/req.mca.sustainment-review.md) SUSTAINMENT REVIEW — *statutory*
- [`req.mca.waveform-analysis-application`](requirements/req.mca.waveform-analysis-application.md) Waveform Analysis Application — *regulatory*

## Requirements at Recurring reporting (ongoing) (`recurring.mca`)

- [`req.mca.defense-acquisition-executive-summary-daes`](requirements/req.mca.defense-acquisition-executive-summary-daes.md) Defense Acquisition Executive Summary (DAES) — *regulatory*
- [`req.mca.modernized-selected-acquisition-report-msar`](requirements/req.mca.modernized-selected-acquisition-report-msar.md) MODERNIZED SELECTED ACQUISITION REPORT (MSAR) — *statutory*
- [`req.mca.unit-cost-report-ucr`](requirements/req.mca.unit-cost-report-ucr.md) UNIT COST REPORT (UCR) — *statutory*
- [`req.mca.evms-reporting.lt-20m`](requirements/req.mca.evms-reporting.lt-20m.md) EVMS reporting — < $20M (optional, PM discretion) — *unspecified*
- [`req.mca.evms-reporting.20m-to-100m`](requirements/req.mca.evms-reporting.20m-to-100m.md) EVMS reporting — ≥ $20M & < $100M — *unspecified*
- [`req.mca.evms-reporting.gte-100m`](requirements/req.mca.evms-reporting.gte-100m.md) EVMS reporting — ≥ $100M — *unspecified*

## Recurring requirements

- [`req.mca.defense-acquisition-executive-summary-daes`](requirements/req.mca.defense-acquisition-executive-summary-daes.md) Defense Acquisition Executive Summary (DAES)
- [`req.mca.modernized-selected-acquisition-report-msar`](requirements/req.mca.modernized-selected-acquisition-report-msar.md) MODERNIZED SELECTED ACQUISITION REPORT (MSAR)
- [`req.mca.unit-cost-report-ucr`](requirements/req.mca.unit-cost-report-ucr.md) UNIT COST REPORT (UCR)
- [`req.mca.evms-reporting.lt-20m`](requirements/req.mca.evms-reporting.lt-20m.md) EVMS reporting — < $20M (optional, PM discretion)
- [`req.mca.evms-reporting.20m-to-100m`](requirements/req.mca.evms-reporting.20m-to-100m.md) EVMS reporting — ≥ $20M & < $100M
- [`req.mca.evms-reporting.gte-100m`](requirements/req.mca.evms-reporting.gte-100m.md) EVMS reporting — ≥ $100M



---

## Section 7: Requirement: 10 U.S.C. 4251 MILESTONE A COMPLIANCE (req.mca.10-u-s-c-4251-milestone-a-compliance)

# req.mca.10-u-s-c-4251-milestone-a-compliance — 10 U.S.C. 4251 MILESTONE A COMPLIANCE

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_a=initial (initial submission vs. update) across those events.

## Plain language

10 U.S.C. 4251 MILESTONE A COMPLIANCE is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4251` — Title 10 U.S.C. § 4251 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs and major subprograms. By this table, the MDA does not have authority to delegate this requirement. 1. Before granting Milestone A approval for an MDAP or a major sub-program, the MDA must ensure that the program information is sufficient to warrant entry into TMRR; cost, schedule, technical, and performance tradeoffs do not overly constrain the future trade space; and plans to proceed into EMD are sound. 2. Additional statutory requirements include, but are not limited to, a written record of the decision, the Milestone Summary Report (see row later in this table), retention of Milestone A documentation, and congressional notification within 15 days. Refer to the statute for the complete and detailed listing of Milestone A statutory requirements.

## Excerpt (verbatim)

> STATUTORY for MDAPs and major subprograms. By this table, the MDA does not have authority to delegate this requirement. 1. Before granting Milestone A approval for an MDAP or a major sub-program, the MDA must ensure that the program information is sufficient to warrant entry into TMRR; cost, sche...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 0 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `fc468ac9b27d459daa0ba48fec784657175bffaaa237ee416f018e607d53a1c9` · note_captured: true



---

## Section 8: Requirement: 10 U.S.C. 4252 MILESTONE B COMPLIANCE (req.mca.10-u-s-c-4252-milestone-b-compliance)

# req.mca.10-u-s-c-4252-milestone-b-compliance — 10 U.S.C. 4252 MILESTONE B COMPLIANCE

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_b |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_b=initial (initial submission vs. update) across those events.

## Plain language

10 U.S.C. 4252 MILESTONE B COMPLIANCE is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4252` — Title 10 U.S.C. § 4252 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4402` — Title 10 U.S.C. § 4402 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs and major subprograms before Milestone B approval. By this table, the MDA does not have authority to delegate this requirement. Before granting Milestone B approval for an MDAP or a major subprogram, the MDA must ensure that the program is affordable; program information warrants entry into EMD; the MilDep Secretary and the Chief of the armed force concur with trade-offs; and the program complies with the modular open system approach requirements provided in 10 U.S.C. 4402. Refer to the statute for the complete and detailed listing of Milestone B statutory requirements.

## Excerpt (verbatim)

> STATUTORY for MDAPs and major subprograms before Milestone B approval. By this table, the MDA does not have authority to delegate this requirement. Before granting Milestone B approval for an MDAP or a major subprogram, the MDA must ensure that the program is affordable; program information warra...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 1 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `16f429bc7f4ccc9c4a9459648a9a8abcd3d9aeb2de34230d2cdedabb71a73649` · note_captured: true



---

## Section 9: Requirement: 10 U.S.C. 4253 MILESTONE C COMPLIANCE (req.mca.10-u-s-c-4253-milestone-c-compliance)

# req.mca.10-u-s-c-4253-milestone-c-compliance — 10 U.S.C. 4253 MILESTONE C COMPLIANCE

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_c |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_c=initial (initial submission vs. update) across those events.

## Plain language

10 U.S.C. 4253 MILESTONE C COMPLIANCE is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4253` — Title 10 U.S.C. § 4253 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Within 15 days of granting Milestone C approval for an MDAP, the MDA must provide the congressional defense committes (and, in the case of intelligence- related programs, the congressional intelligence committees) a brief Milestone C program summary report. This requirement is also addressed in the "Milestone Summary Report" row of this table. Refer to the statute for the complete and detailed listing of Milestone C reporting requirements.

## Excerpt (verbatim)

> STATUTORY. Within 15 days of granting Milestone C approval for an MDAP, the MDA must provide the congressional defense committes (and, in the case of intelligence- related programs, the congressional intelligence committees) a brief Milestone C program summary report. This requirement is also add...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 2 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `d2f7a47dd702c6d9d84c2b028af5c79ba3a0467a008833bc5dda7daa8985b5d7` · note_captured: true



---

## Section 10: Requirement: ACQUISITION APPROACH (Part of Acquisition Strategy) (req.mca.acquisition-approach-part-of-acquisition-strategy)

# req.mca.acquisition-approach-part-of-acquisition-strategy — ACQUISITION APPROACH (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

ACQUISITION APPROACH (Part of Acquisition Strategy) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `15 U.S.C. § 631` — Title 15 U.S.C. § 631 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4820` — Title 10 U.S.C. § 4820 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs and major systems. Describe the top-level business and technical management approach in sufficient detail to allow the MDA to assess (1) the viability of the approach; (2) the method of implementing laws and policies; and (3) program objectives. Provide a clear explanation of how the strategy is designed to be implemented within the available resources of time, funding, and management capacity. Discuss the tailoring that will address program requirements and constraints. Where appropriate, the strategy should consider the delivery of required capability in increments, each dependent on available, mature technology, and recognizing up front the need for future capability improvements. 10 U.S.C. 4211 explicitly requires the Acquisition Approach to address industrial base considerations in accordance with 10 U.S.C. 4820.

## Excerpt (verbatim)

> STATUTORY for MDAPs and major systems. Describe the top-level business and technical management approach in sufficient detail to allow the MDA to assess (1) the viability of the approach; (2) the method of implementing laws and policies; and (3) program objectives. Provide a clear explanation of ...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 3 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `fd70b574d2cdb7dddf1470681493d325a370f404e7a0d858b85633ddc94bd561` · note_captured: true



---

## Section 11: Requirement: Acquisition Decision Memorandum (ADM) (req.mca.acquisition-decision-memorandum-adm)

# req.mca.acquisition-decision-memorandum-adm — Acquisition Decision Memorandum (ADM)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.mdd, mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec, mca.other |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as mdd=initial, ms_a=initial, dev_rfp_rel=initial, ms_b=initial, ms_c=initial, frp_dec=initial, other=initial (initial submission vs. update) across those events.

## Plain language

Acquisition Decision Memorandum (ADM) is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4251` — Title 10 U.S.C. § 4251 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4252` — Title 10 U.S.C. § 4252 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Documents MDA decisions and direction. The approved AoA study guidance and study plan will be attached to the ADM. The ADM serves as the "written record" required by U.S. Code.

## Excerpt (verbatim)

> Regulatory. Documents MDA decisions and direction. The approved AoA study guidance and study plan will be attached to the ADM. The ADM serves as the "written record" required by U.S. Code.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 4 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `05798640b6459d38328b3c1a9654d9dff94ce23f11be91c9ebe920da4235e029` · note_captured: true



---

## Section 12: Requirement: ACQUISITION PROGRAM BASELINE (APB) (req.mca.acquisition-program-baseline-apb)

# req.mca.acquisition-program-baseline-apb — ACQUISITION PROGRAM BASELINE (APB)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec, mca.other |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as dev_rfp_rel=initial, ms_b=update, ms_c=update, frp_dec=update, other=update (initial submission vs. update) across those events.

## Plain language

ACQUISITION PROGRAM BASELINE (APB) is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4214` — Title 10 U.S.C. § 4214 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4377` — Title 10 U.S.C. § 4377 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs at Milestones B and C and the FRP decision; a Regulatory requirement at all other Program Type/Event combinations, including the required draft at Development RFP Release. For the APB, the draft due at RFP Release does not require CAE approval. The APB is not approved by the MDA until Milestone B. See the introductory text for the Acquisition Program Baselines Table and the Statutory Program Breach Definitions Table for reporting requirements at other than the identified decision points.

## Excerpt (verbatim)

> STATUTORY for MDAPs at Milestones B and C and the FRP decision; a Regulatory requirement at all other Program Type/Event combinations, including the required draft at Development RFP Release. For the APB, the draft due at RFP Release does not require CAE approval. The APB is not approved by the M...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 5 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `c52924677b215790b3f511303ae87632b0fc2a7701ba42c02218e25eb18380e8` · note_captured: true



---

## Section 13: Requirement: ACQUISITION STRATEGY (req.mca.acquisition-strategy)

# req.mca.acquisition-strategy — ACQUISITION STRATEGY

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

ACQUISITION STRATEGY is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs and major systems (including AIS programs that exceed the dollar thresholds for a "major system," as identified in DoDI 5000.85, Appendix 3A); Regulatory for other programs. 10 U.S.C. 4211 provides a comprehensive/detailed list of required strategy content; required content may be extended with regulatory requirements. Major changes to the program planning reflected in the Acquisition Strategy require MDA approval. 1. If the MDA revises the strategy for an MDAP or major defense subprogram because of a significant or critical change to the cost of the program or system, or a significant change to the schedule or performance of the program or system, the MDA must notify the congressional defense committees consistent with the Exceptions, Waivers, and Alternative Management and Reporting Requirements Table. 2. The MDA must review and re-approve the strategy upon a significant change to the schedule or performance of the program (or system), or if there has been a significant or critical change to the cost of the program (or system). 3. The strategy may also be reviewed and approved at any other time considered relevant by the MDA. A summary of the Product Support Strategy in the Acquisition Strategy is a regulatory requirement for all programs at all milestones and the FRP decision. Many of the acquisition strategy information requirements have a respective entry in this Table.

## Excerpt (verbatim)

> STATUTORY for MDAPs and major systems (including AIS programs that exceed the dollar thresholds for a "major system," as identified in DoDI 5000.85, Appendix 3A); Regulatory for other programs. 10 U.S.C. 4211 provides a comprehensive/detailed list of required strategy content; required content ma...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 6 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `6c407151d040faf0c0a1eb74995f632c71443069ebc9cad93a510ba5512a959b` · note_captured: true



---

## Section 14: Requirement: Affordability Analysis (req.mca.affordability-analysis)

# req.mca.affordability-analysis — Affordability Analysis

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.mdd, mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as mdd=initial, ms_a=update, dev_rfp_rel=update, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

Affordability Analysis is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Affordability analysis will be conducted prior to Milestone A (or Milestone B, if "B" is the initial milestone) and updated if program funding changes dictate a reassessment of affordability. The Affordability Analysis is used, in part, to support the development of programs goals pursuant to 10 U.S.C. 4271 and further described in DoDI 5000.85.

## Excerpt (verbatim)

> Regulatory. Affordability analysis will be conducted prior to Milestone A (or Milestone B, if "B" is the initial milestone) and updated if program funding changes dictate a reassessment of affordability. The Affordability Analysis is used, in part, to support the development of programs goals pur...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 7 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `7f194398da02bee69834ec8659647ba40815f7ce1af64dffe3b0a390ce29ba50` · note_captured: true



---

## Section 15: Requirement: ANALYSIS OF ALTERNATIVES (AoA) (req.mca.analysis-of-alternatives-aoa)

# req.mca.analysis-of-alternatives-aoa — ANALYSIS OF ALTERNATIVES (AoA)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_c, mca.other |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA (DCAPE evaluates and assesses AoAs for all ACAT I programs) |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=update, ms_c=update, other=update (initial submission vs. update) across those events.

## Plain language

ANALYSIS OF ALTERNATIVES (AoA) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `40 U.S.C. § 1131` — Title 40 U.S.C. § 1131 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4251` — Title 10 U.S.C. § 4251 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4252` — Title 10 U.S.C. § 4252 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `P.L. 106-398 § 811` — Public Law 106-398 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs at Milestone A through Milestone B. The DoD Component is responsible for performing the AoA consistent with the study guidance developed by the Director, Cost Assessment and Program Evaluation (DCAPE) and the study plan approved by DCAPE. DoDD 5105.84 details the responsibility of DCAPE for AoAs. 10 U.S.C. 4251, as amended by Section 802 of the FY2025 NDAA, allows for the conduct of early experimentation with a combatant commander to satisfy the statutory requirement for an AoA.

## Excerpt (verbatim)

> STATUTORY for MDAPs at Milestone A through Milestone B. The DoD Component is responsible for performing the AoA consistent with the study guidance developed by the Director, Cost Assessment and Program Evaluation (DCAPE) and the study plan approved by DCAPE. DoDD 5105.84 details the responsibilit...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 8 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `9fcc419ccbff947bfd42a016f91f62ee652ff250bb74d955611306373d0f56fb` · note_captured: true



---

## Section 16: Requirement: AoA Study Guidance and AoA Study Plan (req.mca.aoa-study-guidance-and-aoa-study-plan)

# req.mca.aoa-study-guidance-and-aoa-study-plan — AoA Study Guidance and AoA Study Plan

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.mdd |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DCAPE or DoD Component Equivalent |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as mdd=initial (initial submission vs. update) across those events.

## Plain language

AoA Study Guidance and AoA Study Plan is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 139a` — Title 10 U.S.C. § 139a <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `P.L. 116-92 § 832` — Public Law 116-92 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory requirements to guide the AoA. AoA Study Guidance informs the preparation of the AoA Study Plan. DCAPE will develop and issue the AoA Study Guidance for all MDAPs. AoA Study Guidance must be provided to DoD Component(s) for development of the AoA Study Plan, which the DoD Components submit to DCAPE for approval.

## Excerpt (verbatim)

> Regulatory requirements to guide the AoA. AoA Study Guidance informs the preparation of the AoA Study Plan. DCAPE will develop and issue the AoA Study Guidance for all MDAPs. AoA Study Guidance must be provided to DoD Component(s) for development of the AoA Study Plan, which the DoD Components su...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 9 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `222019e3378d3464b55bee4e3779918626250cf03a694f219d0f3616664e6f65` · note_captured: true



---

## Section 17: Requirement: BANDWIDTH REQUIREMENTS REVIEW (req.mca.bandwidth-requirements-review)

# req.mca.bandwidth-requirements-review — BANDWIDTH REQUIREMENTS REVIEW

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.dev_rfp_rel, mca.ms_b, mca.ms_c |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DoD CIO |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as dev_rfp_rel=initial, ms_b=update, ms_c=update (initial submission vs. update) across those events.

## Plain language

BANDWIDTH REQUIREMENTS REVIEW is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `P.L. 110-417 § 1047` — Public Law 110-417 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs and major weapon systems; Regulatory for all other programs. Bandwidth requirements data will be documented in the Information Support Plan (ISP). If the ISP is waived for a program, conformance with bandwidth review will be based on data provided in the Capability Development Document (CDD), consistent with the Net-Ready guidance in Enclosure C to Chairman of the Joint Chiefs of Staff Instruction (CJCSI) 5123.01I, Charter of The Joint Requirements Oversight Council and Implementation of the Joint Capabilities Integration and Development System.

## Excerpt (verbatim)

> STATUTORY for MDAPs and major weapon systems; Regulatory for all other programs. Bandwidth requirements data will be documented in the Information Support Plan (ISP). If the ISP is waived for a program, conformance with bandwidth review will be based on data provided in the Capability Development...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 10 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `105a52413cfd31362d4b3f1c7f3317b3007d6a273da9df0748bedaf74c566d47` · note_captured: true



---

## Section 18: Requirement: BENEFITS ANALYSIS AND DETERMINATION (Part of Acquisition Strategy) (req.mca.benefits-analysis-and-determination-part-of-acquisition-stra)

# req.mca.benefits-analysis-and-determination-part-of-acquisition-stra — BENEFITS ANALYSIS AND DETERMINATION (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=update, ms_c=update (initial submission vs. update) across those events.

## Plain language

BENEFITS ANALYSIS AND DETERMINATION (Part of Acquisition Strategy) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `15 U.S.C. § 644` — Title 15 U.S.C. § 644 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `15 U.S.C. § 657q` — Title 15 U.S.C. § 657q <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY; applies to bundled acquisitions only. Includes MARKET RESEARCH to determine whether consolidation of the requirements is necessary and justified. Required a Milestone C, if there was no Milestone B. 15 U.S.C. 632 defines a bundled contract as a contract that is entered into to meet requirements that are consolidated in a bundling of contract requirements. The term "bundling of contract requirements" means consolidating two or more procurement requirements for goods or services previously provided or performed under separate smaller contracts into a solicitation of offers for a single contract that is likely to be unsuitable for award to a small-business concern.

## Excerpt (verbatim)

> STATUTORY; applies to bundled acquisitions only. Includes MARKET RESEARCH to determine whether consolidation of the requirements is necessary and justified. Required a Milestone C, if there was no Milestone B. 15 U.S.C. 632 defines a bundled contract as a contract that is entered into to meet req...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 11 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `ce90fb7998672ef8183f285fabc09afb734e058bde481feb85731dad7ba5d330` · note_captured: true



---

## Section 19: Requirement: BUSINESS STRATEGY (Part of Acquisition Strategy) (req.mca.business-strategy-part-of-acquisition-strategy)

# req.mca.business-strategy-part-of-acquisition-strategy — BUSINESS STRATEGY (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

BUSINESS STRATEGY (Part of Acquisition Strategy) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`

## Verbatim note from AAFDID table row

> STATUTORY; the business strategy will describe the rationale for the contracting approach and how competition will be maintained at the system and subsystem levels throughout the program life cycle; the strategy will detail how contract incentives will be employed to support Department goals.

## Excerpt (verbatim)

> STATUTORY; the business strategy will describe the rationale for the contracting approach and how competition will be maintained at the system and subsystem levels throughout the program life cycle; the strategy will detail how contract incentives will be employed to support Department goals.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 12 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `cd1332b441fe5c0d28469e819e0865620e5d5dca802395cd6f9dd8f0e816a29b` · note_captured: true



---

## Section 20: Requirement: Capability Development Document (CDD) (req.mca.capability-development-document-cdd)

# req.mca.capability-development-document-cdd — Capability Development Document (CDD)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.cdd_val, mca.dev_rfp_rel, mca.ms_c, mca.other |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | JROC, JCB, or Component Validation |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, cdd_val=update, dev_rfp_rel=update, ms_c=update, other=update (initial submission vs. update) across those events.

## Plain language

Capability Development Document (CDD) is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `CJCSI 5123.01I` — CJCSI 5123.01I <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. A draft CDD is required at Milestone A; a validated CDD is required at the Development RFP Release Decision Point and informs Milestone B. If a requirements change is needed prior to Milestone C, the CDD will be updated and revalidated. An equivalent DoD Component-validated requirements document will satisfy the CDD requirement for certain information systems. For approval authorities, JROC is Joint Requirements Oversight Council; JCB is Joint Capabilities Board.

## Excerpt (verbatim)

> Regulatory. A draft CDD is required at Milestone A; a validated CDD is required at the Development RFP Release Decision Point and informs Milestone B. If a requirements change is needed prior to Milestone C, the CDD will be updated and revalidated. An equivalent DoD Component-validated requiremen...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 13 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `d34ea8dc2c4235027d5f868963beb3cb761648668820689fc343bb7a024be91a` · note_captured: true



---

## Section 21: Requirement: CLINGER-COHEN ACT (CCA) COMPLIANCE (req.mca.clinger-cohen-act-cca-compliance)

# req.mca.clinger-cohen-act-cca-compliance — CLINGER-COHEN ACT (CCA) COMPLIANCE

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.ms_b, mca.ms_c, mca.frp_dec, mca.other |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA and Component CIO or designee |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, ms_b=initial, ms_c=initial, frp_dec=initial, other=initial (initial submission vs. update) across those events.

## Plain language

CLINGER-COHEN ACT (CCA) COMPLIANCE is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.82` — DoDI 5000.82 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `P.L. 106-398 § 811` — Public Law 106-398 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for all programs that acquire information technology (IT); Regulatory for other programs. See DoDI 5000.82 for amplifying regulatory policy. A summary of required actions is in the CCA Compliance Table. The PM will report CCA compliance to the MDA and the Component CIO or designee. For IT within an MCA program employing an incremental development model, the program manager will report CCA compliance at each Milestone and/or Limited Deployment Decision Point for the IT.

## Excerpt (verbatim)

> STATUTORY for all programs that acquire information technology (IT); Regulatory for other programs. See DoDI 5000.82 for amplifying regulatory policy. A summary of required actions is in the CCA Compliance Table. The PM will report CCA compliance to the MDA and the Component CIO or designee. For ...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 14 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `6c66dd4a28a038fd1979ae104311a789760c66eb4925b2c5fa47f3bb69ef7a02` · note_captured: true



---

## Section 22: Requirement: Concept of Operations/Operational Mode Summary/Mission Profile (CONOPS/OMS/MP) (req.mca.concept-of-operations-operational-mode-summary-mission-profi)

# req.mca.concept-of-operations-operational-mode-summary-mission-profi — Concept of Operations/Operational Mode Summary/Mission Profile (CONOPS/OMS/MP)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_c |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DoD Component |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=update, ms_c=update (initial submission vs. update) across those events.

## Plain language

Concept of Operations/Operational Mode Summary/Mission Profile (CONOPS/OMS/MP) is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `CJCSI 5123.01, CJCSI 3010.02E JP 5-0` — CJCSI 5123.01, CJCSI 3010.02E JP 5-0 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. The CONOPS/OMS/MP is a Component-approved document that is derived from and consistent with the validated/approved capability requirements document. The CONOPS/OMS/MP describes the operational tasks, events, durations, frequency, and environment in which the materiel solution is expected to perform each mission and each phase of the mission. The CONOPS/OMS/MP will be provided to the MDA at the specified decision events and normally provided to industry as part of the RFP.

## Excerpt (verbatim)

> Regulatory. The CONOPS/OMS/MP is a Component-approved document that is derived from and consistent with the validated/approved capability requirements document. The CONOPS/OMS/MP describes the operational tasks, events, durations, frequency, and environment in which the materiel solution is expec...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 15 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `c4bd189654798d1297a7a3a0fa179cb1764ca6f1207a8612508a849f55d780c0` · note_captured: true



---

## Section 23: Requirement: CONTRACT-TYPE DETERMINATION (Part of Acquisition Strategy) (req.mca.contract-type-determination-part-of-acquisition-strategy)

# req.mca.contract-type-determination-part-of-acquisition-strategy — CONTRACT-TYPE DETERMINATION (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.dev_rfp_rel, mca.ms_b, mca.ms_c |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as dev_rfp_rel=initial, ms_b=initial, ms_c=initial (initial submission vs. update) across those events.

## Plain language

CONTRACT-TYPE DETERMINATION (Part of Acquisition Strategy) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `P.L. 109-364 § 818` — Public Law 109-364 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `P.L. 112-239 § 811` — Public Law 112-239 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Satisfied when the MDA approves the Acquisition Strategy with specified contract types. Only required for MDAPs at Development RFP Release and Milestones B and C. The MDA for an MDAP may conditionally approve the contract type selected for a development program at the Development RFP Release Decision Point, and give final approval at the time of Milestone B approval. The development contract type must be consistent with the level of program risk and may be either a fixed price or cost type contract. If selecting a cost-type contract or a contract utilizing certain incentive provisions, the MDA must comply with the conditions and reporting requirements listed in the Exceptions, Waivers, and Alternative Management and Reporting Requirements Table. The DoD MAY NOT enter into cost-type contracts for production of an MDAP unless compliant with the conditions and notifications listed in the Exceptions, Waivers, and Alternative Management and Reporting Requirements Table.

## Excerpt (verbatim)

> STATUTORY. Satisfied when the MDA approves the Acquisition Strategy with specified contract types. Only required for MDAPs at Development RFP Release and Milestones B and C. The MDA for an MDAP may conditionally approve the contract type selected for a development program at the Development RFP R...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 16 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `bf99e58462d6337b4ed681168b75812c2961a54dfbaf5d8d31aacd71cf114ef7` · note_captured: true



---

## Section 24: Requirement: CONTRACTING STRATEGY (Part of Acquisition Strategy) (req.mca.contracting-strategy-part-of-acquisition-strategy)

# req.mca.contracting-strategy-part-of-acquisition-strategy — CONTRACTING STRATEGY (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

CONTRACTING STRATEGY (Part of Acquisition Strategy) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `10 U.S.C. § 3453` — Title 10 U.S.C. § 3453 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2377`
- Current: `41 U.S.C. § 3306` — Title 41 U.S.C. § 3306 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY; discuss (1) the planned contract type and how it relates to risk management in each acquisition phase; (2) whether risk management enables the use of fixed- price elements in subsequent contracts; (3) market research; and (4) small business participation. Include the following sub-elements: CONTRACT-TYPE DETERMINATION; TERMINATION LIABILITY ESTIMATE.

## Excerpt (verbatim)

> STATUTORY; discuss (1) the planned contract type and how it relates to risk management in each acquisition phase; (2) whether risk management enables the use of fixed- price elements in subsequent contracts; (3) market research; and (4) small business participation. Include the following sub-elem...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 17 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `6575b34fbf9045b96ffcad309692c13b0f3834290bb76974cf4779201fd7c108` · note_captured: true



---

## Section 25: Requirement: COOPERATIVE OPPORTUNITIES (Part of Acquisition Strategy) (req.mca.cooperative-opportunities-part-of-acquisition-strategy)

# req.mca.cooperative-opportunities-part-of-acquisition-strategy — COOPERATIVE OPPORTUNITIES (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

COOPERATIVE OPPORTUNITIES (Part of Acquisition Strategy) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `10 U.S.C. § 2350a` — Title 10 U.S.C. § 2350a <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Due at the first program milestone review. The requirement to discuss opportunities for cooperative research and development will be satisfied via the International Involvement section in the Acquisition Strategy outline and will include consideration of foreign military sales. For programs responding to urgent needs, proven capabilities will be assessed during the COURSE OF ACTION ANALYSIS.

## Excerpt (verbatim)

> STATUTORY. Due at the first program milestone review. The requirement to discuss opportunities for cooperative research and development will be satisfied via the International Involvement section in the Acquisition Strategy outline and will include consideration of foreign military sales. For pro...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 18 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `5ab52ccc7a884affd21a31af5c996bfb9f412d83ad3fe531da4397bfad77adc7` · note_captured: true



---

## Section 26: Requirement: CORE LOGISTICS DETERMINATION / CORE LOGISTICS AND SUSTAINING WORKLOADS ESTIMATE (req.mca.core-logistics-determination-core-logistics-and-sustaining-w)

# req.mca.core-logistics-determination-core-logistics-and-sustaining-w — CORE LOGISTICS DETERMINATION / CORE LOGISTICS AND SUSTAINING WORKLOADS ESTIMATE

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.dev_rfp_rel, mca.ms_b, mca.ms_c |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA/DoD Component |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as dev_rfp_rel=initial, ms_b=update, ms_c=initial (initial submission vs. update) across those events.

## Plain language

CORE LOGISTICS DETERMINATION / CORE LOGISTICS AND SUSTAINING WORKLOADS ESTIMATE is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 2464` — Title 10 U.S.C. § 2464 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4251` — Title 10 U.S.C. § 4251 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4252` — Title 10 U.S.C. § 4252 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `P.L. 112-81 § 801` — Public Law 112-81 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Only the CORE LOGISTICS DETERMINATION is required at Milestone A. Required at Milestone C if there was no Milestone B. Documented in the PSS. By Milestone A, the PM with support of the DoD Component will document its determination of applicability of core depot-level maintenance and repair capability requirements in the PSS. For Milestone B, the PM with support of the DoD Component will attach the program's estimated requirements for maintenance, repair, and workloads to the PSS. By regulation, the program's maintenance planning will ensure that core depot-level maintenance and repair capabilities and capacity are established NLT 4 years after IOC. The PM will ensure that a depot source of repair designation is made NLT 90 days after the Critical Design Review. See the LCSP row, this table. Not required for AIS programs

## Excerpt (verbatim)

> STATUTORY. Only the CORE LOGISTICS DETERMINATION is required at Milestone A. Required at Milestone C if there was no Milestone B. Documented in the PSS. By Milestone A, the PM with support of the DoD Component will document its determination of applicability of core depot-level maintenance and re...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 19 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `ce829ab15bbdd100e45713b9d24390373654c26244b09f58e1158849e5678e69` · note_captured: true



---

## Section 27: Requirement: Cost Analysis Requirements Description (CARD) (req.mca.cost-analysis-requirements-description-card)

# req.mca.cost-analysis-requirements-description-card — Cost Analysis Requirements Description (CARD)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec, mca.other |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DoD Component |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_a=initial, dev_rfp_rel=update, ms_b=initial, ms_c=update, frp_dec=update, other=update (initial submission vs. update) across those events.

## Plain language

Cost Analysis Requirements Description (CARD) is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Procedures are specified in DoDI 5000.73. DoDI 5000.73 provides CAPE the authority to assess the sufficiency of the CARD prior to DoD Component approval. The DoD Component, with CAPE concurrence, will determine the CARD requirements for ACAT II and below programs.

## Excerpt (verbatim)

> Regulatory. Procedures are specified in DoDI 5000.73. DoDI 5000.73 provides CAPE the authority to assess the sufficiency of the CARD prior to DoD Component approval. The DoD Component, with CAPE concurrence, will determine the CARD requirements for ACAT II and below programs.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 20 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `db2b7ce21dcf3fa5b6e8b555cd8d910ccf717c4ec1cabdee1a7cf8077b1c89e2` · note_captured: true



---

## Section 28: Requirement: Critical Design Review (CDR) Assessment (req.mca.critical-design-review-cdr-assessment)

# req.mca.critical-design-review-cdr-assessment — Critical Design Review (CDR) Assessment

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.other |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as other=initial (initial submission vs. update) across those events.

## Plain language

Critical Design Review (CDR) Assessment is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.88` — DoDI 5000.88 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. USD(R&E) will conduct CDR assessments for ACAT ID programs. Components will conduct assessments on ACAT IB/IC programs. The CDR and associated CDR assessment are conducted after MS B and prior to MS C.

## Excerpt (verbatim)

> Regulatory. USD(R&E) will conduct CDR assessments for ACAT ID programs. Components will conduct assessments on ACAT IB/IC programs. The CDR and associated CDR assessment are conducted after MS B and prior to MS C.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 21 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `cf559a1e20207baf9aea0e34fb4ac772ea8d5a665484e7de671621ad41ce75cb` · note_captured: true



---

## Section 29: Requirement: CYBERSECURITY STRATEGY (req.mca.cybersecurity-strategy)

# req.mca.cybersecurity-strategy — CYBERSECURITY STRATEGY

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.mdd, mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DoD CIO or Component CIO |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as mdd=initial, ms_a=update, dev_rfp_rel=update, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

CYBERSECURITY STRATEGY is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `40 U.S.C. § 1131` — Title 40 U.S.C. § 1131 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 8500.01` — DoDI 8500.01 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.82` — DoDI 5000.82 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `P.L. 106-398 § 811` — Public Law 106-398 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for mission essential and mission critical technology, and a regulatory requirement for all other technology, including national security systems. The CYBERSECURITY STRATEGY reflects both the program's long-term approach for, and implementation of, cybersecurity throughout the program lifecycle. See DoDI 8500.01, DoDI 8510.01, and DoDI 5000.82. The CYBERSECURITY STRATEGY is a stand-alone appendix to the Program Protection Plan (PPP). The approved CYBERSECURITY STRATEGY is initially due before Milestone A, and will be updated, as needed, in each lifecycle phase and prior to receiving an ATO. The DoD CIO is the approval authority for MCA ACAT ID programs; the Component CIO is the approval authority for all other ACATs / acquisition pathways. See the Major Capability Acquisition Pathway Integration with Risk Management Framework guidance published on the DoD CIO Library for more information.

## Excerpt (verbatim)

> STATUTORY for mission essential and mission critical technology, and a regulatory requirement for all other technology, including national security systems. The CYBERSECURITY STRATEGY reflects both the program's long-term approach for, and implementation of, cybersecurity throughout the program l...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 22 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `196285f13f5d6a2e50cab8e3a716fea0f4c01b1904d190f9a7753573f7f64333` · note_captured: true



---

## Section 30: Requirement: Depot Source of Repair (DSOR) Determination (req.mca.depot-source-of-repair-dsor-determination)

# req.mca.depot-source-of-repair-dsor-determination — Depot Source of Repair (DSOR) Determination

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_b, mca.ms_c |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | ASD(S) or designee |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_b=update, ms_c=update (initial submission vs. update) across those events.

## Plain language

Depot Source of Repair (DSOR) Determination is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 46` — Title 10 U.S.C. § 46 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 4151.18` — DoDI 4151.18 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 4151.24` — DoDI 4151.24 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.91` — DoDI 5000.91 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. The Depot Source of Repair (DSOR) determination process applies to any program with an approved JCIDS capability requirements document when the APB is approved. Initial DSOR assignments are determined jointly between the Military Departments and the Office of the USD(A&S) for ACAT III and above programs. No later than 90 calendar days after the critical design review or equivalent, the designated authority will approve the DSOR Certification and Determination. The resulting DSOR assignments will be documented in the next update of the PSS, but no later than Milestone C or equivalent programmatic decision. 10 U.S.C Chapter 146 provides statutory language related to maintenance and repair activity.

## Excerpt (verbatim)

> Regulatory. The Depot Source of Repair (DSOR) determination process applies to any program with an approved JCIDS capability requirements document when the APB is approved. Initial DSOR assignments are determined jointly between the Military Departments and the Office of the USD(A&S) for ACAT III...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 23 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `473b264079a487f679dc05f10a20f03ba1ada15be78eb7c2b27da34d1dd75206` · note_captured: true



---

## Section 31: Requirement: Development RFP Release Cost Assessment (req.mca.development-rfp-release-cost-assessment)

# req.mca.development-rfp-release-cost-assessment — Development RFP Release Cost Assessment

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.dev_rfp_rel |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | CAPE |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as dev_rfp_rel=initial (initial submission vs. update) across those events.

## Plain language

Development RFP Release Cost Assessment is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Requirements and procedures for this assessment are specified in DoDI 5000.73.

## Excerpt (verbatim)

> Regulatory. Requirements and procedures for this assessment are specified in DoDI 5000.73.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 24 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `122d20b6d49ee1c37cc6db5ab7e30f1e5c2cb7395458db4c75a6d0eba5658d1d` · note_captured: true



---

## Section 32: Requirement: DoD Component Cost Estimate (req.mca.dod-component-cost-estimate)

# req.mca.dod-component-cost-estimate — DoD Component Cost Estimate

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.ms_b, mca.ms_c, mca.frp_dec, mca.other |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DoD Component |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_a=initial, ms_b=initial, ms_c=initial, frp_dec=initial, other=initial (initial submission vs. update) across those events.

## Plain language

DoD Component Cost Estimate is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. See the direction in DoDI 5000.73. The DoD Component will determine the cost estimating requirements for ACAT II and below programs.

## Excerpt (verbatim)

> Regulatory. See the direction in DoDI 5000.73. The DoD Component will determine the cost estimating requirements for ACAT II and below programs.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 25 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `2345107ff39e53aaad640ac2487b8892b60867df899e57e13de79134ba430343` · note_captured: true



---

## Section 33: Requirement: DoD Component Cost Position (req.mca.dod-component-cost-position)

# req.mca.dod-component-cost-position — DoD Component Cost Position

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.ms_b, mca.ms_c, mca.frp_dec, mca.other |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DoD Component |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_a=initial, ms_b=initial, ms_c=initial, frp_dec=initial, other=initial (initial submission vs. update) across those events.

## Plain language

DoD Component Cost Position is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Mandatory for MDAPs; documented DoD Component Cost Position must be signed by the appropriate DoD Component Deputy Assistant Secretary for Cost and Economics (or Defense Agency equivalent) and include a date of record.

## Excerpt (verbatim)

> Regulatory. Mandatory for MDAPs; documented DoD Component Cost Position must be signed by the appropriate DoD Component Deputy Assistant Secretary for Cost and Economics (or Defense Agency equivalent) and include a date of record.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 26 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `28ec5b46f48b24b9bb7b0cf1ec5b5147d3fb2b9de1938287b07bcfa5bb0be612` · note_captured: true



---

## Section 34: Requirement: DoD Component Live Fire Test and Evaluation (LFT&E) Report (req.mca.dod-component-live-fire-test-and-evaluation-lft-e-report)

# req.mca.dod-component-live-fire-test-and-evaluation-lft-e-report — DoD Component Live Fire Test and Evaluation (LFT&E) Report

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.frp_dec, mca.other |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | CAE |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as frp_dec=initial, other=initial (initial submission vs. update) across those events.

## Plain language

DoD Component Live Fire Test and Evaluation (LFT&E) Report is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.89` — DoDI 5000.89 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Programs on the Director, Operational Test and Evaluation (DOT&E) Oversight List for LFT&E oversight only; due upon completion of LFT&E.

## Excerpt (verbatim)

> Regulatory. Programs on the Director, Operational Test and Evaluation (DOT&E) Oversight List for LFT&E oversight only; due upon completion of LFT&E.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 27 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `785b73dde640e4533ea57cd26ff428849b980dcf2574d72418c7a26cdaed7512` · note_captured: true



---

## Section 35: Requirement: DOT&E REPORT ON INITIAL OPERATIONAL TEST AND EVALUATION (IOT&E) (req.mca.dot-e-report-on-initial-operational-test-and-evaluation-iot-)

# req.mca.dot-e-report-on-initial-operational-test-and-evaluation-iot- — DOT&E REPORT ON INITIAL OPERATIONAL TEST AND EVALUATION (IOT&E)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.frp_dec |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DOT&E |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as frp_dec=initial (initial submission vs. update) across those events.

## Plain language

DOT&E REPORT ON INITIAL OPERATIONAL TEST AND EVALUATION (IOT&E) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4171` — Title 10 U.S.C. § 4171 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2399`
- Current: `10 U.S.C. § 139` — Title 10 U.S.C. § 139 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.89` — DoDI 5000.89 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY; required for DOT&E Oversight List programs only. The DOT&E publishes an online list of programs under operational test and evaluation (OT&E) and LFT&E oversight at https://osd.deps.mil/org/dote-extranet/SitePages/Home.aspx (requires login with a Common Access Card (CAC)). A final decision to proceed beyond Low-Rate Initial Production (LRIP) or beyond Limited Deployment may not be made until the DOT&E has submitted the IOT&E Report to the Secretary of Defense, and the congressional defense committees have received that report. If DoD decides to proceed to operational use of the program or to make procurement funds available for the program before the MDA's FRP decision, the DOT&E's report will be submitted as soon as practicable after the DoD decision to proceed.

## Excerpt (verbatim)

> STATUTORY; required for DOT&E Oversight List programs only. The DOT&E publishes an online list of programs under operational test and evaluation (OT&E) and LFT&E oversight at https://osd.deps.mil/org/dote-extranet/SitePages/Home.aspx (requires login with a Common Access Card (CAC)). A final decis...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 28 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `5b0dedc9d745376ebef1f664ba996851b066f7ea24cacfcfba2d7d11dd95035d` · note_captured: true



---

## Section 36: Requirement: DT&E Program Assessment (req.mca.dt-e-program-assessment)

# req.mca.dt-e-program-assessment — DT&E Program Assessment

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.other |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | USD(R&E) or designee for ACAT IB & IC programs on DT&E oversight |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as dev_rfp_rel=initial, ms_b=update, ms_c=update, other=update (initial submission vs. update) across those events.

## Plain language

DT&E Program Assessment is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.89` — DoDI 5000.89 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory: For ACAT IB/IC programs on the T&E oversight list for which USD(R&E) did not conduct a DT&E sufficiency assessment, the USD(R&E) will provide the MDA with a program assessment at the Development RFP Release Decision Point and MS B and C. This will be updated to support the Operational Test Readiness Review (OTRR) or as requested by the MDA or PM.

## Excerpt (verbatim)

> Regulatory: For ACAT IB/IC programs on the T&E oversight list for which USD(R&E) did not conduct a DT&E sufficiency assessment, the USD(R&E) will provide the MDA with a program assessment at the Development RFP Release Decision Point and MS B and C. This will be updated to support the Operational...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 29 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `c3453f260338cee92af31458f447b678483e2e6d238e8be8885a7dab67b14917` · note_captured: true



---

## Section 37: Requirement: DT&E SUFFICIENCY ASSESSMENT (req.mca.dt-e-sufficiency-assessment)

# req.mca.dt-e-sufficiency-assessment — DT&E SUFFICIENCY ASSESSMENT

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_b, mca.ms_c |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | USD(R&E) or designee for ACAT ID; Component DT&E Official for ACAT IB & IC programs |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_b=initial, ms_c=initial (initial submission vs. update) across those events.

## Plain language

DT&E SUFFICIENCY ASSESSMENT is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 133a` — Title 10 U.S.C. § 133a <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4252` — Title 10 U.S.C. § 4252 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4253` — Title 10 U.S.C. § 4253 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.89` — DoDI 5000.89 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `P.L. 115-91 § 838` — Public Law 115-91 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY: USD(R&E) or designee will conduct the MS B and MS C DT&E sufficiency assessments for MDAPs for which the USD(A&S) is the MDA and report the DT&E sufficiency assessment determinations to the USD(A&S). The senior official within the Military Department, Defense Agency, or DoD Field Activity with responsibility for DT&E will conduct the MS B and MS C DT&E sufficiency assessments for MDAPs for which the MDA is the Service or Component Acquisition Executive. The DT&E Sufficiency Assessment will be part of the Milestone C program information.

## Excerpt (verbatim)

> STATUTORY: USD(R&E) or designee will conduct the MS B and MS C DT&E sufficiency assessments for MDAPs for which the USD(A&S) is the MDA and report the DT&E sufficiency assessment determinations to the USD(A&S). The senior official within the Military Department, Defense Agency, or DoD Field Activ...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 30 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `fe619573c8100549b233d98b6653c4cc6ac4964e2e07f2af937c323a71972fb7` · note_captured: true



---

## Section 38: Requirement: Exit Criteria (req.mca.exit-criteria)

# req.mca.exit-criteria — Exit Criteria

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=update, ms_c=initial (initial submission vs. update) across those events.

## Plain language

Exit Criteria is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `This table` — This table <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Exit criteria are specific events and accomplishments that must be achieved before a program can proceed to the designated acquisition phase covered by the criteria; documented in the ADM.

## Excerpt (verbatim)

> Regulatory. Exit criteria are specific events and accomplishments that must be achieved before a program can proceed to the designated acquisition phase covered by the criteria; documented in the ADM.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 31 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `e704142f174cd0acdf3e4070960ca2bbd6244591af7db6f8c5782374d34dfb90` · note_captured: true



---

## Section 39: Requirement: FREQUENCY ALLOCATION APPLICATION (DD FORM 1494) (req.mca.frequency-allocation-application-dd-form-1494)

# req.mca.frequency-allocation-application-dd-form-1494 — FREQUENCY ALLOCATION APPLICATION (DD FORM 1494)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.ms_b, mca.ms_c |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | National Telecommunications and Information Administration (NTIA) |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, ms_b=initial, ms_c=initial (initial submission vs. update) across those events.

## Plain language

FREQUENCY ALLOCATION APPLICATION (DD FORM 1494) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `47 U.S.C. § 305` — Title 47 U.S.C. § 305 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `P.L. 102-538 § 104` — Public Law 102-538 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for all systems/equipment that use the electromagnetic spectrum while operating in the United States and its possessions. The DD Form 1494, Application for Equipment Frequency Allocation, is available from https://www.esd.whs.mil/Directives/forms/dd1000_1499/DD1494/ . The Title 47 STATUTORY requirement for DoD milestone decision is satisfied when the NTIA has authorized national spectrum certification(s) for the program at Stage 1, 2, 3 or 4, as applicable, in response to submitted DD Form(s) 1494 by the program manager.

## Excerpt (verbatim)

> STATUTORY for all systems/equipment that use the electromagnetic spectrum while operating in the United States and its possessions. The DD Form 1494, Application for Equipment Frequency Allocation, is available from https://www.esd.whs.mil/Directives/forms/dd1000_1499/DD1494/ . The Title 47 STATU...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 32 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `762ee767a82feb3a66ea59506b35dc73938c93c182168385358aca027e75fa37` · note_captured: true



---

## Section 40: Requirement: Full Funding Certification Memorandum (req.mca.full-funding-certification-memorandum)

# req.mca.full-funding-certification-memorandum — Full Funding Certification Memorandum

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=initial, ms_c=initial, frp_dec=initial (initial submission vs. update) across those events.

## Plain language

Full Funding Certification Memorandum is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. See DoDI 5000.73 for details, including coordination requirements. The requirement at "Dev RFP Rel" reflects DoDI 5000.73 policy that requires a full funding certification statement to be included at the LRIP and FRP decisions.

## Excerpt (verbatim)

> Regulatory. See DoDI 5000.73 for details, including coordination requirements. The requirement at "Dev RFP Rel" reflects DoDI 5000.73 policy that requires a full funding certification statement to be included at the LRIP and FRP decisions.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 33 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `456609717f1ca432c16b44509dc653e1363a7c7b5bed27c743d5fca3a898d93f` · note_captured: true



---

## Section 41: Requirement: GENERAL EQUIPMENT VALUATION (Part of Acquisition Strategy) (req.mca.general-equipment-valuation-part-of-acquisition-strategy)

# req.mca.general-equipment-valuation-part-of-acquisition-strategy — GENERAL EQUIPMENT VALUATION (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_c, mca.frp_dec |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_c=initial, frp_dec=update (initial submission vs. update) across those events.

## Plain language

GENERAL EQUIPMENT VALUATION (Part of Acquisition Strategy) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `P.L. 101-576` — Public Law 101-576 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY; a program description that identifies contract-deliverable equipment items to include weapon systems, non-weapon systems, and other deliverable items; includes plan(s) to ensure that all deliverable equipment requiring capitalization is serially identified and valued. Only required at Milestone C; updated as necessary for the FRP Decision. The capitalization thresholds are unit costs at or above $1 million for Air Force and Navy general fund assets, and unit costs at or above $250 thousand for all internal use software and for other equipment assets for all other general and working capital funds. Ensure all contracts and contract systems are compliant with Financial Improvement and Audit Readiness (FIAR) requirements.

## Excerpt (verbatim)

> STATUTORY; a program description that identifies contract-deliverable equipment items to include weapon systems, non-weapon systems, and other deliverable items; includes plan(s) to ensure that all deliverable equipment requiring capitalization is serially identified and valued. Only required at ...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 34 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `139978f9062c38fc49be88857eb53df9beb0f64aec58c3c133e22ba2df470390` · note_captured: true



---

## Section 42: Requirement: INDEPENDENT COST ESTIMATE (ICE) (req.mca.independent-cost-estimate-ice)

# req.mca.independent-cost-estimate-ice — INDEPENDENT COST ESTIMATE (ICE)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.ms_b, mca.ms_c, mca.frp_dec, mca.other |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DCAPE |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_a=initial, ms_b=initial, ms_c=initial, frp_dec=initial, other=initial (initial submission vs. update) across those events.

## Plain language

INDEPENDENT COST ESTIMATE (ICE) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `Chapter 222 of Title 10 U.S.C.` — Chapter 222 of Title 10 U.S.C. <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs. DoDI 5000.73 provides detailed instructions.

## Excerpt (verbatim)

> STATUTORY for MDAPs. DoDI 5000.73 provides detailed instructions.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 35 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `70b39057e0a4853d74f140b0f34700ebad33e7c9cf9bc02e1f34236f995a3944` · note_captured: true



---

## Section 43: Requirement: INDEPENDENT LOGISTICS ASSESSMENT (req.mca.independent-logistics-assessment)

# req.mca.independent-logistics-assessment — INDEPENDENT LOGISTICS ASSESSMENT

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_b, mca.ms_c, mca.frp_dec, mca.other |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | IAW CAE-directed policy |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_b=initial, ms_c=initial, frp_dec=initial, other=initial (initial submission vs. update) across those events.

## Plain language

INDEPENDENT LOGISTICS ASSESSMENT is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4325` — Title 10 U.S.C. § 4325 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.91` — DoDI 5000.91 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for weapon system MDAPs only. Recurs NLT every 5 years after IOC. DoDI 5000.91 and the Independent Logistics Assessment Guidebook provide additional detail. Must be completed prior to key acquisition decision points including Milestones B and C and the FRP Decision. Results of the assessment will be reported to the Assistant Secretary of Defense (Sustainment) via the OSD Acquisition Information Repository (AIR).

## Excerpt (verbatim)

> STATUTORY for weapon system MDAPs only. Recurs NLT every 5 years after IOC. DoDI 5000.91 and the Independent Logistics Assessment Guidebook provide additional detail. Must be completed prior to key acquisition decision points including Milestones B and C and the FRP Decision. Results of the asses...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 36 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `b41d53d5a6e6b1dd5ab3dd5219496080f719b02bc7d45cd3994c27ee8f1474b2` · note_captured: true



---

## Section 44: Requirement: INDEPENDENT TECHNICAL RISK ASSESSMENT (ITRA) (req.mca.independent-technical-risk-assessment-itra)

# req.mca.independent-technical-risk-assessment-itra — INDEPENDENT TECHNICAL RISK ASSESSMENT (ITRA)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_b, mca.frp_dec, mca.other |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | USD(R&E) or as designated |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_b=initial, frp_dec=initial, other=initial (initial submission vs. update) across those events.

## Plain language

INDEPENDENT TECHNICAL RISK ASSESSMENT (ITRA) is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4272` — Title 10 U.S.C. § 4272 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4251` — Title 10 U.S.C. § 4251 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.88` — DoDI 5000.88 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. ITRAs will be conducted on all MDAPs prior to Milestone A approval as required by DoDI 5000.88. ITRAs are required by 10 U.S.C. 4272 for Milestone B approval, and any decision to enter into low-rate initial production or full rate production. ITRAs may also be conducted at the direction of the Secretary or Deputy Secretary. USD(R&E) will conduct and approve ITRAs for ACAT ID programs. Components will conduct ITRAs on ACAT IB/IC programs. USD(R&E) will determine ITRA approval authority for ACAT IB/IC programs. ITRAs inform the 10 U.S.C. 4251, 4252, and 4253 requirements. For programs for which an ITRA is conducted, a separate Technology Readiness Assessment (TRA) report is not required. Additional policy associated with ITRAs is included in DoDI 5000.88, and the Defense Acquisition University website provides informative support material.

## Excerpt (verbatim)

> STATUTORY. ITRAs will be conducted on all MDAPs prior to Milestone A approval as required by DoDI 5000.88. ITRAs are required by 10 U.S.C. 4272 for Milestone B approval, and any decision to enter into low-rate initial production or full rate production. ITRAs may also be conducted at the directio...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 37 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `7e9d8531a9903a4dd021c765bafa5e08d338e1972f523a0ccef27d2b3a149cf5` · note_captured: true



---

## Section 45: Requirement: INDUSTRIAL BASE CAPABILITY CONSIDERATIONS (Part of Acquisition Strategy) (req.mca.industrial-base-capability-considerations-part-of-acquisitio)

# req.mca.industrial-base-capability-considerations-part-of-acquisitio — INDUSTRIAL BASE CAPABILITY CONSIDERATIONS (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

INDUSTRIAL BASE CAPABILITY CONSIDERATIONS (Part of Acquisition Strategy) is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `10 U.S.C. § 4820` — Title 10 U.S.C. § 4820 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.60` — DoDI 5000.60 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs; Regulatory for others. Summarizes the results of the industrial base capabilities' analysis. The OSD Office of Industrial Base Policy hosts a number of resources providing detailed manufacturing and industrial base policy and guidance.

## Excerpt (verbatim)

> STATUTORY for MDAPs; Regulatory for others. Summarizes the results of the industrial base capabilities' analysis. The OSD Office of Industrial Base Policy hosts a number of resources providing detailed manufacturing and industrial base policy and guidance.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 38 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `25777ca660a138b575c9e8f8794893748793c7a8c2a34d22d611a59fe18f6363` · note_captured: true



---

## Section 46: Requirement: Information Support Plan (ISP) (req.mca.information-support-plan-isp)

# req.mca.information-support-plan-isp — Information Support Plan (ISP)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.dev_rfp_rel, mca.ms_c, mca.other |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DoD Component or as delegated |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as dev_rfp_rel=initial, ms_c=update, other=update (initial submission vs. update) across those events.

## Plain language

Information Support Plan (ISP) is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 8330.01` — DoDI 8330.01 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Applicable to all IT, including NSS. A draft[^4] is due for Development RFP Release; approved at Milestone B. Unless waived, the plan is updated at the Critical Design Review. The ISP of record is due prior to Milestone C; an updated ISP of record may be required during O&S. Enter data on-line at https://gtg.csd.disa.mil/ (requires an account and login with CAC). DoDI 8320.02 and DoDI 8410.03 provide related policy for data sharing, IT services, and network management.

## Excerpt (verbatim)

> Regulatory. Applicable to all IT, including NSS. A draft[^4] is due for Development RFP Release; approved at Milestone B. Unless waived, the plan is updated at the Critical Design Review. The ISP of record is due prior to Milestone C; an updated ISP of record may be required during O&S. Enter dat...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 39 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `9df6c11c35fd8ea847b0e11bb0d0e32862462d52daa89cf69ed5291aa64f8092` · note_captured: true



---

## Section 47: Requirement: Information Technology and National Security System Interoperability Certification (req.mca.information-technology-and-national-security-system-interope)

# req.mca.information-technology-and-national-security-system-interope — Information Technology and National Security System Interoperability Certification

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.frp_dec |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | JITC or DoD Component |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as frp_dec=initial (initial submission vs. update) across those events.

## Plain language

Information Technology and National Security System Interoperability Certification is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 8330.01` — DoDI 8330.01 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Applicable to all IT, including NSS. Testing completed before or during OT&E. The Joint Interoperability Test Command (JITC) certifies interoperability of IT with joint, multinational, and/or interagency interoperability requirements. DoD Components certify all other IT. Certification must occur prior to deployment.

## Excerpt (verbatim)

> Regulatory. Applicable to all IT, including NSS. Testing completed before or during OT&E. The Joint Interoperability Test Command (JITC) certifies interoperability of IT with joint, multinational, and/or interagency interoperability requirements. DoD Components certify all other IT. Certification...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 40 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `04c0a59259c37b192b18ebd45fe3a2004e8a679efb2efd6141a7f34ba2309104` · note_captured: true



---

## Section 48: Requirement: Initial Capabilities Document (ICD) (req.mca.initial-capabilities-document-icd)

# req.mca.initial-capabilities-document-icd — Initial Capabilities Document (ICD)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.mdd |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | JROC, JCB, or Component Validation |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as mdd=initial (initial submission vs. update) across those events.

## Plain language

Initial Capabilities Document (ICD) is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `CJCSI 5123.01I` — CJCSI 5123.01I <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. The ICD is the fundamental requirements document establishing validated capability requirements; required for the MDD.

## Excerpt (verbatim)

> Regulatory. The ICD is the fundamental requirements document establishing validated capability requirements; required for the MDD.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 41 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `49bacdfa4c64933656a7e57f19e1cd626fde1b9c5c2e2720e24b29c5cf4acfde` · note_captured: true



---

## Section 49: Requirement: INTELLECTUAL PROPERTY (IP) STRATEGY (Part of Acquisition Strategy) (req.mca.intellectual-property-ip-strategy-part-of-acquisition-strate)

# req.mca.intellectual-property-ip-strategy-part-of-acquisition-strate — INTELLECTUAL PROPERTY (IP) STRATEGY (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

INTELLECTUAL PROPERTY (IP) STRATEGY (Part of Acquisition Strategy) is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 3771` — Title 10 U.S.C. § 3771 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `DoDI 5010.44` — DoDI 5010.44 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for major weapon systems and subsystems; Regulatory for other program types. The IP Strategy must be updated as appropriate to support and account for evolving IP considerations associated with the award and administration of all contracts throughout the program life cycle. Becomes part of the Product Support Strategy (PSS) during Operations and Support (O&S). Title 10, Chapter 275, provides statute regarding the management of proprietary data and data rights.

## Excerpt (verbatim)

> STATUTORY for major weapon systems and subsystems; Regulatory for other program types. The IP Strategy must be updated as appropriate to support and account for evolving IP considerations associated with the award and administration of all contracts throughout the program life cycle. Becomes part...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 42 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `b38337de23bcbf1e16bb8d259865277bdf301d56b96ec03e17deed702638b31d` · note_captured: true



---

## Section 50: Requirement: Item Unique Identification Implementation Plan (req.mca.item-unique-identification-implementation-plan)

# req.mca.item-unique-identification-implementation-plan — Item Unique Identification Implementation Plan

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | CAE or as delegated |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=update, ms_b=update, ms_c=update (initial submission vs. update) across those events.

## Plain language

Item Unique Identification Implementation Plan is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 8320.04` — DoDI 8320.04 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Design considerations related to unique identification are included in the Systems Engineering Plan (SEP).

## Excerpt (verbatim)

> Regulatory. Design considerations related to unique identification are included in the Systems Engineering Plan (SEP).

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 43 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `c104ccb8f4e9e999c7aabb1b1f1032286cac70649d087aa54e2ce1f6a7c4458f` · note_captured: true



---

## Section 51: Requirement: LFT&E REPORT (req.mca.lft-e-report)

# req.mca.lft-e-report — LFT&E REPORT

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.frp_dec, mca.other |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DOT&E |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as frp_dec=initial, other=initial (initial submission vs. update) across those events.

## Plain language

LFT&E REPORT is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4172` — Title 10 U.S.C. § 4172 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2366`

## Verbatim note from AAFDID table row

> STATUTORY. A covered system may not proceed beyond LRIP until realistic survivability testing of the system is completed and the report is submitted to the Secretary of Defense and the congressional defense committees. A major munition program or a missile program may not proceed beyond LRIP until realistic lethality testing of the program is completed and the report is submitted to the Secretary of Defense and the congressional defense committees. 10 U.S.C. 4172 defines "realistic survivability testing" and "realistic lethality testing".

## Excerpt (verbatim)

> STATUTORY. A covered system may not proceed beyond LRIP until realistic survivability testing of the system is completed and the report is submitted to the Secretary of Defense and the congressional defense committees. A major munition program or a missile program may not proceed beyond LRIP unti...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 44 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `24aaad88f30832176632a2b889c4935f3eeb1df94f30455b028babebaf78c29c` · note_captured: true



---

## Section 52: Requirement: Life-Cycle Mission Data Plan (req.mca.life-cycle-mission-data-plan)

# req.mca.life-cycle-mission-data-plan — Life-Cycle Mission Data Plan

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DoD Component |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=update, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

Life-Cycle Mission Data Plan is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `P.L. 106-398 § 811` — Public Law 106-398 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory; only required if the system is dependent on Intelligence Mission Data. A draft[^4] update is due for Development RFP Release; approved at Milestone B.

## Excerpt (verbatim)

> Regulatory; only required if the system is dependent on Intelligence Mission Data. A draft[^4] update is due for Development RFP Release; approved at Milestone B.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 45 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `21e3b213fd443a28d019c0b2b4fe0165c94a6e094b39de92b2b1025d7aa58033` · note_captured: true



---

## Section 53: Requirement: LIFE-CYCLE SUSTAINMENT PLAN (req.mca.life-cycle-sustainment-plan)

# req.mca.life-cycle-sustainment-plan — LIFE-CYCLE SUSTAINMENT PLAN

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.ms_b, mca.ms_c, mca.frp_dec, mca.other |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | USD(A&S) or designee, CAE or designee |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, ms_b=update, ms_c=update, frp_dec=update, other=update (initial submission vs. update) across those events.

## Plain language

LIFE-CYCLE SUSTAINMENT PLAN is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4324` — Title 10 U.S.C. § 4324 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2337`
- Current: `DoDI 5000.91` — DoDI 5000.91 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY: An approved Life Cycle Sustainment Plan (LCSP) is required for covered systems (i.e., MDAPs) at Milestone B IAW Section 4324 of Title 10 U.S.C. Regulatory: IAW DoDI 5000.91, an LCSP4 is also required at MS A, and an update is required for the RFP Release decision point. A tailored LCSP is required for non-covered systems, starting at Milestone A. USD(A&S), or as designated, will approve the LCSP for an ACAT ID program or special interest program. DoD component heads will approve LCSPs for ACAT IB, ACAT IC, or below programs unless delegated. DoDI 5000.91 establishes policy for the LCSP and identifies statutory requirements; guidance is available at www.waru.edu/tools/product-support-manager-psm- guidebook. While the Product Support Strategy (PSS) is also identified in this table, it is part of the LCSP.

## Excerpt (verbatim)

> STATUTORY: An approved Life Cycle Sustainment Plan (LCSP) is required for covered systems (i.e., MDAPs) at Milestone B IAW Section 4324 of Title 10 U.S.C. Regulatory: IAW DoDI 5000.91, an LCSP4 is also required at MS A, and an update is required for the RFP Release decision point. A tailored LCSP...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 46 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `4f86729159d4699e8e21b342a4fe8973d692d815c5cce650900c54ad32ddaac2` · note_captured: true



---

## Section 54: Requirement: LOW-RATE INITIAL PRODUCTION (LRIP) QUANTITY (req.mca.low-rate-initial-production-lrip-quantity)

# req.mca.low-rate-initial-production-lrip-quantity — LOW-RATE INITIAL PRODUCTION (LRIP) QUANTITY

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.dev_rfp_rel, mca.ms_b |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as dev_rfp_rel=initial, ms_b=update (initial submission vs. update) across those events.

## Plain language

LOW-RATE INITIAL PRODUCTION (LRIP) QUANTITY is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4231` — Title 10 U.S.C. § 4231 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs and ACAT II programs; Regulatory for other programs. A preliminary quantity is determined at the Development RFP Release Decision Point; the final LRIP quantity is determined at Milestone B. The LRIP quantity will be documented in the ADM. For programs on the DOT&E Oversight List, LRIP quantities must equal or exceed the numbers required for testing as identified in the approved Test and Evaluation Master Plan (TEMP). Additional compliance details are provided in the cited section of U.S.C.

## Excerpt (verbatim)

> STATUTORY for MDAPs and ACAT II programs; Regulatory for other programs. A preliminary quantity is determined at the Development RFP Release Decision Point; the final LRIP quantity is determined at Milestone B. The LRIP quantity will be documented in the ADM. For programs on the DOT&E Oversight L...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 47 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `b41b739575429665dc8969931a71e9df0ae6258e29b1347d94d93354661b7426` · note_captured: true



---

## Section 55: Requirement: MARKET RESEARCH (Part of Acquisition Strategy) (req.mca.market-research-part-of-acquisition-strategy)

# req.mca.market-research-part-of-acquisition-strategy — MARKET RESEARCH (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.mdd, mca.ms_a, mca.dev_rfp_rel |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as mdd=initial, ms_a=update, dev_rfp_rel=update (initial submission vs. update) across those events.

## Plain language

MARKET RESEARCH (Part of Acquisition Strategy) is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 3453` — Title 10 U.S.C. § 3453 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2377`
- Current: `41 U.S.C. § 3306` — Title 41 U.S.C. § 3306 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. A stand-alone Regulatory requirement at MDD. STATUTORY updates (as part of the ACQUISITION STRATEGY) required at Milestone A and the Development RFP release point; not required thereafter. Conducted to reduce the duplication of existing technologies and products, and to understand potential materiel solutions, technology maturity, and potential sources, to assure maximum participation of small business concerns, and possible strategies to acquire them. For programs responding to urgent needs, included in the Course of Action Approach at the Development Milestone. Note: The cited sections of U.S.C. provide statutory direction.

## Excerpt (verbatim)

> STATUTORY. A stand-alone Regulatory requirement at MDD. STATUTORY updates (as part of the ACQUISITION STRATEGY) required at Milestone A and the Development RFP release point; not required thereafter. Conducted to reduce the duplication of existing technologies and products, and to understand pote...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 48 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `92bdc6c3dd98a242529b4a5dd9d36428b479f93d7bbaf2c1a7dba0043752029f` · note_captured: true



---

## Section 56: Requirement: MILESTONE SUMMARY REPORT (req.mca.milestone-summary-report)

# req.mca.milestone-summary-report — MILESTONE SUMMARY REPORT

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.ms_b, mca.ms_c |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA through the DAE to Congress |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_a=initial, ms_b=initial, ms_c=initial (initial submission vs. update) across those events.

## Plain language

MILESTONE SUMMARY REPORT is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4251` — Title 10 U.S.C. § 4251 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4252` — Title 10 U.S.C. § 4252 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4253` — Title 10 U.S.C. § 4253 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs. Report due NLT 15 days after milestone approval for all MDAPs and major subprograms of MDAPs. Required content and reporting procedures are described in the respective section of U.S. Code. The Milestone Summary Report satisfies the statutory requirement for "a written record of the milestone decision."

## Excerpt (verbatim)

> STATUTORY for MDAPs. Report due NLT 15 days after milestone approval for all MDAPs and major subprograms of MDAPs. Required content and reporting procedures are described in the respective section of U.S. Code. The Milestone Summary Report satisfies the statutory requirement for "a written record...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 49 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `69aa0378e6825c7f275bfd92db1b73495d3e9658625074ed6bffc587c16f9070` · note_captured: true



---

## Section 57: Requirement: Mobile Electrical Power Systems (MEPS) (req.mca.mobile-electrical-power-systems-meps)

# req.mca.mobile-electrical-power-systems-meps — Mobile Electrical Power Systems (MEPS)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | PM Responsibility |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

Mobile Electrical Power Systems (MEPS) is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 4120.11` — DoDI 4120.11 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Applicable to all programs that require MEPS equipment. PMs will coordinate through their Service MEPS Office in accordance with DoDI 4120.11. DoDI 4120.11 establishes the principal policy associated with DoD MEPS management.

## Excerpt (verbatim)

> Regulatory. Applicable to all programs that require MEPS equipment. PMs will coordinate through their Service MEPS Office in accordance with DoDI 4120.11. DoDI 4120.11 establishes the principal policy associated with DoD MEPS management.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 50 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `964fe5bded031633edc62c2705a2bc8ca20b656ffe4e1f3a86eadccdbe8a6734` · note_captured: true



---

## Section 58: Requirement: MODULAR OPEN SYSTEMS APPROACH (MOSA) (Part of Acquisition Strategy) (req.mca.modular-open-systems-approach-mosa-part-of-acquisition-strat)

# req.mca.modular-open-systems-approach-mosa-part-of-acquisition-strat — MODULAR OPEN SYSTEMS APPROACH (MOSA) (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

MODULAR OPEN SYSTEMS APPROACH (MOSA) (Part of Acquisition Strategy) is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4401` — Title 10 U.S.C. § 4401 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4402` — Title 10 U.S.C. § 4402 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs; Regulatory for other programs. Describe how a MOSA will or will not be used to evolve system capability, improve interoperability, reduce cost or schedule, and refresh technology. Planning will be consistent with the discussion in DoDI 5000.85, Para. 3C.3.a.(5).

## Excerpt (verbatim)

> STATUTORY for MDAPs; Regulatory for other programs. Describe how a MOSA will or will not be used to evolve system capability, improve interoperability, reduce cost or schedule, and refresh technology. Planning will be consistent with the discussion in DoDI 5000.85, Para. 3C.3.a.(5).

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 51 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `d973a1b614bcc970ade5ab23d1b1ae0ee0a4c0d5690a6c98ac0dd33d29518756` · note_captured: true



---

## Section 59: Requirement: MULTI-YEAR PROCUREMENT (Part of Acquisition Strategy) (req.mca.multi-year-procurement-part-of-acquisition-strategy)

# req.mca.multi-year-procurement-part-of-acquisition-strategy — MULTI-YEAR PROCUREMENT (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

MULTI-YEAR PROCUREMENT (Part of Acquisition Strategy) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 3501` — Title 10 U.S.C. § 3501 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2306b`
- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY; when appropriate, include a summary discussion of multi-year procurement (further discussed in DoDI 5000.73).

## Excerpt (verbatim)

> STATUTORY; when appropriate, include a summary discussion of multi-year procurement (further discussed in DoDI 5000.73).

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 52 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `6ee43a9d50849c4f4251e022dfd14c868246cc52d2659815750276151e4075b7` · note_captured: true



---

## Section 60: Requirement: NAVWAR Compliance Determination (req.mca.navwar-compliance-determination)

# req.mca.navwar-compliance-determination — NAVWAR Compliance Determination

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.ms_b, mca.ms_c |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, ms_b=initial, ms_c=initial (initial submission vs. update) across those events.

## Plain language

NAVWAR Compliance Determination is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 4650.08` — DoDI 4650.08 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Applicable to all programs producing or using positioning, navigation, and timing (PNT) information. The MDA confirms that the program has complied with procedures identified in DoDI 4650.08, including planned testing and evaluation.

## Excerpt (verbatim)

> Regulatory. Applicable to all programs producing or using positioning, navigation, and timing (PNT) information. The MDA confirms that the program has complied with procedures identified in DoDI 4650.08, including planned testing and evaluation.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 53 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `88722c9eb377489fb641750775999978dabf057d834df243cea08fc04a65791b` · note_captured: true



---

## Section 61: Requirement: Operational Test Agency (OTA) Report of OT&E Results (req.mca.operational-test-agency-ota-report-of-ot-e-results)

# req.mca.operational-test-agency-ota-report-of-ot-e-results — Operational Test Agency (OTA) Report of OT&E Results

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.frp_dec, mca.other |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | OTA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as frp_dec=initial, other=initial (initial submission vs. update) across those events.

## Plain language

Operational Test Agency (OTA) Report of OT&E Results is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `This table` — This table <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Required earlier than the FRP decision if early operational assessments or operational testing are conducted.

## Excerpt (verbatim)

> Regulatory. Required earlier than the FRP decision if early operational assessments or operational testing are conducted.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 54 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `92be5d70cfd2fac3889cfd659c81659081c43645c9de79e423d17089c6d67a95` · note_captured: true



---

## Section 62: Requirement: OPERATIONAL TEST PLAN (OTP) (req.mca.operational-test-plan-otp)

# req.mca.operational-test-plan-otp — OPERATIONAL TEST PLAN (OTP)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.frp_dec, mca.other |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DOT&E or Component equivalent |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as frp_dec=initial, other=initial (initial submission vs. update) across those events.

## Plain language

OPERATIONAL TEST PLAN (OTP) is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4171` — Title 10 U.S.C. § 4171 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2399`
- Current: `DoDI 5000.89` — DoDI 5000.89 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY/Regulatory. An OTP, approved before the start of OT&E, is mandatory for all programs. Approval by DOT&E is a STATUTORY requirement for programs on the DOT&E Oversight list. DoD Component-equivalent approval is a Regulatory requirement for all other programs.

## Excerpt (verbatim)

> STATUTORY/Regulatory. An OTP, approved before the start of OT&E, is mandatory for all programs. Approval by DOT&E is a STATUTORY requirement for programs on the DOT&E Oversight list. DoD Component-equivalent approval is a Regulatory requirement for all other programs.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 55 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `63ea6fd6379ad2e957ae177eb8e023c4d8ded855b34116f1c6aa808f32e62726` · note_captured: true



---

## Section 63: Requirement: PESHE AND NEPA/E.O. 12114 COMPLIANCE SCHEDULE (req.mca.peshe-and-nepa-e-o-12114-compliance-schedule)

# req.mca.peshe-and-nepa-e-o-12114-compliance-schedule — PESHE AND NEPA/E.O. 12114 COMPLIANCE SCHEDULE

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA or designee |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_b=initial, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

PESHE AND NEPA/E.O. 12114 COMPLIANCE SCHEDULE is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `42 U.S.C. § 4321` — Title 42 U.S.C. § 4321 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. The Programmatic Environment, Safety, and Occupational Health Evaluation (PESHE) and National Environmental Policy Act (NEPA) / Executive Order (E.O.) 12114 Compliance Schedule is approved by the MDA or designee. Related design considerations must be included in the SEP; related operations or sustainment considerations after Milestone C will be included in the PSS.

## Excerpt (verbatim)

> STATUTORY. The Programmatic Environment, Safety, and Occupational Health Evaluation (PESHE) and National Environmental Policy Act (NEPA) / Executive Order (E.O.) 12114 Compliance Schedule is approved by the MDA or designee. Related design considerations must be included in the SEP; related operat...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 56 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `0a5bb2eca14b7ecce06fadaaa7529e9162265b089cc37e7c27728de0a1234677` · note_captured: true



---

## Section 64: Requirement: POST IMPLEMENTATION REVIEW (PIR) (req.mca.post-implementation-review-pir)

# req.mca.post-implementation-review-pir — POST IMPLEMENTATION REVIEW (PIR)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.other |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | Functional Sponsor |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as other=initial (initial submission vs. update) across those events.

## Plain language

POST IMPLEMENTATION REVIEW (PIR) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `40 U.S.C. § 1131` — Title 40 U.S.C. § 1131 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.82` — DoDI 5000.82 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Responds to statute that requires Federal Agencies to compare actual program results with established performance objectives. The PIR is a process that aggregates information needed to successfully evaluate the degree to which a capability has been achieved. The preparation of the TEMP and the MDA's decision to proceed with FRP satisfy the requirement for weapons systems. DoD Components will plan, conduct, and document the required review for IT systems and NSS post IOC. Approval by the Functional Sponsor will require coordination with the Component CIO.

## Excerpt (verbatim)

> STATUTORY. Responds to statute that requires Federal Agencies to compare actual program results with established performance objectives. The PIR is a process that aggregates information needed to successfully evaluate the degree to which a capability has been achieved. The preparation of the TEMP...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 57 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `bd07c9d648ea25a8da5c12e845cda01d273e6a9980aa4da7d67ed1d6dc844385` · note_captured: true



---

## Section 65: Requirement: PRELIMINARY DESIGN REVIEW (PDR) ASSESSMENT (req.mca.preliminary-design-review-pdr-assessment)

# req.mca.preliminary-design-review-pdr-assessment — PRELIMINARY DESIGN REVIEW (PDR) ASSESSMENT

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_b |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_b=initial (initial submission vs. update) across those events.

## Plain language

PRELIMINARY DESIGN REVIEW (PDR) ASSESSMENT is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4252` — Title 10 U.S.C. § 4252 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.88` — DoDI 5000.88 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. USD(R&E) will conduct and approve PDR assessments for ACAT ID programs. Components will conduct PDR assessments on ACAT IB/IC programs.

## Excerpt (verbatim)

> STATUTORY. USD(R&E) will conduct and approve PDR assessments for ACAT ID programs. Components will conduct PDR assessments on ACAT IB/IC programs.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 58 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `147bc73cdf64b4be140d7fa04df68f151814d932ebe072729358f3f13fa1544b` · note_captured: true



---

## Section 66: Requirement: PRESERVATION AND STORAGE OF UNIQUE TOOLING PLAN (req.mca.preservation-and-storage-of-unique-tooling-plan)

# req.mca.preservation-and-storage-of-unique-tooling-plan — PRESERVATION AND STORAGE OF UNIQUE TOOLING PLAN

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_c, mca.other |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_c=initial, other=update (initial submission vs. update) across those events.

## Plain language

PRESERVATION AND STORAGE OF UNIQUE TOOLING PLAN is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `P.L. 110-417 § 1047` — Public Law 110-417 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Part of the PSS. The MDA must approve the plan prior to Milestone C approval; updated only as necessary thereafter. The plan must identify any contract clauses, facilities, and funding required to preserve and to store the unique tooling associated with the production of the MDAP hardware through the end of the service life of the end item. See paragraph 4.11.g in DoDI 5000.91 for details; see also PSS row, this table.

## Excerpt (verbatim)

> STATUTORY. Part of the PSS. The MDA must approve the plan prior to Milestone C approval; updated only as necessary thereafter. The plan must identify any contract clauses, facilities, and funding required to preserve and to store the unique tooling associated with the production of the MDAP hardw...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 59 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `cc4e310c908e8d07978e0cfe7b92d1ae89da4a517e30c4ad04cca593be472ad8` · note_captured: true



---

## Section 67: Requirement: PRODUCT SUPPORT (INCLUDING SUSTAINMENT, LOGISTICS, AND MAINTENANCE) (Part of Acquisition Strategy) (req.mca.product-support-including-sustainment-logistics-and-maintena)

# req.mca.product-support-including-sustainment-logistics-and-maintena — PRODUCT SUPPORT (INCLUDING SUSTAINMENT, LOGISTICS, AND MAINTENANCE) (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

PRODUCT SUPPORT (INCLUDING SUSTAINMENT, LOGISTICS, AND MAINTENANCE) (Part of Acquisition Strategy) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 2464` — Title 10 U.S.C. § 2464 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 2466` — Title 10 U.S.C. § 2466 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`

## Verbatim note from AAFDID table row

> STATUTORY. For MDAPS, major systems, and business systems, content requirements of an Acquisition Strategy will ensure that each strategy will: consider requirements related to product support, logistics, maintenance, and sustainment IAW 10 U.S.C. 2464 and 2466.

## Excerpt (verbatim)

> STATUTORY. For MDAPS, major systems, and business systems, content requirements of an Acquisition Strategy will ensure that each strategy will: consider requirements related to product support, logistics, maintenance, and sustainment IAW 10 U.S.C. 2464 and 2466.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 60 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `a727263ce7f902e3c7bd3cd5453d84f3db70c362c0ab8daf57d5552bf6b9a9b0` · note_captured: true



---

## Section 68: Requirement: PRODUCT SUPPORT STRATEGY (PSS) (req.mca.product-support-strategy-pss)

# req.mca.product-support-strategy-pss — PRODUCT SUPPORT STRATEGY (PSS)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec, mca.other |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | USD(A&S) or designee, CAE or designee |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=update, ms_b=update, ms_c=update, frp_dec=update, other=update (initial submission vs. update) across those events.

## Plain language

PRODUCT SUPPORT STRATEGY (PSS) is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4324` — Title 10 U.S.C. § 4324 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2337`
- Current: `DoDI 5000.91` — DoDI 5000.91 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs; regulatory for other program. A draft[^4] update is due for the Development RFP Release; approved at Milestone B. The PSS is part of the Life Cycle Sustainment Plan and satisfies the statutory product support strategy requirement of 10 U.S.C. 4324. USD(A&S), or designee, will approve the PSS for ACAT ID programs and USD(A&S)-designated business system or special interest programs. The CAE, or designee, will approve the PSS for an ACAT IB, or IC or below program. See DoDI 5000.91 for PSS details. The PSS has the following annexes: Core Logistics Analysis (row above); IP Strategy (row above); Preservation and Storage of Unique Tooling Plan (row above); Product Support Business Case Analysis (10 U.S.C. 4324 and DoDI 5000.91); Programmatic, Environment, Safety, and Occupational Health (ESOH) (PESHE) (row below); Replaced System sustainment Plan (row below); and System Disposal Plan (10 U.S.C. 4252, DoDI 4160.28, DoD 4160.21-M, DoD 4160.28-M and DoDI 5000.91).

## Excerpt (verbatim)

> STATUTORY for MDAPs; regulatory for other program. A draft[^4] update is due for the Development RFP Release; approved at Milestone B. The PSS is part of the Life Cycle Sustainment Plan and satisfies the statutory product support strategy requirement of 10 U.S.C. 4324. USD(A&S), or designee, will...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 61 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `1fd8e49937a6135643a30ddf621675b25cfcb7b20f449a4cf47b23d8ca1898ab` · note_captured: true



---

## Section 69: Requirement: PROGRAM COST, FIELDING, AND PERFORMANCE GOALS (req.mca.program-cost-fielding-and-performance-goals)

# req.mca.program-cost-fielding-and-performance-goals — PROGRAM COST, FIELDING, AND PERFORMANCE GOALS

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.other |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_a=initial, other=update (initial submission vs. update) across those events.

## Plain language

PROGRAM COST, FIELDING, AND PERFORMANCE GOALS is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4271` — Title 10 U.S.C. § 4271 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. The MDA must establish program cost, fielding, and performance goals (also called targets) before funds are obligated for technology development, systems development, or production of an MDAP. These goals will replace affordability goals and caps for MDAPs proceeding through Milestone A (or the initial milestone event) after October 1, 2017. * (Other) If following Milestone A, the estimated procurement unit cost for the program or the estimated date for IOC for the baseline description for the program exceeds the program cost or fielding targets established by the MDA, the MDA will re-assess the program and, if justified, increase the program cost target and/or increase the fielding target prior to the next milestone or production decision in consultation with OSD advisors. The new goals must be approved before the program can proceed through a milestone event.

## Excerpt (verbatim)

> STATUTORY. The MDA must establish program cost, fielding, and performance goals (also called targets) before funds are obligated for technology development, systems development, or production of an MDAP. These goals will replace affordability goals and caps for MDAPs proceeding through Milestone ...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 62 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `52b3e9c96e4f56beb7158fe4354d1a8d8bac6317bbebfe8cd300dbe220b74cc9` · note_captured: true



---

## Section 70: Requirement: Program DT&E Assessment (req.mca.program-dt-e-assessment)

# req.mca.program-dt-e-assessment — Program DT&E Assessment

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.other |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | USD(R&E) or designee for ACAT IB & IC programs on DT&E oversight |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as dev_rfp_rel=initial, ms_b=update, ms_c=update, other=update (initial submission vs. update) across those events.

## Plain language

Program DT&E Assessment is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.89` — DoDI 5000.89 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory: For ACAT IB/IC programs on the T&E oversight list for which USD(R&E) did not conduct a DT&E sufficiency assessment, the USD(R&E) will provide the MDA with a program assessment at the Development RFP Release Decision Point and at MSs B and C. The program assessment will be based on the completed DT&E and any operational T&E activities completed to date, and will address the adequacy of the program planning, the implications of testing results to date, and the risks to successfully meeting the goals of the remaining T&E events in the program. The assessment will be updated to support the Operational Test Readiness Review or as requested by the MDA or PM.

## Excerpt (verbatim)

> Regulatory: For ACAT IB/IC programs on the T&E oversight list for which USD(R&E) did not conduct a DT&E sufficiency assessment, the USD(R&E) will provide the MDA with a program assessment at the Development RFP Release Decision Point and at MSs B and C. The program assessment will be based on the...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 63 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `65ed441d510812758a126ea66b1f4d1188e3616d302a13f4641790d6236012b6` · note_captured: true



---

## Section 71: Requirement: Program Protection Plan (PPP) (req.mca.program-protection-plan-ppp)

# req.mca.program-protection-plan-ppp — Program Protection Plan (PPP)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.ms_b, mca.ms_c, mca.frp_dec, mca.other |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | USD(R&E) for ACAT ID; CAE (or designee) for all other programs |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, ms_b=update, ms_c=update, frp_dec=update, other=update (initial submission vs. update) across those events.

## Plain language

Program Protection Plan (PPP) is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5200.39` — DoDI 5200.39 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5200.44` — DoDI 5200.44 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.83` — DoDI 5000.83 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. After the Full Rate Production or Full Deployment decision, the PPP will transition to the PM responsible for system sustainment and disposal. The PPP includes appropriate appendixes or links to required information. For all programs under USD(A&S) oversight, the office of the USD(R&E) will be the approval authority for the PPP; for all other ACATs, the official designated by the DoD Component head will be the approval authority.

## Excerpt (verbatim)

> Regulatory. After the Full Rate Production or Full Deployment decision, the PPP will transition to the PM responsible for system sustainment and disposal. The PPP includes appropriate appendixes or links to required information. For all programs under USD(A&S) oversight, the office of the USD(R&E...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 64 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `fb158cdce098bc026dc0c4c6027645489fdd7dab3397bc352f52b5c6ae767bef` · note_captured: true



---

## Section 72: Requirement: RELIABILITY AND MAINTAINABILITY (Part of Acquisition Strategy) (req.mca.reliability-and-maintainability-part-of-acquisition-strategy)

# req.mca.reliability-and-maintainability-part-of-acquisition-strategy — RELIABILITY AND MAINTAINABILITY (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

RELIABILITY AND MAINTAINABILITY (Part of Acquisition Strategy) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4328` — Title 10 U.S.C. § 4328 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2443`

## Verbatim note from AAFDID table row

> STATUTORY; For MDAPs and Major Systems, the PM must, as part of the ACQUISITION STRATEGY: Include measurable requirements for engineering activities and design specifications for R&M for TMRR, EMD and Production solicitations; otherwise justify in writing the determination to exclude engineering activities and design specifications for reliability or maintainability from the solicitation. Indicate if sustainment factors, including R&M, are included in the process for source selection; Describe incentive fees and penalties (as appropriate) to incentivize achievement of design specification requirements for R&M in all EMD and Production solicitations and contracts. The MDA will notify the congressional defense committees upon entering into an EMD or Production contract that includes incentive fees or penalties.

## Excerpt (verbatim)

> STATUTORY; For MDAPs and Major Systems, the PM must, as part of the ACQUISITION STRATEGY: Include measurable requirements for engineering activities and design specifications for R&M for TMRR, EMD and Production solicitations; otherwise justify in writing the determination to exclude engineering ...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 65 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `ab78e0d5d06838fa3b77b82d09711186652c3c24927328558aee131e17cad10d` · note_captured: true



---

## Section 73: Requirement: REPLACED SYSTEM SUSTAINMENT PLAN (req.mca.replaced-system-sustainment-plan)

# req.mca.replaced-system-sustainment-plan — REPLACED SYSTEM SUSTAINMENT PLAN

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.ms_b |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DoD Component |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_a=initial, ms_b=initial (initial submission vs. update) across those events.

## Plain language

REPLACED SYSTEM SUSTAINMENT PLAN is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4321` — Title 10 U.S.C. § 4321 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. May be submitted as early as Milestone A, but no later than Milestone B. Required when an MDAP replaces an existing system and the capability of the old system remains necessary and relevant during fielding of and transition to the new system. The plan must provide for the appropriate level of budgeting for sustainment of the old system, the schedule for developing and fielding the new system, and an analysis of the ability of the existing system to maintain mission capability against relevant threats. Is an annex to the PSS.

## Excerpt (verbatim)

> STATUTORY. May be submitted as early as Milestone A, but no later than Milestone B. Required when an MDAP replaces an existing system and the capability of the old system remains necessary and relevant during fielding of and transition to the new system. The plan must provide for the appropriate ...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 66 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `9bc6f3a9eed10988f57b6517cd020aeb6004ff67f20a3b38f4f3916044f84392` · note_captured: true



---

## Section 74: Requirement: Request for Proposal (RFP) (req.mca.request-for-proposal-rfp)

# req.mca.request-for-proposal-rfp — Request for Proposal (RFP)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_c, mca.frp_dec |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA is release authority |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_c=initial, frp_dec=initial (initial submission vs. update) across those events.

## Plain language

Request for Proposal (RFP) is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `Federal Acquisition Regulation (FAR) Subpart 15.203` — Federal Acquisition Regulation (FAR) Subpart 15.203 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. RFPs are issued as necessary; they include specifications, deliverable lists, and statement of work. See also Defense Federal Acquisition Regulation Supplement (DFARS) subpart 201.170 and Class Deviation 2019-O00010, dated August 20, 2019, for peer review requirements. When the DAE is the MDA, the peer review, as described in the Defense Federal Acquisition Regulation Supplement subpart 201.170, will be conducted and provide the basis for the PM's recommendation for RFP approval to the MDA. For acquisitions where government property will be provided to a contractor for the performance of a contract, a business case analysis must be performed, demonstrating it is in the government's best interest to provide government property, otherwise the contract could not be performed. In addition, the solicitation and ensuing contract must have the appropriate government property clause and mandatory clauses incorporated. ADDITIONAL SOURCES: FAR 45.102.b and DFARS 245.103-70.

## Excerpt (verbatim)

> Regulatory. RFPs are issued as necessary; they include specifications, deliverable lists, and statement of work. See also Defense Federal Acquisition Regulation Supplement (DFARS) subpart 201.170 and Class Deviation 2019-O00010, dated August 20, 2019, for peer review requirements. When the DAE is...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 67 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `07d8b58789fda3633a11e52b1b3ea148de900dcb3787b449f3a9b3a35add580b` · note_captured: true



---

## Section 75: Requirement: RISK MANAGEMENT (Part of Acquisition Strategy) (req.mca.risk-management-part-of-acquisition-strategy)

# req.mca.risk-management-part-of-acquisition-strategy — RISK MANAGEMENT (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

RISK MANAGEMENT (Part of Acquisition Strategy) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `10 U.S.C. § 4212` — Title 10 U.S.C. § 4212 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431b`

## Verbatim note from AAFDID table row

> STATUTORY; include a comprehensive approach to risk management and mitigation. Planning will be consistent with the risk management and competitive prototyping discussions in DoDI 5000.85. If prototyping is not used, explain why.

## Excerpt (verbatim)

> STATUTORY; include a comprehensive approach to risk management and mitigation. Planning will be consistent with the risk management and competitive prototyping discussions in DoDI 5000.85. If prototyping is not used, explain why.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 68 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `2810ce0ecfab953b4b32063c2d1314dec66e293361a2c1cff9c5b15452916aec` · note_captured: true



---

## Section 76: Requirement: Should Cost Target (req.mca.should-cost-target)

# req.mca.should-cost-target — Should Cost Target

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=initial, ms_c=initial, frp_dec=initial (initial submission vs. update) across those events.

## Plain language

Should Cost Target is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. "Should cost" is a regulatory tool designed to proactively target cost reduction and drive productivity improvement into programs. Paragraph 3C.3.c.(2) in Appendix 3C of DoDI 5000.85 provides additional detail on "Should Cost."

## Excerpt (verbatim)

> Regulatory. "Should cost" is a regulatory tool designed to proactively target cost reduction and drive productivity improvement into programs. Paragraph 3C.3.c.(2) in Appendix 3C of DoDI 5000.85 provides additional detail on "Should Cost."

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 69 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `49a3c9b56925bea39cd8b513e3d5cbdea76e080e165081eafcbf79cac5470d0c` · note_captured: true



---

## Section 77: Requirement: SMALL BUSINESS INNOVATION RESEARCH (SBIR)/SMALL BUSINESS TECHNOLOGY TRANSFER (STTR) PROGRAM TECHNOLOGIES (Part of Acquisition Strategy) (req.mca.small-business-innovation-research-sbir-small-business-techn)

# req.mca.small-business-innovation-research-sbir-small-business-techn — SMALL BUSINESS INNOVATION RESEARCH (SBIR)/SMALL BUSINESS TECHNOLOGY TRANSFER (STTR) PROGRAM TECHNOLOGIES (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.ms_c |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA/SAE Monitor |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, ms_c=initial (initial submission vs. update) across those events.

## Plain language

SMALL BUSINESS INNOVATION RESEARCH (SBIR)/SMALL BUSINESS TECHNOLOGY TRANSFER (STTR) PROGRAM TECHNOLOGIES (Part of Acquisition Strategy) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `15 U.S.C. § 638` — Title 15 U.S.C. § 638 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. PMs will establish goals for applying SBIR and STTR technologies in programs of record and incentivize primes to meet those goals. For contracts with a value at or above $100 million, PMs will establish goals for the transition of Phase III technologies in subcontracting plans and require primes to report the number and dollar amount of Phase III SBIR or STTR contracts. Not required at Milestone B.

## Excerpt (verbatim)

> STATUTORY. PMs will establish goals for applying SBIR and STTR technologies in programs of record and incentivize primes to meet those goals. For contracts with a value at or above $100 million, PMs will establish goals for the transition of Phase III technologies in subcontracting plans and requ...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 70 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `8e9becffaf49ba0448c537137d830360f28d872462ff763ea41af24d2b6d07ce` · note_captured: true



---

## Section 78: Requirement: Spectrum Supportability Risk Assessment (SSRA) (req.mca.spectrum-supportability-risk-assessment-ssra)

# req.mca.spectrum-supportability-risk-assessment-ssra — Spectrum Supportability Risk Assessment (SSRA)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.ms_b, mca.ms_c, mca.other |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | Component CIO or designee |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, ms_b=initial, ms_c=initial, other=initial (initial submission vs. update) across those events.

## Plain language

Spectrum Supportability Risk Assessment (SSRA) is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 4650.01` — DoDI 4650.01 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Applicable to all systems/equipment that use the electromagnetic spectrum in the United States and in other host nations. Due at milestone reviews and prior to requesting authorization to operate (for other than testing) in the United States or in host nations.

## Excerpt (verbatim)

> Regulatory. Applicable to all systems/equipment that use the electromagnetic spectrum in the United States and in other host nations. Due at milestone reviews and prior to requesting authorization to operate (for other than testing) in the United States or in host nations.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 71 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `9c9b7edede47bab131fa3f94c81152e00eb1cba700110559964e64684e7de97e` · note_captured: true



---

## Section 79: Requirement: SUSTAINMENT REVIEW (req.mca.sustainment-review)

# req.mca.sustainment-review — SUSTAINMENT REVIEW

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.other |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | CAE |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as other=initial (initial submission vs. update) across those events.

## Plain language

SUSTAINMENT REVIEW is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4323` — Title 10 U.S.C. § 4323 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2441`
- Current: `DoDI 5000.91` — DoDI 5000.91 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Component Secretaries will conduct a SUSTAINMENT REVIEW (SR) of each MDAP and major weapon system no less than every 5 years after declaration of a program's/ system's IOC and throughout the program life cycle to assess the product support strategy, performance, and O&S costs of the weapon system. The results of the SR will be documented in a memorandum by the relevant decision authority. The Secretary concerned will make the memorandum and supporting documentation for each SR available to the USD(A&S) within 30 days after the review is completed. The Secretary concerned will use availability and reliability thresholds and cost estimates as the basis for the circumstances that prompt such a review.

## Excerpt (verbatim)

> STATUTORY. Component Secretaries will conduct a SUSTAINMENT REVIEW (SR) of each MDAP and major weapon system no less than every 5 years after declaration of a program's/ system's IOC and throughout the program life cycle to assess the product support strategy, performance, and O&S costs of the we...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 72 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `d520da8cbfbaeba77fa4b68a6b115ce940726cc01ca4b246e87e34f018ae3b77` · note_captured: true



---

## Section 80: Requirement: Systems Engineering Plan (SEP) (req.mca.systems-engineering-plan-sep)

# req.mca.systems-engineering-plan-sep — Systems Engineering Plan (SEP)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | USD(R&E) (for ACAT ID) or MDA or designee |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=update, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

Systems Engineering Plan (SEP) is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.88` — DoDI 5000.88 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. The MDA, or designee, is the approval authority for ACAT IB/IC SEPs, and below. The SEP approval authority for ACAT ID programs will be the USD(R&E) or delegated authority. The SEP will be approved before each release of acquisition Requests for Proposal (RFP) involving prototyping, technology maturation, risk reduction, engineering and manufacturing development, or production contracts. The SEP will be updated after contract award, if needed. A SEP outline and additional engineering guidance are available at https://www.cto.mil/sea/pg/ .

## Excerpt (verbatim)

> Regulatory. The MDA, or designee, is the approval authority for ACAT IB/IC SEPs, and below. The SEP approval authority for ACAT ID programs will be the USD(R&E) or delegated authority. The SEP will be approved before each release of acquisition Requests for Proposal (RFP) involving prototyping, t...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 73 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `7f470b97d58527723736e8bfad8f9712b739b2217b68e8f55b4401fc5d7f689a` · note_captured: true



---

## Section 81: Requirement: TECHNOLOGY READINESS ASSESSMENT (TRA) (req.mca.technology-readiness-assessment-tra)

# req.mca.technology-readiness-assessment-tra — TECHNOLOGY READINESS ASSESSMENT (TRA)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.dev_rfp_rel, mca.ms_b, mca.ms_c |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | ITRA approval authority |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as dev_rfp_rel=initial, ms_b=update, ms_c=initial (initial submission vs. update) across those events.

## Plain language

TECHNOLOGY READINESS ASSESSMENT (TRA) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `10 U.S.C. § 4252` — Title 10 U.S.C. § 4252 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4272` — Title 10 U.S.C. § 4272 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. For programs for which an ITRA is conducted, a Technology Readiness Assessment (TRA) report is not required. Programs will continue to assess and document the technology maturity of all critical technologies consistent with the TRA Guidance.

## Excerpt (verbatim)

> STATUTORY. For programs for which an ITRA is conducted, a Technology Readiness Assessment (TRA) report is not required. Programs will continue to assess and document the technology maturity of all critical technologies consistent with the TRA Guidance.

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 74 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `ba9fcb1b12574421536c151f56f97d56ee1e1636c7a45abf50195d7696745680` · note_captured: true



---

## Section 82: Requirement: Technology Targeting Risk Assessment (req.mca.technology-targeting-risk-assessment)

# req.mca.technology-targeting-risk-assessment — Technology Targeting Risk Assessment

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | Validation by DIA or DoD Component |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial (initial submission vs. update) across those events.

## Plain language

Technology Targeting Risk Assessment is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `This Table DIA Directive 5000.200 DIA Instruction 5000.002` — This Table DIA Directive 5000.200 DIA Instruction 5000.002 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Prepared by the DoD Component and coordinated with the DoD Component intelligence analytical centers per DoDI O-5240.24. Forms the analytic foundation for counterintelligence assessments in the associated PPP. DIA will validate the report for ACAT ID; the DoD Component will be the validation authority for ACATs IB, IC, and below.

## Excerpt (verbatim)

> Regulatory. Prepared by the DoD Component and coordinated with the DoD Component intelligence analytical centers per DoDI O-5240.24. Forms the analytic foundation for counterintelligence assessments in the associated PPP. DIA will validate the report for ACAT ID; the DoD Component will be the val...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 75 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `e0cf81b955d8933aad890a783cbdc0538cee6df34c105f1154d345a1b3664dc7` · note_captured: true



---

## Section 83: Requirement: TERMINATION LIABILITY ESTIMATE (Part of Acquisition Strategy) (req.mca.termination-liability-estimate-part-of-acquisition-strategy)

# req.mca.termination-liability-estimate-part-of-acquisition-strategy — TERMINATION LIABILITY ESTIMATE (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Applies as ms_a=initial, dev_rfp_rel=initial, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

TERMINATION LIABILITY ESTIMATE (Part of Acquisition Strategy) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `P.L. 112-239 § 811` — Public Law 112-239 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Only for MDAPs. Must be documented in the ACQUISITION STRATEGY for any contract for the development or production of an MDAP for which potential termination liability could reasonably be expected to exceed $100 million. Updates may therefore be required at other than the marked events. The estimate must include how such termination liability is likely to increase or decrease over the period of performance. The PM must consider the estimate before making recommendations on decisions to enter into or terminate such contracts.

## Excerpt (verbatim)

> STATUTORY. Only for MDAPs. Must be documented in the ACQUISITION STRATEGY for any contract for the development or production of an MDAP for which potential termination liability could reasonably be expected to exceed $100 million. Updates may therefore be required at other than the marked events....

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 76 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `4624ab60f0e36d43003f21c89e36b20fa4482984a1428db0dfd061309b96afa7` · note_captured: true



---

## Section 84: Requirement: Test and Evaluation Master Plan (TEMP) (req.mca.test-and-evaluation-master-plan-temp)

# req.mca.test-and-evaluation-master-plan-temp — Test and Evaluation Master Plan (TEMP)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_a, mca.dev_rfp_rel, mca.ms_b, mca.ms_c, mca.frp_dec |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | See Notes. |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_a=initial, dev_rfp_rel=update, ms_b=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

Test and Evaluation Master Plan (TEMP) is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.89` — DoDI 5000.89 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. A draft[^4] update is due for the Development RFP Release Decision Point; approved at Milestone B. DOT&E will co-approve the TEMP for DOT&E Oversight programs (DoDD 5141.02); the DoD Component OT authority will approve the OT portion of the TEMP for all other programs. The approval of the DT&E plan within the TEMP will be consistent with the procedures specified in the Test and Evaluation Instruction. The TEMP outline guidance for OT&E is located at https://osd.deps.mil/org/dote- extranet/SitePages/Home.aspx . The TEMP guidance for DT&E content is included in the Test and Evaluation Enterprise Guidebook .

## Excerpt (verbatim)

> Regulatory. A draft[^4] update is due for the Development RFP Release Decision Point; approved at Milestone B. DOT&E will co-approve the TEMP for DOT&E Oversight programs (DoDD 5141.02); the DoD Component OT authority will approve the OT portion of the TEMP for all other programs. The approval of...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 77 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `c6102a472765fd0ee7d47d659360b6cb6ce9493aebfa90ead6e746ccdd9b0659` · note_captured: true



---

## Section 85: Requirement: Validated On-line Life- cycle Threat (VOLT) Report (req.mca.validated-on-line-life-cycle-threat-volt-report)

# req.mca.validated-on-line-life-cycle-threat-volt-report — Validated On-line Life- cycle Threat (VOLT) Report

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.mdd, mca.ms_a, mca.dev_rfp_rel, mca.ms_c, mca.frp_dec |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DIA or DoD Component |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as mdd=initial, ms_a=update, dev_rfp_rel=update, ms_c=update, frp_dec=update (initial submission vs. update) across those events.

## Plain language

Validated On-line Life- cycle Threat (VOLT) Report is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `This Table DIEM-A Standard 401` — This Table DIEM-A Standard 401 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. MDAPs require a unique system-specific VOLT Report to support capability development and PM assessments of mission needs and capability gaps against likely threat capabilities at IOC. The VOLT Report uses the bi-annual Defense Intelligence Threat Library Threat Modules as its analytic foundation. The threat modules provide the PM projections of technology and adversary capability trends for the next 20 years. VOLT Reports are required for all other programs unless waived by the MDA. In conjunction with the VOLT Report, the requirements sponsor and Component capability developer will collaboratively develop critical intelligence parameters in accordance with the JCIDS. Programs on the DOT&E Oversight List require a unique, system-specific VOLT Report, unless waived by both the MDA and the DOT&E. DoD Components produce a VOLT Report. DIA validates the VOLT Report for ACAT ID programs; the DoD Component validates the VOLT Report for ACAT IB and IC programs and below.

## Excerpt (verbatim)

> Regulatory. MDAPs require a unique system-specific VOLT Report to support capability development and PM assessments of mission needs and capability gaps against likely threat capabilities at IOC. The VOLT Report uses the bi-annual Defense Intelligence Threat Library Threat Modules as its analytic...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 78 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `0282fc6445d65f0a01465443168e6bec3486d63c6ed89c83f70dcdfbe44367d2` · note_captured: true



---

## Section 86: Requirement: Waveform Analysis Application (req.mca.waveform-analysis-application)

# req.mca.waveform-analysis-application — Waveform Analysis Application

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | mca.ms_b, mca.ms_c, mca.frp_dec, mca.other |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DoD CIO |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Applies as ms_b=initial, ms_c=update, frp_dec=update, other=update (initial submission vs. update) across those events.

## Plain language

Waveform Analysis Application is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 4630.09` — DoDI 4630.09 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Application to the DoD CIO for approval of the development or modification of waveforms. Required at Milestone B, C, FRP, and any time post FRP if a waveform is added or modified. Table Notes: ● 1. A dot ( ) in a cell indicates the specific applicability of the requirement to program type and life-cycle event, and represents the initial submission requirement. Moving right across a row, a checkmark ü ( ) indicates the requirement for updated information. 2. All of the "Life-Cycle Events" will not necessarily apply to all "Program Types." 3. Unless otherwise specified, when discussed in DoDI 5000.85, documentation for identified events will be submitted no later than 45 calendar days before the planned review. 4. Requires a PM- and PEO-approved draft. 5. Information requirements that have been finalized and approved by the responsible authority in support of the Development RFP Release Decision Point do not have to be re- submitted prior to Milestone B unless changes have occurred. In that case, updated documents will be provided

## Excerpt (verbatim)

> Regulatory. Application to the DoD CIO for approval of the development or modification of waveforms. Required at Milestone B, C, FRP, and any time post FRP if a waveform is added or modified. Table Notes: ● 1. A dot ( ) in a cell indicates the specific applicability of the requirement to program ...

---

Provenance: [https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements](https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements) · table "Milestone and Phase Information Requirements"
· row 79 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `c36fd613040d36c96cbc1d73a2a80b88f634a77d7653325cb27ff1f9e22b71b4` · note_captured: true



---

## Section 87: Requirement: Defense Acquisition Executive Summary (DAES) (req.mca.defense-acquisition-executive-summary-daes)

# req.mca.defense-acquisition-executive-summary-daes — Defense Acquisition Executive Summary (DAES)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | recurring.mca |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | Program Manager |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Recurring per: For MDAPs, quarterly after initial Modernized Selected Acquisition Report (MSAR) submission. Active programs that are 75 percent or more delivered through the production phase (or 75 percent expended if RDT&E only) will submit only a Unit Cost Reporting DAES pursuant to 10 U.S.C. 4371, 4372, 4373...

## Plain language

Defense Acquisition Executive Summary (DAES) is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway (recurring report).

## Sources

- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Programs are required to begin input of required data into Defense Acquisition Visibility Environment (DAVE) and the Acquisition Information Repository (AIR) upon submission of the Program Objective Memorandum (POM) or Budget Estimate Submission (BES) that first identifies the program. For MDAPs, quarterly after initial Modernized Selected Acquisition Report (MSAR) submission. Active programs that are 75 percent or more delivered through the production phase (or 75 percent expended if RDT&E only) will submit only a Unit Cost Reporting DAES pursuant to 10 U.S.C. 4371, 4372, 4373, 4374, and 4375. For MDAPs, the DAES reporting requirement ceases after a termination MSAR is submitted (90 percent of items delivered or 90 percent of funds are expended).

## Excerpt (verbatim)

> Regulatory. Programs are required to begin input of required data into Defense Acquisition Visibility Environment (DAVE) and the Acquisition Information Repository (AIR) upon submission of the Program Objective Memorandum (POM) or Budget Estimate Submission (BES) that first identifies the program.

---

Provenance: [https://www.waru.edu/aafdid/Recurring-Reporting-Requirements](https://www.waru.edu/aafdid/Recurring-Reporting-Requirements) · table "Recurring Program Reports"
· row 0 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `b21eae1f54c8fc461354c82cf2d93707a7da731907f274bfd5a1ba3d29f02547` · note_captured: true



---

## Section 88: Requirement: MODERNIZED SELECTED ACQUISITION REPORT (MSAR) (req.mca.modernized-selected-acquisition-report-msar)

# req.mca.modernized-selected-acquisition-report-msar — MODERNIZED SELECTED ACQUISITION REPORT (MSAR)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | recurring.mca |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | Submitted by PM |
| Recipients | CAE, USD(A&S) Submitted by USD(A&S), Congress |

**Applicability (prose):** Applies to: MDAPs. Recurring per: Program initiation (normally Milestone B except for some ship programs) or MDAP designation. Annually (as of December) for all programs and quarterly (as of March, June, and September) on an exception basis when there is: 1. A 6-month or more schedule slip in the current estimate since the prior ...

## Plain language

MODERNIZED SELECTED ACQUISITION REPORT (MSAR) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (recurring report).

## Sources

- Current: `10 U.S.C. § 4351-4355` — Title 10 U.S.C. § 4351 <https://www.waru.edu/aafdid/Recurring-Reporting-Requirements>
- Current: `10 U.S.C. § 4371-4375` — Title 10 U.S.C. § 4371 <https://www.waru.edu/aafdid/Recurring-Reporting-Requirements>
- Current: `10 U.S.C. § 4201` — Title 10 U.S.C. § 4201 <https://www.waru.edu/aafdid/Recurring-Reporting-Requirements>
- Current: `10 U.S.C. § 4202` — Title 10 U.S.C. § 4202 <https://www.waru.edu/aafdid/Recurring-Reporting-Requirements>
- Current: `10 U.S.C. § 4204` — Title 10 U.S.C. § 4204 <https://www.waru.edu/aafdid/Recurring-Reporting-Requirements>

## Verbatim note from AAFDID table row

> ACAT REQUIREMENT DUE SOURCE TYPE REQUIREMENT PROCEDURE MDAP II ≤III STATUTORY. Provides the status of total program cost, schedule, and performance to Congress; provides program unit cost and unit cost breach information for a specific program. The first MSAR after the MDA's 10 U.S.C. 4252 CERTIFICATION AND DETERMINATION (a row in the Milestone and Phase Information Requirements Table) will include the certification and determination. For each MDAP that receives Milestone B approval after January 1, 2019, include a brief summary description of the key elements of the modular open systems approach or, if a modular open systems approach was not used, the rationale for not using such an approach. Every MSAR must include certification by the Secretary of the Military Department and the Chief of the armed force that program requirements are stable and funding is adequate to meet program cost, schedule, and performance objectives, and the Secretary and Chief must identify and report in the MSAR any increased program risk since the last report. Program initiation (normally Milestone B except for some ship programs) or MDAP designation. Annually (as of December) for all programs and quarterly (as of March, June, and September) on an exception basis when there is: 1. A 6-month or more schedule slip in the current estimate since the prior MSAR; or 2. A unit cost increase of 15 percent or more to the current APB objective or 30 percent or more to the original APB objective. MSAR reporting requirement ceases after 90 percent of items are delivered or 90 percent of planned expenditures under the program or subprogram have been made.

## Excerpt (verbatim)

> ACAT REQUIREMENT DUE SOURCE TYPE REQUIREMENT PROCEDURE MDAP II ≤III STATUTORY. Provides the status of total program cost, schedule, and performance to Congress; provides program unit cost and unit cost breach information for a specific program. The first MSAR after the MDA's 10 U.S.C. 4252 CERTIF...

---

Provenance: [https://www.waru.edu/aafdid/Recurring-Reporting-Requirements](https://www.waru.edu/aafdid/Recurring-Reporting-Requirements) · table "Recurring Program Reports"
· row 1 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `314077dc731619d7413ce7ce23d0ee341745a4479b0fc834ad4d71d3a14ed03e` · note_captured: true



---

## Section 89: Requirement: UNIT COST REPORT (UCR) (req.mca.unit-cost-report-ucr)

# req.mca.unit-cost-report-ucr — UNIT COST REPORT (UCR)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | recurring.mca |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | PM; CAE, USD(A&S) (see Note, this row) |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Recurring per: Quarterly after initial MSAR submission. Unit Cost Reporting ceases after a termination MSAR is submitted (90 percent of items delivered or 90 percent of funds are expended).

## Plain language

UNIT COST REPORT (UCR) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (recurring report).

## Sources

- Current: `10 U.S.C. § 4371-4375` — Title 10 U.S.C. § 4371 <https://www.waru.edu/aafdid/Recurring-Reporting-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Reported via the DAES submission process. The PM provides the report quarterly to USD(A&S) for the 3 quarters excluding the quarter with the annual MSAR submission. The USD(A&S) provides the report to Congress annually (included in MSAR submission). Quarterly after initial MSAR submission. Unit Cost Reporting ceases after a termination MSAR is submitted (90 percent of items delivered or 90 percent of funds are expended).

## Excerpt (verbatim)

> STATUTORY. Reported via the DAES submission process. The PM provides the report quarterly to USD(A&S) for the 3 quarters excluding the quarter with the annual MSAR submission. The USD(A&S) provides the report to Congress annually (included in MSAR submission).

---

Provenance: [https://www.waru.edu/aafdid/Recurring-Reporting-Requirements](https://www.waru.edu/aafdid/Recurring-Reporting-Requirements) · table "Recurring Program Reports"
· row 2 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `2c407edbac88d64e54ebb745b68eaea0dde25fe26dec0a6011dd576a39cd6a2b` · note_captured: true



---

## Section 90: Requirement: ALTERNATE LFT&E PLAN (req.mca.alternate-lft-e-plan)

# req.mca.alternate-lft-e-plan — ALTERNATE LFT&E PLAN

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | PM |
| Recipients | DOT&E |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Due: A DoD Component- approved final draft plan is due 45 calendar days prior to the Development RFP Release decision. The final plan is required at Milestone B or as soon as practicable after program initiation..

## Plain language

ALTERNATE LFT&E PLAN is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `10 U.S.C. § 4172` — Title 10 U.S.C. § 4172 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2366`

## Verbatim note from AAFDID table row

> STATUTORY. Only required for programs on the DOT&E oversight list for LFT&E with or requesting a waiver from full-up, system-level testing.

## Excerpt (verbatim)

> STATUTORY. Only required for programs on the DOT&E oversight list for LFT&E with or requesting a waiver from full-up, system-level testing.

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 0 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `d7a66ab0c9ffbf8f563d7d65f2423ed16f84d2f0e78e11ed6a27dd31b7b745fc` · note_captured: true



---

## Section 91: Requirement: CONGRESSIONAL NOTIFICATION OF CONDUCTING DT&E WITHOUT AN APPROVED TEMP (req.mca.congressional-notification-of-conducting-dt-e-without-an-app)

# req.mca.congressional-notification-of-conducting-dt-e-without-an-app — CONGRESSIONAL NOTIFICATION OF CONDUCTING DT&E WITHOUT AN APPROVED TEMP

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | PM |
| Recipients | USD(A&S), Congress |

**Applicability (prose):** Applies to: MDAPs. Due: Notification is required not later than 30 days after any decision is made for a lead DT&E Organization to conduct any developmental.

## Plain language

CONGRESSIONAL NOTIFICATION OF CONDUCTING DT&E WITHOUT AN APPROVED TEMP is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `P.L. 112-239 § 811` — Public Law 112-239 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III

## Excerpt (verbatim)

> ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 1 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `eeffcb66a1842132588a2f4eafb17c744bf24d24bafce32e3ad35e79b3488c35` · note_captured: true



---

## Section 92: Requirement: CONGRESSIONAL NOTIFICATION OF CORE LOGISTICS COMMERCIAL ITEM EXCEPTION (req.mca.congressional-notification-of-core-logistics-commercial-item)

# req.mca.congressional-notification-of-core-logistics-commercial-item — CONGRESSIONAL NOTIFICATION OF CORE LOGISTICS COMMERCIAL ITEM EXCEPTION

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DAE |
| Recipients | Congress |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Due: Due upon determination that the system or equipment is a commercial item..

## Plain language

CONGRESSIONAL NOTIFICATION OF CORE LOGISTICS COMMERCIAL ITEM EXCEPTION is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `10 U.S.C. § 2464` — Title 10 U.S.C. § 2464 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. The commercial item exception notice must include the justification for the determination.

## Excerpt (verbatim)

> STATUTORY. The commercial item exception notice must include the justification for the determination.

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 2 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `a5aaf62556119f9b01228134636b986025e008e23471b6449410ac3975024c3f` · note_captured: true



---

## Section 93: Requirement: CONGRESSIONAL NOTIFICATION OF CRITICAL COST BREACH (req.mca.congressional-notification-of-critical-cost-breach)

# req.mca.congressional-notification-of-critical-cost-breach — CONGRESSIONAL NOTIFICATION OF CRITICAL COST BREACH

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | Service Secretary |
| Recipients | Congress |

**Applicability (prose):** Applies to: MDAPs. Due: Due within 45 calendar days of a Program Deviation Report.

## Plain language

CONGRESSIONAL NOTIFICATION OF CRITICAL COST BREACH is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `10 U.S.C. § 4371-4377` — Title 10 U.S.C. § 4371 <https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY.

## Excerpt (verbatim)

> STATUTORY.

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 3 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `b853931d7325fb4b2e978894618f18516ec0b0efec3c0af103acefcec7acedf2` · note_captured: true



---

## Section 94: Requirement: CONGRESSIONAL NOTIFICATION OF INCLUDING INCENTIVE FEES OR PENALTIES IN CONTRACTS (req.mca.congressional-notification-of-including-incentive-fees-or-pe)

# req.mca.congressional-notification-of-including-incentive-fees-or-pe — CONGRESSIONAL NOTIFICATION OF INCLUDING INCENTIVE FEES OR PENALTIES IN CONTRACTS

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | Congress; Copy USD(A&S), USD(R&E) |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs. Due: Notification required upon entering into an EMD or Production contract that includes incentive fees or penalties, based on the achievement of reliability and.

## Plain language

CONGRESSIONAL NOTIFICATION OF INCLUDING INCENTIVE FEES OR PENALTIES IN CONTRACTS is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `10 U.S.C. § 4328` — Title 10 U.S.C. § 4328 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2443`

## Verbatim note from AAFDID table row

> ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III

## Excerpt (verbatim)

> ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 4 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `80d0fee41bd882e31fd040a0169af79c854341d63ea87fcb9977b7129374b480` · note_captured: true



---

## Section 95: Requirement: CONGRESSIONAL NOTIFICATION OF MDA REVISION OF THE ACQUISITION STRATEGY (req.mca.congressional-notification-of-mda-revision-of-the-acquisitio)

# req.mca.congressional-notification-of-mda-revision-of-the-acquisitio — CONGRESSIONAL NOTIFICATION OF MDA REVISION OF THE ACQUISITION STRATEGY

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | Congress (copy DAE) |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs. Due: Notification reports an MDA revision to the acquisition strategy to the congressional defense committees when the program has experienced: (1) a significant change to the cost of the program or system; (2) a critical change to the cost of the program or system; (3) a significant change to the sch....

## Plain language

CONGRESSIONAL NOTIFICATION OF MDA REVISION OF THE ACQUISITION STRATEGY is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`

## Verbatim note from AAFDID table row

> STATUTORY. Each level of change for dollars is defined in section 4211 with a cross reference to section 4371. A significant change in schedule is defined as a delay greater than six months. A significant change in performance is not defined in statute. ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III

## Excerpt (verbatim)

> STATUTORY. Each level of change for dollars is defined in section 4211 with a cross reference to section 4371. A significant change in schedule is defined as a delay greater than six months. A significant change in performance is not defined in statute. ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE ...

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 5 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `c130af0169c0342573898f8d68bedde1438b075ed12610315be47e82d5fa620e` · note_captured: true



---

## Section 96: Requirement: CONGRESSIONAL NOTIFICATION OF MDAP SUBPROGRAM DESIGNATION(S) (req.mca.congressional-notification-of-mdap-subprogram-designation-s)

# req.mca.congressional-notification-of-mdap-subprogram-designation-s — CONGRESSIONAL NOTIFICATION OF MDAP SUBPROGRAM DESIGNATION(S)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | Congress (copy DAE) |

**Applicability (prose):** Applies to: MDAPs. Due: Due not less than 30 calendar days before approval of a subprogram APB..

## Plain language

CONGRESSIONAL NOTIFICATION OF MDAP SUBPROGRAM DESIGNATION(S) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `10 U.S.C. § 4203` — Title 10 U.S.C. § 4203 <https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Reports the DAE's determination that (1) different categories of end items in an MDAP, or (2) delivery increments or blocks of an MDAP warrant separate acquisition reporting and will be designated Major Subprograms. The APB Table provides additional policy regarding subprograms.

## Excerpt (verbatim)

> STATUTORY. Reports the DAE's determination that (1) different categories of end items in an MDAP, or (2) delivery increments or blocks of an MDAP warrant separate acquisition reporting and will be designated Major Subprograms. The APB Table provides additional policy regarding subprograms.

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 6 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `d0e650250b35cb04ee554249f7fb6e82171db31cc2b7d0e5b902704086d28b2b` · note_captured: true



---

## Section 97: Requirement: CONGRESSIONAL NOTIFICATION OF PRESERVATION AND STORAGE OF UNIQUE PRODUCTION TOOLING WAIVER (req.mca.congressional-notification-of-preservation-and-storage-of-un)

# req.mca.congressional-notification-of-preservation-and-storage-of-un — CONGRESSIONAL NOTIFICATION OF PRESERVATION AND STORAGE OF UNIQUE PRODUCTION TOOLING WAIVER

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DAE |
| Recipients | Congress |

**Applicability (prose):** Applies to: MDAPs. Due: Due before Milestone C or at any time before the end of the item's service life if the Secretary determines the waiver is in the best interest of the DoD..

## Plain language

CONGRESSIONAL NOTIFICATION OF PRESERVATION AND STORAGE OF UNIQUE PRODUCTION TOOLING WAIVER is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `P.L. 110-417 § 1047` — Public Law 110-417 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Based on the Secretary's written determination that such a waiver is in the best interest of the DoD.

## Excerpt (verbatim)

> STATUTORY. Based on the Secretary's written determination that such a waiver is in the best interest of the DoD.

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 7 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `b4b81566409dd46070168b702924b3268e34e856c74eee1d758ce1360298a289` · note_captured: true



---

## Section 98: Requirement: CONGRESSIONAL NOTIFICATION OF SIGNIFICANT COST BREACH (req.mca.congressional-notification-of-significant-cost-breach)

# req.mca.congressional-notification-of-significant-cost-breach — CONGRESSIONAL NOTIFICATION OF SIGNIFICANT COST BREACH

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | Service Secretary |
| Recipients | Congress |

**Applicability (prose):** Applies to: MDAPs. Due: Due within 45 calendar days of a Program Deviation Report.

## Plain language

CONGRESSIONAL NOTIFICATION OF SIGNIFICANT COST BREACH is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `10 U.S.C. § 4371-4375` — Title 10 U.S.C. § 4371 <https://www.waru.edu/aafdid/Recurring-Reporting-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Due within 45 calendar days of a Program Deviation Report. Reporting under Chapter 325-Cost Growth-Unit Cost Reports (Nunn-McCurdy) does not apply if a program has received a limited reporting waiver under 10 U.S.C. 4351, subsection (h). ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III

## Excerpt (verbatim)

> STATUTORY. Due within 45 calendar days of a Program Deviation Report. Reporting under Chapter 325-Cost Growth-Unit Cost Reports (Nunn-McCurdy) does not apply if a program has received a limited reporting waiver under 10 U.S.C. 4351, subsection (h). ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP ...

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 8 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `3489f607ca4496b81cb7d4cdaca52463dccdfa9ccb7bc2740006b01d92d3a719` · note_captured: true



---

## Section 99: Requirement: CONGRESSIONAL NOTIFICATION OF WAIVER OF PROHIBITION ON USING COVERED TELECOMMUNICATIONS EQUIPMENT OR SERVICES FOR NUCLEAR COMMAND, CONTROL, AND COMMUNICATIONS SYSTEMS (req.mca.congressional-notification-of-waiver-of-prohibition-on-using)

# req.mca.congressional-notification-of-waiver-of-prohibition-on-using — CONGRESSIONAL NOTIFICATION OF WAIVER OF PROHIBITION ON USING COVERED TELECOMMUNICATIONS EQUIPMENT OR SERVICES FOR NUCLEAR COMMAND, CONTROL, AND COMMUNICATIONS SYSTEMS

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | Agency head |
| Recipients | Congress; Copy, USD(A&S), USD(R&E), DoD CIO |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Due: Required when the Secretary of Defense waives the prohibitions described in and pursuant to §1656 of P.L. 115- 912. This waiver authority is only delegable to the Deputy Secretary of Defense or the co-chairs of the Council on Oversight of the National Leadership Command, Control, and Communicatio....

## Plain language

CONGRESSIONAL NOTIFICATION OF WAIVER OF PROHIBITION ON USING COVERED TELECOMMUNICATIONS EQUIPMENT OR SERVICES FOR NUCLEAR COMMAND, CONTROL, AND COMMUNICATIONS SYSTEMS is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `P.L. 115-91 § 838` — Public Law 115-91 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `FAR 4.2102` — Federal Acquisition Regulation 4.2102 <https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements>
- Current: `FAR 4.2104` — Federal Acquisition Regulation 4.2104 <https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements>

## Verbatim note from AAFDID table row

> The cited section of the law fully details the prohibition and the limited waiver authority of the Secretary.

## Excerpt (verbatim)

> The cited section of the law fully details the prohibition and the limited waiver authority of the Secretary.

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 9 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `aa64952d5fe08d17a209bd33e2ce21492035e41d7d848c4eb22ecfcb2162a134` · note_captured: true



---

## Section 100: Requirement: CONGRESSIONAL NOTIFICATION OF WAIVER OF PROHIBITIONS ON CERTAIN TELECOMMUNICATIONS AND VIDEO SURVEILLANCE SERVICES OR EQUIPMENT (req.mca.congressional-notification-of-waiver-of-prohibitions-on-cert)

# req.mca.congressional-notification-of-waiver-of-prohibitions-on-cert — CONGRESSIONAL NOTIFICATION OF WAIVER OF PROHIBITIONS ON CERTAIN TELECOMMUNICATIONS AND VIDEO SURVEILLANCE SERVICES OR EQUIPMENT

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | Agency head |
| Recipients | Congress; Copy, USD(A&S), USD(R&E), DoD CIO |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Due: Required when the head of executive agency waives the prohibitions described in and pursuant to §889 of P.L. 115-232..

## Plain language

CONGRESSIONAL NOTIFICATION OF WAIVER OF PROHIBITIONS ON CERTAIN TELECOMMUNICATIONS AND VIDEO SURVEILLANCE SERVICES OR EQUIPMENT is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `P.L. 115-232 § 889` — Public Law 115-232 <https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements>

## Verbatim note from AAFDID table row

> The cited section of the law fully details the prohibition as well as the condition for the waivers. ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III

## Excerpt (verbatim)

> The cited section of the law fully details the prohibition as well as the condition for the waivers. ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 10 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `d8a8740fdb0ea6437e11f435e20dde336673a8a7f678cdadeb8e78a162643079` · note_captured: true



---

## Section 101: Requirement: COST-TYPE DEVELOPMENT CONTRACT DETERMINATION (req.mca.cost-type-development-contract-determination)

# req.mca.cost-type-development-contract-determination — COST-TYPE DEVELOPMENT CONTRACT DETERMINATION

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA Written Determination |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Due: Due at the Development RFP Release Decision Point upon MDA conditional approval of a cost type contract selected for a development program; due at Milestone B if the contract type changes from fixed price to a cost type contract..

## Plain language

COST-TYPE DEVELOPMENT CONTRACT DETERMINATION is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `P.L. 109-364 § 818` — Public Law 109-364 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. The MDA may authorize the use of a cost-type contract for a development program only upon a written determination that: (1) the program is so complex and technically challenging that it would not be practicable to reduce program risk to a level that would permit the use of a fixed-price contract; and (2) the complexity and technical challenge of the program are not the result of a failure to meet the requirements of 10 U.S.C. 4252. The MDA's written determination will include an explanation of the level of program risk, and, if the MDA determines that the program risk is high, the steps that have been taken to reduce program risk and the reasons for proceeding with Milestone B approval despite the high level of program risk. In considering program risk to determine whether a cost or fixed price engineering and manufacturing development contract meets the statutory requirement, the MDA will consider the following: the firmness of the capability requirements and maturity of the technology required; the experience level of potential offerors; and the capacity of industry to absorb potential overruns and the business case for industry to do so.

## Excerpt (verbatim)

> STATUTORY. The MDA may authorize the use of a cost-type contract for a development program only upon a written determination that: (1) the program is so complex and technically challenging that it would not be practicable to reduce program risk to a level that would permit the use of a fixed-pric...

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 11 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `630d82715552e746af101b9c169836cde8c78bae998c8014cb4910c46eaf776d` · note_captured: true



---

## Section 102: Requirement: COST-TYPE PRODUCTION CONTRACT EXCEPTION CERTIFICATION (req.mca.cost-type-production-contract-exception-certification)

# req.mca.cost-type-production-contract-exception-certification — COST-TYPE PRODUCTION CONTRACT EXCEPTION CERTIFICATION

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | USD(A&S) |
| Recipients | Congress |

**Applicability (prose):** Applies to: MDAPs. Due: Applicable to contracts for the production of MDAPs: Entered October which The granted the using contract production. prohibition USD(A&S) a cost-type into, 1, an for 2014, exception MDAP on, has against and or after for to.

## Plain language

COST-TYPE PRODUCTION CONTRACT EXCEPTION CERTIFICATION is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `P.L. 112-239 § 811` — Public Law 112-239 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. The USD(A&S) may only grant the exception: (1) in the case of a particular cost-type contract if the USD(A&S) provides written certification to the congressional defense committees that a cost-type contract is ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III needed to provide a required capability in a timely and cost-effective manner; (2) the USD(A&S) takes affirmative steps to make sure that the use of cost-type pricing is limited to only those line items or portions of the contract where such pricing is needed to achieve the purposes of the exception; and, (3) an explanation of the steps identified under clause (2), accompanies the written certification under clause (1).

## Excerpt (verbatim)

> STATUTORY. The USD(A&S) may only grant the exception: (1) in the case of a particular cost-type contract if the USD(A&S) provides written certification to the congressional defense committees that a cost-type contract is ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III needed to provide a ...

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 12 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `ce4d8fb8b5ee477fe3141cfb80e48566341a4f62c9bbfb8d40354f5cffba4eea` · note_captured: true



---

## Section 103: Requirement: DT&E EXCEPTION REPORTING (req.mca.dt-e-exception-reporting)

# req.mca.dt-e-exception-reporting — DT&E EXCEPTION REPORTING

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | PM |
| Recipients | USD(R&E), Congress |

**Applicability (prose):** Applies to: MDAPs. Due: Case 1: When an MDAP proceeds with implementing a TEMP that includes a developmental test plan disapproved by the Director, DT&E (D(DT&E)). Case 2: When an MDAP proceeds to IOT&E following an assessment by the D(DT&E) that the program is not ready for operational testing..

## Plain language

DT&E EXCEPTION REPORTING is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `P.L. 112-239 § 811` — Public Law 112-239 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY The report due for Case 1 must include a description of the specific aspects of the DT&E plan determined to be inadequate; an explanation of why the program disregarded the DASD(DT&E)'s recommendations; and identification of the steps taken to address the concerns of the DASD(DT&E). The report due for Case 2 must include an explanation of why the program proceeded to IOT&E despite the DASD(DT&E) findings; a description of the aspects of the TEMP that had to be set aside to enable the program to proceed to IOT&E; a description of how the program addressed the specific areas of concern raised in the assessment of operational test readiness; and a ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III statement of whether IOT&E identified any significant shortcomings in the program. The USD(R&E) will compile all such exception reports and annually, not later than 60 days after the end of each fiscal year through 2018, submit a report on each case to the congressional defense committees. The D(DT&E) replaced the DASD(DT&E) during the OSD re-organization pursuant to Section 901 of P.L. 114-328.

## Excerpt (verbatim)

> STATUTORY The report due for Case 1 must include a description of the specific aspects of the DT&E plan determined to be inadequate; an explanation of why the program disregarded the DASD(DT&E)'s recommendations; and identification of the steps taken to address the concerns of the DASD(DT&E). The...

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 13 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `5363e96a20cfe52047ff2d61419e669e2297625c9a2f5102dbb52be74ebb78b9` · note_captured: true



---

## Section 104: Requirement: LEAD SYSTEM INTEGRATOR EXCEPTION CERTIFICATION (req.mca.lead-system-integrator-exception-certification)

# req.mca.lead-system-integrator-exception-certification — LEAD SYSTEM INTEGRATOR EXCEPTION CERTIFICATION

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DAE |
| Recipients | Congress |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs. Due: Due if the MDA grants an exception..

## Plain language

LEAD SYSTEM INTEGRATOR EXCEPTION CERTIFICATION is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `10 U.S.C. § 4292` — Title 10 U.S.C. § 4292 <https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs, ACAT II programs, and any AIS program that exceeds the dollar values for a major system as identified in Table 1 in DoDI 5000.85, Appendix 3A. Satisfies the statutory restrictions applicable to exceptional use of a lead systems integrator.

## Excerpt (verbatim)

> STATUTORY for MDAPs, ACAT II programs, and any AIS program that exceeds the dollar values for a major system as identified in Table 1 in DoDI 5000.85, Appendix 3A. Satisfies the statutory restrictions applicable to exceptional use of a lead systems integrator.

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 14 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `05a6647a4f5c18d7c6126cae319eff485c18747cba2eff1b27eb70a20733db1f` · note_captured: true



---

## Section 105: Requirement: LFT&E WAIVER FROM FULL-UP, SYSTEM-LEVEL TESTING (req.mca.lft-e-waiver-from-full-up-system-level-testing)

# req.mca.lft-e-waiver-from-full-up-system-level-testing — LFT&E WAIVER FROM FULL-UP, SYSTEM-LEVEL TESTING

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DAE |
| Recipients | Congress |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Due: Due at Milestone B or as soon as practicable after program initiation..

## Plain language

LFT&E WAIVER FROM FULL-UP, SYSTEM-LEVEL TESTING is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `10 U.S.C. § 4172` — Title 10 U.S.C. § 4172 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2366`

## Verbatim note from AAFDID table row

> STATUTORY. Only required for programs on the DOT&E Oversight List for LFT&E that are requesting a waiver from full-up, system-level testing.

## Excerpt (verbatim)

> STATUTORY. Only required for programs on the DOT&E Oversight List for LFT&E that are requesting a waiver from full-up, system-level testing.

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 15 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `9340ed233fd683c02076ddb3dc720f801142e8c4884a188a44873f0cddde09c2` · note_captured: true



---

## Section 106: Requirement: Management of Joint DoD and Director of National Intelligence (DNI) Programs (req.mca.management-of-joint-dod-and-director-of-national-intelligenc)

# req.mca.management-of-joint-dod-and-director-of-national-intelligenc — Management of Joint DoD and Director of National Intelligence (DNI) Programs

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | None |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Due: When the DoD participates in a National Intelligence Program acquisition that is wholly or in the majority funded by the DNI..

## Plain language

Management of Joint DoD and Director of National Intelligence (DNI) Programs is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `MoA.` — MoA. <https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements>

## Verbatim note from AAFDID table row

> ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III Joint DoD and DNI oversight of wholly and majority National Intelligence Program-funded acquisition programs will be conducted in accordance with Intelligence Community Policy Guidance 801.1 and the Memorandum of Agreement (MoA) between the DNI and the Secretary of Defense.

## Excerpt (verbatim)

> ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III Joint DoD and DNI oversight of wholly and majority National Intelligence Program-funded acquisition programs will be conducted in accordance with Intelligence Community Policy Guidance 801.1 and the Memorandum of Agreement (MoA) between the ...

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 16 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `c36748b9330ccb8e8b9be2efe41a7805d0f5a623da5f6092c327b0d418ace6a2` · note_captured: true



---

## Section 107: Requirement: MDA RESPONSE TO A CONGRESSIONAL MILESTONE APPROVAL INQUIRY (req.mca.mda-response-to-a-congressional-milestone-approval-inquiry)

# req.mca.mda-response-to-a-congressional-milestone-approval-inquiry — MDA RESPONSE TO A CONGRESSIONAL MILESTONE APPROVAL INQUIRY

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | Congress (copy DAE) |

**Applicability (prose):** Applies to: MDAPs. Due: Due upon congressional inquiry..

## Plain language

MDA RESPONSE TO A CONGRESSIONAL MILESTONE APPROVAL INQUIRY is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `10 U.S.C. sections 4251, 4252, and 4153` — 10 U.S.C. sections 4251, 4252, and 4153 <https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for MDAPs after Milestone A, B, or C approval, or for major subprograms of MDAPs after Milestone A approval. A response to an inquiry must include the independent cost and schedule estimates and the independent technical risk assessment. A response must also include the following milestone-specific information: After Milestone A, an explanation of the basis for the "4251 WRITTEN DETERMINATION" and a copy of the determination, further information, or underlying documentation for the information in the "MILESTONE SUMMARY REPORT." After Milestone B, an explanation of the basis for the "4252 CERTIFICATION AND DETERMINATION" or further information or underlying documentation for the information in the "MILESTONE SUMMARY REPORT." DoD will submit the additional information in unclassified form, but may include a classified annex. After Milestone C, further information or underlying documentation for the information in the "MILESTONE SUMMARY REPORT."

## Excerpt (verbatim)

> STATUTORY for MDAPs after Milestone A, B, or C approval, or for major subprograms of MDAPs after Milestone A approval. A response to an inquiry must include the independent cost and schedule estimates and the independent technical risk assessment. A response must also include the following milest...

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 17 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `475d5e9bbc7b30184a1d926d3a20934bbe6afc0486b3456db6a4ec68499bceca` · note_captured: true



---

## Section 108: Requirement: NUNN-MCCURDY ASSESSMENT AND CERTIFICATION (req.mca.nunn-mccurdy-assessment-and-certification)

# req.mca.nunn-mccurdy-assessment-and-certification — NUNN-MCCURDY ASSESSMENT AND CERTIFICATION

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | USD(A&S) |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Due: When a Service Secretary has reported an increase in cost that equals or exceeds the critical cost growth threshold..

## Plain language

NUNN-MCCURDY ASSESSMENT AND CERTIFICATION is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `10 U.S.C. § 4376-4377` — Title 10 U.S.C. § 4376 <https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements>

## Verbatim note from AAFDID table row

> ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III STATUTORY. The remedial actions required when a program or subprogram experiences critical cost growth. 10 U.S.C. 4376 identifies the required elements of the certification. 10 U.S.C. 4377 identifies required actions if the deficient program is not terminated.

## Excerpt (verbatim)

> ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III STATUTORY. The remedial actions required when a program or subprogram experiences critical cost growth. 10 U.S.C. 4376 identifies the required elements of the certification. 10 U.S.C. 4377 identifies required actions if the deficient program...

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 18 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `602102df9b3923a543668e56d2102baf6af9b9b741644c14eb8bac664357ad17` · note_captured: true



---

## Section 109: Requirement: Program Deviation Report (req.mca.program-deviation-report)

# req.mca.program-deviation-report — Program Deviation Report

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | PM |
| Recipients | MDA |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Due: Due within 30 business days of occurrence of the deviation. Initial MDA notification is due immediately upon becoming aware of an impending deviation..

## Plain language

Program Deviation Report is a mixed statutory/regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `Introductory text to the Acquisition Program Baselines Table, and the Statutory Program Breach Definitions Table` — Introductory text to the Acquisition Program Baselines Table, and the Statutory Program Breach Definitions Table <https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Management details are provided in the MCA AAFDID tables identified as the source of the requirement.

## Excerpt (verbatim)

> Regulatory. Management details are provided in the MCA AAFDID tables identified as the source of the requirement.

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 19 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `31c55d3b71d7b39f317de083346fb31aceb8eab3205bfcad2e990818d20e4c96` · note_captured: true



---

## Section 110: Requirement: ROOT CAUSE ANALYSIS (req.mca.root-cause-analysis)

# req.mca.root-cause-analysis — ROOT CAUSE ANALYSIS

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | SecDef, D, CAPE, in Consultation with the JROC |
| Recipients | unstated |

**Applicability (prose):** Applies to: MDAPs. Due: A root cause analysis is an essential element in the procedures to avoid the statutorily presumed termination of an MDAP (or designated subprogram) that experiences a program acquisition unity cost or procurement until cost increase equal to or greater than the critical cost.

## Plain language

ROOT CAUSE ANALYSIS is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `10 U.S.C. § 4273` — Title 10 U.S.C. § 4273 <https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements>
- Current: `10 U.S.C. § 4371-4377` — Title 10 U.S.C. § 4371 <https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements>

## Verbatim note from AAFDID table row

> ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III

## Excerpt (verbatim)

> ACAT SOURCE TYPE REQUIREMENT DUE PROCEDURE MDAP II ≤III

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 20 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `5278de7e16241c556a5b97af40f016aed6eddd2863783d386689ca2c36c7b8f1` · note_captured: true



---

## Section 111: Requirement: SURVIVABILITY AND LIVE FIRE TESTING STATUS REPORT (req.mca.survivability-and-live-fire-testing-status-report)

# req.mca.survivability-and-live-fire-testing-status-report — SURVIVABILITY AND LIVE FIRE TESTING STATUS REPORT

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DOT&E |
| Recipients | Congress |

**Applicability (prose):** Applies to: MDAPs, ACAT II programs, ACAT III or below programs. Due: Due as soon as practicable after a decision to proceed to operational use or to make procurement funds available for a covered system is made prior to Milestone C approval..

## Plain language

SURVIVABILITY AND LIVE FIRE TESTING STATUS REPORT is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (exception, waiver, or alternative requirement).

## Sources

- Current: `10 U.S.C. § 4172` — Title 10 U.S.C. § 4172 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2366`

## Verbatim note from AAFDID table row

> STATUTORY. DOT&E LFT&E Oversight programs only, including those that respond to urgent needs. Program also requires the LFT&E Report (see LFT&E Report row in the Milestone and Phase Information Requirements Table).

## Excerpt (verbatim)

> STATUTORY. DOT&E LFT&E Oversight programs only, including those that respond to urgent needs. Program also requires the LFT&E Report (see LFT&E Report row in the Milestone and Phase Information Requirements Table).

---

Provenance: [https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements](https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements) · table "Exceptions, Waivers, and Alternative Management/Reporting"
· row 21 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `9ee6706f4c5eae41de1fe96bd63dc14067c09a35aa7e6af36da0e2688be85cd2` · note_captured: true



---

## Section 112: Requirement: Original Baseline Description or Original APB (req.mca.apb.original-baseline)

# req.mca.apb.original-baseline — Original Baseline Description or Original APB

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to all MCA programs maintaining an Acquisition Program Baseline; see Acquisition Program Baselines.

## Plain language

Original Baseline Description or Original APB is an information/document requirement under the Major Capability Acquisition (MCA) pathway (Acquisition Program Baselines).

## Sources

- Current: `10 U.S.C. § 4214` — Title 10 U.S.C. § 4214 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 4371` — Title 10 U.S.C. § 4371 <https://www.waru.edu/aafdid/Acquisition-Program-Baselines>

## Verbatim note from AAFDID table row

> For all programs: The first APB is approved by the MDA prior to a program entering Engineering and Manufacturing Development, or at program initiation, whichever occurs later. Serves as the current baseline description until a revised APB is approved. Incorporates the KPPs from the CDD. For MDAPs: The cost/unit cost estimate parameters may be revised under 10 U.S.C. 4214 only if a breach occurs that exceeds the critical cost growth threshold for the program under 10 U.S.C. 4371.

## Excerpt (verbatim)

> For all programs: The first APB is approved by the MDA prior to a program entering Engineering and Manufacturing Development, or at program initiation, whichever occurs later. Serves as the current baseline description until a revised APB is approved. Incorporates the KPPs from the CDD. For MDAPs...

---

Provenance: [https://www.waru.edu/aafdid/Acquisition-Program-Baselines](https://www.waru.edu/aafdid/Acquisition-Program-Baselines) · table "Acquisition Program Baselines"
· row 0 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `620d7c358c163a17ae120d1cedfb4f8034732d6d237264700723e23192a46a98` · note_captured: true



---

## Section 113: Requirement: Current Baseline Description or Current APB (req.mca.apb.current-baseline)

# req.mca.apb.current-baseline — Current Baseline Description or Current APB

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to all MCA programs maintaining an Acquisition Program Baseline; see Acquisition Program Baselines.

## Plain language

Current Baseline Description or Current APB is an information/document requirement under the Major Capability Acquisition (MCA) pathway (Acquisition Program Baselines).

## Sources

- Current: `Acquisition Program Baselines` — Acquisition Program Baselines (no dedicated per-row citation captured; policy table under DoDI 5000.85 baseline/breach policy) <https://www.waru.edu/aafdid/Acquisition-Program-Baselines>

## Verbatim note from AAFDID table row

> May be revised only: At milestone and FRP decisions; As a result of a major program restructure that is fully funded and approved by the MDA; As a result of a program deviation (breach); or At the MDA's discretion, if fact of life program changes are so significant that managing to the existing baseline is not practical. Circumstances authorizing changes are limited; revisions to the current baseline estimate/APB are not automatically authorized for program changes to cost, schedule, or performance parameters. Revisions to the current APB will not be authorized unless there is a significant change in program parameters. A revision to the current APB will not be authorized if proposed merely to avoid a reportable breach. The MDA determines whether to revise the APB.

## Excerpt (verbatim)

> May be revised only: At milestone and FRP decisions; As a result of a major program restructure that is fully funded and approved by the MDA; As a result of a program deviation (breach); or At the MDA's discretion, if fact of life program changes are so significant that managing to the existing b...

---

Provenance: [https://www.waru.edu/aafdid/Acquisition-Program-Baselines](https://www.waru.edu/aafdid/Acquisition-Program-Baselines) · table "Acquisition Program Baselines"
· row 1 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `9afb9ca30382c3f5d69dadc9c6e3ee352f1695fc7538b48e4864a3510dfe9e63` · note_captured: true



---

## Section 114: Requirement: Deviations (req.mca.apb.deviations)

# req.mca.apb.deviations — Deviations

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to all MCA programs maintaining an Acquisition Program Baseline; see Acquisition Program Baselines. Threshold: program_deviation_report_business_days=30; resolution_business_days=90.

## Plain language

Deviations is an information/document requirement under the Major Capability Acquisition (MCA) pathway (Acquisition Program Baselines).

## Sources

- Current: `Acquisition Program Baselines` — Acquisition Program Baselines (no dedicated per-row citation captured; policy table under DoDI 5000.85 baseline/breach policy) <https://www.waru.edu/aafdid/Acquisition-Program-Baselines>

## Verbatim note from AAFDID table row

> The PM will immediately notify the MDA when the PM becomes aware of an impending deviation from any parameter (cost, schedule, performance, etc.). Within 30 business days of occurrence of the deviation, the PM will submit a Program Deviation Report that informs the MDA of the reason for the deviation and planned actions. Within 90 business days of occurrence of the deviation: The PM will bring the program back within APB parameters; or The PM will submit information to the Overarching Integrated Product Team (OIPT) (for ACAT ID), or to an equivalent Component-level review team (for ACAT IB or IC programs), to inform a recommendation to the MDA on whether it is appropriate to approve a revision to an APB. The MDA will decide, after considering the recommendation resulting from the OIPT or equivalent Component-level review, whether it is appropriate to approve a revision to an APB.

## Excerpt (verbatim)

> The PM will immediately notify the MDA when the PM becomes aware of an impending deviation from any parameter (cost, schedule, performance, etc.). Within 30 business days of occurrence of the deviation, the PM will submit a Program Deviation Report that informs the MDA of the reason for the devia...

---

Provenance: [https://www.waru.edu/aafdid/Acquisition-Program-Baselines](https://www.waru.edu/aafdid/Acquisition-Program-Baselines) · table "Acquisition Program Baselines"
· row 2 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `166c0ab15f30210d9675ffe1dda7567e310acff1db0e78707913089bde0b5cc1` · note_captured: true



---

## Section 115: Requirement: Subprograms (10 U.S.C. 4203) (req.mca.apb.subprograms)

# req.mca.apb.subprograms — Subprograms (10 U.S.C. 4203)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to all MCA programs maintaining an Acquisition Program Baseline; see Acquisition Program Baselines.

## Plain language

Subprograms (10 U.S.C. 4203) is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (Acquisition Program Baselines).

## Sources

- Current: `10 U.S.C. § 4203` — Title 10 U.S.C. § 4203 <https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements>

## Verbatim note from AAFDID table row

> When an MDAP requires the delivery of two or more categories of end items that differ significantly in form and function, or delivery in two or more increments or blocks, subprograms may be established for the purpose of acquisition reporting. Once one subprogram is designated, all remaining elements (increments or components) of the program will also be appropriately organized into one or more other subprograms. If a major subprogram is designated, Selected Acquisition Reports, Unit Cost Reports, and program baselines shall reflect cost; schedule and performance information for the MDAP as a whole and for each major subprogram of the MDAP so designated.

## Excerpt (verbatim)

> When an MDAP requires the delivery of two or more categories of end items that differ significantly in form and function, or delivery in two or more increments or blocks, subprograms may be established for the purpose of acquisition reporting. Once one subprogram is designated, all remaining elem...

---

Provenance: [https://www.waru.edu/aafdid/Acquisition-Program-Baselines](https://www.waru.edu/aafdid/Acquisition-Program-Baselines) · table "Acquisition Program Baselines"
· row 3 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `3f2048d3bd28235f9f6c1ffd349cfec377963847e447da9511ddb90ff694e7c8` · note_captured: true



---

## Section 116: Requirement: Significant Nunn-McCurdy Unit Cost Breach (req.mca.breach.significant-nunn-mccurdy)

# req.mca.breach.significant-nunn-mccurdy — Significant Nunn-McCurdy Unit Cost Breach

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to all MCA programs maintaining an Acquisition Program Baseline; see Statutory Program Breach Definitions. Threshold: current_apb_pct=15; original_apb_pct=30.

## Plain language

Significant Nunn-McCurdy Unit Cost Breach is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (Statutory Program Breach Definitions).

## Sources

- Current: `10 U.S.C. § 4371-4377` — Title 10 U.S.C. § 4371 <https://www.waru.edu/aafdid/Exceptions-Waivers-and-Alternative-Requirements>

## Verbatim note from AAFDID table row

> The cost growth threshold, as it relates to the current APB, is defined to be an increase of at least 15 percent over the program acquisition unit cost (PAUC) or average procurement unit cost (APUC) for the current program as shown in the current Baseline Estimate. The cost growth threshold, as it relates to the original APB, is defined to be an increase of at least 30 percent over the PAUC or APUC for the original program as shown in the original Baseline Estimate. Only the current APB will be revised.

## Excerpt (verbatim)

> The cost growth threshold, as it relates to the current APB, is defined to be an increase of at least 15 percent over the program acquisition unit cost (PAUC) or average procurement unit cost (APUC) for the current program as shown in the current Baseline Estimate. The cost growth threshold, as i...

---

Provenance: [https://www.waru.edu/aafdid/Statutory-Program-Breach-Definitions](https://www.waru.edu/aafdid/Statutory-Program-Breach-Definitions) · table "Statutory Program Breach Definitions"
· row 0 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `cc769a30d15e42925cfd8e25eba35f25121d7f542179ee35a76d107587306096` · note_captured: true



---

## Section 117: Requirement: Critical Nunn-McCurdy Unit Cost Breaches (req.mca.breach.critical-nunn-mccurdy)

# req.mca.breach.critical-nunn-mccurdy — Critical Nunn-McCurdy Unit Cost Breaches

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to all MCA programs maintaining an Acquisition Program Baseline; see Statutory Program Breach Definitions. Threshold: current_apb_pct=25; original_apb_pct=50.

## Plain language

Critical Nunn-McCurdy Unit Cost Breaches is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (Statutory Program Breach Definitions).

## Sources

- Current: `10 U.S.C. § 4371-4375` — Title 10 U.S.C. § 4371 <https://www.waru.edu/aafdid/Recurring-Reporting-Requirements>

## Verbatim note from AAFDID table row

> The cost growth threshold, as it relates to the current APB, is defined to be an increase of at least 25 percent over the PAUC or APUC for the program or subprogram as shown in the current Baseline Estimate/APB. The cost growth threshold, as it relates to the original APB, is defined to be an increase of at least 50 percent over the PAUC or APUC for the program or subprogram as shown in the original Baseline Estimate/APB for the program or subprogram. If the program or subprogram is certified rather than terminated, the most recent major milestone must be rescinded and a new milestone is required after certification. The program establishes a revised original Baseline Estimate/APB that reflects MDA certification and approval.

## Excerpt (verbatim)

> The cost growth threshold, as it relates to the current APB, is defined to be an increase of at least 25 percent over the PAUC or APUC for the program or subprogram as shown in the current Baseline Estimate/APB. The cost growth threshold, as it relates to the original APB, is defined to be an inc...

---

Provenance: [https://www.waru.edu/aafdid/Statutory-Program-Breach-Definitions](https://www.waru.edu/aafdid/Statutory-Program-Breach-Definitions) · table "Statutory Program Breach Definitions"
· row 1 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `30fb2dc784efdccec05febb5fef05abdc858b08d3a07d652ccdea39e6bd3758c` · note_captured: true



---

## Section 118: Requirement: Cost or Schedule Growth Notification for a 10 U.S.C. 4252 Certified Program (req.mca.breach.4252-certified-program-change-notification)

# req.mca.breach.4252-certified-program-change-notification — Cost or Schedule Growth Notification for a 10 U.S.C. 4252 Certified Program

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | MDA |
| Recipients | unstated |

**Applicability (prose):** Applies to all MCA programs maintaining an Acquisition Program Baseline; see Statutory Program Breach Definitions.

## Plain language

Cost or Schedule Growth Notification for a 10 U.S.C. 4252 Certified Program is a statutory information/document requirement under the Major Capability Acquisition (MCA) pathway (Statutory Program Breach Definitions).

## Sources

- Current: `10 U.S.C. § 4252` — Title 10 U.S.C. § 4252 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> The PM for an MDAP that has received Milestone B certification will immediately notify the MDA of any changes to the program or a designated major subprogram of such program that alter the substantive basis for the certification of the milestone decision.

## Excerpt (verbatim)

> The PM for an MDAP that has received Milestone B certification will immediately notify the MDA of any changes to the program or a designated major subprogram of such program that alter the substantive basis for the certification of the milestone decision.

---

Provenance: [https://www.waru.edu/aafdid/Statutory-Program-Breach-Definitions](https://www.waru.edu/aafdid/Statutory-Program-Breach-Definitions) · table "Statutory Program Breach Definitions"
· row 2 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `59a442684f43511d82b9bba254774f85b89be327b63e379595f44a0d20b9ce1a` · note_captured: true



---

## Section 119: Requirement: Contractor Business Data Report (req.mca.csdr.contractor-business-data-report)

# req.mca.csdr.contractor-business-data-report — Contractor Business Data Report

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | CSDR plan approval authority |
| Recipients | unstated |

**Applicability (prose):** See notes: conditions vary by ACAT level, program type, and dollar threshold (copied verbatim). Threshold: > $250 million, then-year dollars.

## Plain language

Contractor Business Data Report is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway (CSDR cost reporting).

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Required for contractor business entities (e.g., plant, site, or business unit) responsible for contracts or subcontracts with CSDR requirements that are expected to exceed $250 million, then-year dollars. Not required for business units based solely on CSDR requirement Middle Tier Acquisition Program contracts.

## Excerpt (verbatim)

> Required for contractor business entities (e.g., plant, site, or business unit) responsible for contracts or subcontracts with CSDR requirements that are expected to exceed $250 million, then-year dollars. Not required for business units based solely on CSDR requirement Middle Tier Acquisition Pr...

---

Provenance: [https://www.waru.edu/aafdid/Cost-Data-Reporting-Requirements](https://www.waru.edu/aafdid/Cost-Data-Reporting-Requirements) · table "Cost Data Reporting Requirements (CSDR)"
· row 0 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `7c9e27b9877fddb506fd7e4e044f3cea3ac7fd76667b796a8249a0e3dd92d257` · note_captured: true



---

## Section 120: Requirement: Contractor Cost Data Report (req.mca.csdr.contractor-cost-data-report)

# req.mca.csdr.contractor-cost-data-report — Contractor Cost Data Report

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | CSDR plan approval authority |
| Recipients | unstated |

**Applicability (prose):** See notes: conditions vary by ACAT level, program type, and dollar threshold (copied verbatim).

## Plain language

Contractor Cost Data Report is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway (CSDR cost reporting).

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> acat_i_ii_programs: All contracts, subcontracts, government-performed efforts, and major components (e.g., government furnished equipment), including FMS and programs in sustainment, regardless of acquisition phase and contract type, including non-FAR agreements, valued at more than $50 million, then-year dollars, for current and former ACAT I – II programs. High-risk or high-technical-interest, as determined by the CSDR plan approval authority, or software contracts priced between $20 million and $50 million, then-year dollars. | information_system_programs: All contracts, subcontracts, government-performed efforts, and major components (e.g., government furnished equipment), regardless of acquisition phase and contract type, including non-FAR agreements, valued at more than $50 million, then-year dollars, for IS programs anticipated to exceed $100 million, then-year dollars, in acquisition expenditures. High-risk or high-technical-interest, as determined by the CSDR plan approval authority, or software contracts priced between $20 million and $50 million, then-year dollars. | middle_tier_acquisition_programs: All contracts, subcontracts, government-performed efforts, and major components (e.g., government furnished equipment), regardless of acquisition phase and contract type, including non-FAR agreements, valued at more than $20 million, then-year dollars, for Middle Tier Acquisition Programs anticipated to exceed $100 million, then-year dollars, in acquisition expenditures. | other_programs_gt_100m: May be required at the discretion of the CSDR approval authority for all high interest or high-risk contracts, subcontracts, or government-performed efforts. | not_required: Contracts on programs with anticipated acquisition expenditures less than $100 million, then-year dollars. Contracts priced below $20 million, then-year dollars. PM requests and obtains approval from the DDCA for a reporting waiver (e.g., procurement of commercial systems).

## Excerpt (verbatim)

> acat_i_ii_programs: All contracts, subcontracts, government-performed efforts, and major components (e.g., government furnished equipment), including FMS and programs in sustainment, regardless of acquisition phase and contract type, including non-FAR agreements, valued at more than $50 million, ...

---

Provenance: [https://www.waru.edu/aafdid/Cost-Data-Reporting-Requirements](https://www.waru.edu/aafdid/Cost-Data-Reporting-Requirements) · table "Cost Data Reporting Requirements (CSDR)"
· row 1 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `1a5b7556c2142169ac6e83b84fec06a23ccdcdb514d091e4f4195a215ef77de5` · note_captured: true



---

## Section 121: Requirement: Maintenance and Repair Parts Data Report (req.mca.csdr.maintenance-and-repair-parts-data-report)

# req.mca.csdr.maintenance-and-repair-parts-data-report — Maintenance and Repair Parts Data Report

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | CSDR plan approval authority |
| Recipients | unstated |

**Applicability (prose):** See notes: conditions vary by ACAT level, program type, and dollar threshold (copied verbatim). Threshold: > $100 million, then-year dollars.

## Plain language

Maintenance and Repair Parts Data Report is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway (CSDR cost reporting).

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> All sustainment contracts, government-performed efforts, and major components (e.g., government furnished equipment), regardless of contract type, including non-FAR agreements, valued at more than $50 million, then-year dollars, for programs that exceed ACAT I-II level thresholds and IS programs that are anticipated to exceed $100 million, then-year dollars, when equivalent information cannot be provided by the program manager, at the discretion of the CSDR plan approval authority.

## Excerpt (verbatim)

> All sustainment contracts, government-performed efforts, and major components (e.g., government furnished equipment), regardless of contract type, including non-FAR agreements, valued at more than $50 million, then-year dollars, for programs that exceed ACAT I-II level thresholds and IS programs ...

---

Provenance: [https://www.waru.edu/aafdid/Cost-Data-Reporting-Requirements](https://www.waru.edu/aafdid/Cost-Data-Reporting-Requirements) · table "Cost Data Reporting Requirements (CSDR)"
· row 2 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `589f08acdb999c3ff563e37a9b9931238906e08b20adf9bfcdfb1bccd6696e69` · note_captured: true



---

## Section 122: Requirement: Program Resource Distribution Table (req.mca.csdr.program-resource-distribution-table)

# req.mca.csdr.program-resource-distribution-table — Program Resource Distribution Table

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | CSDR plan approval authority |
| Recipients | unstated |

**Applicability (prose):** See notes: conditions vary by ACAT level, program type, and dollar threshold (copied verbatim).

## Plain language

Program Resource Distribution Table is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway (CSDR cost reporting).

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> ACAT I-II Level Programs: All contracts, subcontracts, government-performed efforts, and major components (e.g., government furnished equipment), including foreign military sales (FMS) and programs in sustainment, regardless of acquisition phase and contract type, including non-Federal Acquisition Regulation (FAR) agreements, valued at more than $50 million, then-year dollars, for ACAT I-II level programs. High-risk or high-technical-interest, as determined by the CSDR plan approval authority, or software contracts priced between $20 million and $50 million, then-year dollars.

## Excerpt (verbatim)

> ACAT I-II Level Programs: All contracts, subcontracts, government-performed efforts, and major components (e.g., government furnished equipment), including foreign military sales (FMS) and programs in sustainment, regardless of acquisition phase and contract type, including non-Federal Acquisitio...

---

Provenance: [https://www.waru.edu/aafdid/Cost-Data-Reporting-Requirements](https://www.waru.edu/aafdid/Cost-Data-Reporting-Requirements) · table "Cost Data Reporting Requirements (CSDR)"
· row 3 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `33ff523292ee2b8cae8bcc3e656266542c2da2ffe10d3af10121452efa5ca1bc` · note_captured: true



---

## Section 123: Requirement: Software Resources Data Report (req.mca.csdr.software-resources-data-report)

# req.mca.csdr.software-resources-data-report — Software Resources Data Report

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | CSDR plan approval authority |
| Recipients | unstated |

**Applicability (prose):** See notes: conditions vary by ACAT level, program type, and dollar threshold (copied verbatim).

## Plain language

Software Resources Data Report is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway (CSDR cost reporting).

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> development_and_erp_efforts: All contracts, subcontracts, and government-performed efforts, regardless of acquisition phase and contract type, including non-FAR agreements, for developing and/or producing software valued at more than $20 million, then-year dollars, for: Programs that exceed the ACAT I-II level thresholds. IS programs anticipated to exceed $100 million, then-year dollars, in acquisition expenditures. All contracts, subcontracts, government-performed efforts, and major components (e.g., government furnished equipment), regardless of acquisition phase and contract type, including non-FAR agreements, valued at more than $20 million, then-year dollars, for Middle Tier Acquisition Programs anticipated to exceed $100 million, then-year dollars, in acquisition expenditures. High-risk or high-technical-interest software efforts estimated below $20 million, then-year dollars, as determined by the CSDR plan approval authority, if the overall effort inclusive of non-software efforts exceeds $20 million, then-year dollars. | maintenance_efforts: For all contracts, subcontracts, and government-performed efforts, regardless of acquisition phase and contract type, including non-FAR agreements, for: Programs with previous SRDR development or enterprise resource planning requirements or software maintenance efforts of more than $20 million, then-year dollars. Programs that exceed the ACAT I-II level thresholds. IS programs anticipated to exceed $100 million, then-year dollars, in acquisition expenditures.

## Excerpt (verbatim)

> development_and_erp_efforts: All contracts, subcontracts, and government-performed efforts, regardless of acquisition phase and contract type, including non-FAR agreements, for developing and/or producing software valued at more than $20 million, then-year dollars, for: Programs that exceed the A...

---

Provenance: [https://www.waru.edu/aafdid/Cost-Data-Reporting-Requirements](https://www.waru.edu/aafdid/Cost-Data-Reporting-Requirements) · table "Cost Data Reporting Requirements (CSDR)"
· row 4 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `b902eed70a626da986f869a92166dae02c827b853bc717772793f4bf02c3e31e` · note_captured: true



---

## Section 124: Requirement: Technical Data Report (req.mca.csdr.technical-data-report)

# req.mca.csdr.technical-data-report — Technical Data Report

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | CSDR plan approval authority |
| Recipients | unstated |

**Applicability (prose):** See notes: conditions vary by ACAT level, program type, and dollar threshold (copied verbatim). Threshold: > $100 million, then-year dollars.

## Plain language

Technical Data Report is a regulatory information/document requirement under the Major Capability Acquisition (MCA) pathway (CSDR cost reporting).

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> All contracts, government-performed efforts, and major components (e.g., government furnished equipment), regardless of acquisition phase and contract type, including non-FAR agreements, valued at more than $50 million, then-year dollars, for programs that exceed the ACAT I and II level threshold and IS programs anticipated to exceed $100 million, then-year dollars, in acquisition expenditures when equivalent information cannot be provided by the program manager, at the discretion of the CSDR plan approval authority.

## Excerpt (verbatim)

> All contracts, government-performed efforts, and major components (e.g., government furnished equipment), regardless of acquisition phase and contract type, including non-FAR agreements, valued at more than $50 million, then-year dollars, for programs that exceed the ACAT I and II level threshold...

---

Provenance: [https://www.waru.edu/aafdid/Cost-Data-Reporting-Requirements](https://www.waru.edu/aafdid/Cost-Data-Reporting-Requirements) · table "Cost Data Reporting Requirements (CSDR)"
· row 5 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `52e912c0eb354ecedadd55b3a5340ad334c079c795c1f8b8e31fafeb8e728891` · note_captured: true



---

## Section 125: Requirement: EVMS application — < $20M (optional, PM discretion) (req.mca.20m)

# req.mca.20m — EVMS application — < $20M (optional, PM discretion)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** EVMS application threshold: < $20M (then-year dollars). EVMS not required; may be applied at PM discretion based on risk to the Government Threshold: < $20M (then-year dollars).

## Plain language

EVMS application — < $20M (optional, PM discretion) is an information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `FAR 52.234-4` — Federal Acquisition Regulation 52.234-4 <https://www.waru.edu/aafdid/EVMS-Application-Requirements>
- Current: `DFARS 234.201` — Defense Federal Acquisition Regulation Supplement 234.201 <https://www.waru.edu/aafdid/EVMS-Application-Requirements>

## Verbatim note from AAFDID table row

> EVMS not required; may be applied at PM discretion based on risk to the Government NOTE: not a mandatory item at this tier; predicate gates on an undeclared profile field ('pm_elected_optional_evms_reporting') and will always resolve UNDETERMINED, never wrongly TRUE. Requires business case analysis and MDA approval.

## Excerpt (verbatim)

> Requires business case analysis and MDA approval.

---

Provenance: [https://www.waru.edu/aafdid/EVMS-Application-Requirements](https://www.waru.edu/aafdid/EVMS-Application-Requirements) · table "EVMS Application Requirements"
· row 0 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `9e0c44457df1bee8ab9ef90eb7a121a57c209b1615eab855769457cc8e9484f3` · note_captured: true



---

## Section 126: Requirement: EVMS application — ≥ $20M &<$100M (req.mca.20m-100m)

# req.mca.20m-100m — EVMS application — ≥ $20M &<$100M

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** EVMS application threshold: ≥ $20M &<$100M (then-year dollars). EVMS Required; Contractor is required to have an EVMS that complies with the guidelines in EIA-748.* Threshold: ≥ $20M &<$100M (then-year dollars).

## Plain language

EVMS application — ≥ $20M &<$100M is an information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `FAR 52.234-4` — Federal Acquisition Regulation 52.234-4 <https://www.waru.edu/aafdid/EVMS-Application-Requirements>
- Current: `DFARS 234.201` — Defense Federal Acquisition Regulation Supplement 234.201 <https://www.waru.edu/aafdid/EVMS-Application-Requirements>

## Verbatim note from AAFDID table row

> EVMS Required; Contractor is required to have an EVMS that complies with the guidelines in EIA-748.* The Government reserves the right to review a contractor’s EVMS when deemed necessary to verify compliance.

## Excerpt (verbatim)

> The Government reserves the right to review a contractor’s EVMS when deemed necessary to verify compliance.

---

Provenance: [https://www.waru.edu/aafdid/EVMS-Application-Requirements](https://www.waru.edu/aafdid/EVMS-Application-Requirements) · table "EVMS Application Requirements"
· row 1 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `6566ec914f774e8559457d73a64f8970a948bc03e4e107d0bc4dd0e0e202a508` · note_captured: true



---

## Section 127: Requirement: EVMS application — ≥ $100M (req.mca.100m)

# req.mca.100m — EVMS application — ≥ $100M

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** EVMS application threshold: ≥ $100M (then-year dollars). EVMS Required; Contractor is required to have an EVMS that has been determined to be in compliance with the guidelines in EIA-748.* Threshold: ≥ $100M (then-year dollars).

## Plain language

EVMS application — ≥ $100M is an information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DoDI 5000.85` — DoDI 5000.85 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `FAR 52.234-4` — Federal Acquisition Regulation 52.234-4 <https://www.waru.edu/aafdid/EVMS-Application-Requirements>
- Current: `DFARS 234.201` — Defense Federal Acquisition Regulation Supplement 234.201 <https://www.waru.edu/aafdid/EVMS-Application-Requirements>

## Verbatim note from AAFDID table row

> EVMS Required; Contractor is required to have an EVMS that has been determined to be in compliance with the guidelines in EIA-748.* The Contractor will provide access to all pertinent records and data requested by the Contracting Officer or duly authorized representative as necessary to permit initial and ongoing Government compliance reviews to ensure that the EVMS complies, and continues to comply, with the guidelines in EIA-748.*

## Excerpt (verbatim)

> The Contractor will provide access to all pertinent records and data requested by the Contracting Officer or duly authorized representative as necessary to permit initial and ongoing Government compliance reviews to ensure that the EVMS complies, and continues to comply, with the guidelines in EI...

---

Provenance: [https://www.waru.edu/aafdid/EVMS-Application-Requirements](https://www.waru.edu/aafdid/EVMS-Application-Requirements) · table "EVMS Application Requirements"
· row 2 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `d337193321f387456924f357fcf04e12ab7de21910d467b90c9b6ce6508b4497` · note_captured: true



---

## Section 128: Requirement: EVMS reporting — < $20M (optional, PM discretion) (req.mca.evms-reporting.lt-20m)

# req.mca.evms-reporting.lt-20m — EVMS reporting — < $20M (optional, PM discretion)

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | recurring.mca |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** EVMS reporting threshold: < $20M (then-year dollars). Not required Threshold: < $20M (then-year dollars).

## Plain language

EVMS reporting — < $20M (optional, PM discretion) is an information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DI-MGMT-81861` — Data Item Description DI-MGMT-81861 <https://www.waru.edu/aafdid/EVMS-Reporting-Requirements>

## Verbatim note from AAFDID table row

> Not required NOTE: not a mandatory item at this tier; predicate gates on an undeclared profile field ('pm_elected_optional_evms_reporting') and will always resolve UNDETERMINED, never wrongly TRUE. Integrated Program Management Data and Analysis Report (IPMDAR) may be used if cost and/or schedule reporting is requested by the program management office.

## Excerpt (verbatim)

> Integrated Program Management Data and Analysis Report (IPMDAR) may be used if cost and/or schedule reporting is requested by the program management office.

---

Provenance: [https://www.waru.edu/aafdid/EVMS-Reporting-Requirements](https://www.waru.edu/aafdid/EVMS-Reporting-Requirements) · table "EVMS Reporting Requirements"
· row 0 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `99769d2ec95c9b1fdc46baedf539733a051a2458ba7b5ef39fae955687b347cd` · note_captured: true



---

## Section 129: Requirement: EVMS reporting — ≥ $20M & < $100M (req.mca.evms-reporting.20m-to-100m)

# req.mca.evms-reporting.20m-to-100m — EVMS reporting — ≥ $20M & < $100M

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | recurring.mca |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** EVMS reporting threshold: ≥ $20M & < $100M (then-year dollars). Required monthly when EVMS requirement is on contract Threshold: ≥ $20M & < $100M (then-year dollars).

## Plain language

EVMS reporting — ≥ $20M & < $100M is an information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DI-MGMT-81861` — Data Item Description DI-MGMT-81861 <https://www.waru.edu/aafdid/EVMS-Reporting-Requirements>

## Verbatim note from AAFDID table row

> Required monthly when EVMS requirement is on contract All IPMDAR datasets/files must be included in the CDRL. Tailoring in accordance with DI-MGMT-81861 and Implementation Guide is allowed.

## Excerpt (verbatim)

> All IPMDAR datasets/files must be included in the CDRL. Tailoring in accordance with DI-MGMT-81861 and Implementation Guide is allowed.

---

Provenance: [https://www.waru.edu/aafdid/EVMS-Reporting-Requirements](https://www.waru.edu/aafdid/EVMS-Reporting-Requirements) · table "EVMS Reporting Requirements"
· row 1 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `5b269cccc40bf079b76e9d4e0efa3b8949cc2c5a0131f57e5ba9ef3dd7c0f040` · note_captured: true



---

## Section 130: Requirement: EVMS reporting — ≥ $100M (req.mca.evms-reporting.gte-100m)

# req.mca.evms-reporting.gte-100m — EVMS reporting — ≥ $100M

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | recurring.mca |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** EVMS reporting threshold: ≥ $100M (then-year dollars). Required monthly when EVMS requirement is on contract Threshold: ≥ $100M (then-year dollars).

## Plain language

EVMS reporting — ≥ $100M is an information/document requirement under the Major Capability Acquisition (MCA) pathway.

## Sources

- Current: `DI-MGMT-81861` — Data Item Description DI-MGMT-81861 <https://www.waru.edu/aafdid/EVMS-Reporting-Requirements>

## Verbatim note from AAFDID table row

> Required monthly when EVMS requirement is on contract IPMDAR is required. All files are required.

## Excerpt (verbatim)

> IPMDAR is required. All files are required.

---

Provenance: [https://www.waru.edu/aafdid/EVMS-Reporting-Requirements](https://www.waru.edu/aafdid/EVMS-Reporting-Requirements) · table "EVMS Reporting Requirements"
· row 2 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `6667c8d38f414f5de74eeff322f5f5f2a84d302a0871da4e5a070d9bb2fc9e29` · note_captured: true



---

## Section 131: Requirement: Determine that the acquisition supports core, 3 priority functions of the DoD. (req.mca.1-determine-that-the-acquisition-supports-core-3-priority-fu)

# req.mca.1-determine-that-the-acquisition-supports-core-3-priority-fu — Determine that the acquisition supports core, 3 priority functions of the DoD.

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Major Capability Acquisition programs subject to CCA determination.

## Plain language

1. Determine that the acquisition supports core, 3 priority functions of the DoD. — a Clinger-Cohen Act compliance action, evidenced by ICD, Information Systems (IS) ICD, or urgent need requirements documents.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/CCA-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: ICD, Information Systems (IS) ICD, or urgent need requirements documents

## Excerpt (verbatim)

> ICD, Information Systems (IS) ICD, or urgent need requirements documents

---

Provenance: [https://www.waru.edu/aafdid/CCA-Compliance](https://www.waru.edu/aafdid/CCA-Compliance) · table "CCA Compliance"
· row 0 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `3e7daf1c4ed570145d8f26ec998da656f943741a2a0e13c680980c7b3e01cfb2` · note_captured: true



---

## Section 132: Requirement: Establish outcome-based performance measures 3, 4 linked to strategic goals. (req.mca.2-establish-outcome-based-performance-measures-3-4-linked-to)

# req.mca.2-establish-outcome-based-performance-measures-3-4-linked-to — Establish outcome-based performance measures 3, 4 linked to strategic goals.

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Major Capability Acquisition programs subject to CCA determination.

## Plain language

2. Establish outcome-based performance measures 3, 4 linked to strategic goals. — a Clinger-Cohen Act compliance action, evidenced by 7 ICD, IS ICD, CDD, AoA, APB.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/CCA-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: 7 ICD, IS ICD, CDD, AoA, APB

## Excerpt (verbatim)

> 7 ICD, IS ICD, CDD, AoA, APB

---

Provenance: [https://www.waru.edu/aafdid/CCA-Compliance](https://www.waru.edu/aafdid/CCA-Compliance) · table "CCA Compliance"
· row 1 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `55306b64798497a553f5843d595556e41b47960172f8f35fad49b0ced595c4b5` · note_captured: true



---

## Section 133: Requirement: Redesign the processes that the system supports to reduce costs, improve effectiveness and maximize 3, 4 the use of commercial off-the-shelf technology. (req.mca.3-redesign-the-processes-that-the-system-supports-to-reduce-)

# req.mca.3-redesign-the-processes-that-the-system-supports-to-reduce- — Redesign the processes that the system supports to reduce costs, improve effectiveness and maximize 3, 4 the use of commercial off-the-shelf technology.

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Major Capability Acquisition programs subject to CCA determination.

## Plain language

3. Redesign the processes that the system supports to reduce costs, improve effectiveness and maximize 3, 4 the use of commercial off-the-shelf technology. — a Clinger-Cohen Act compliance action, evidenced by ICD, IS ICD, Concept of Operations, AoA, Business Process Reengineering.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/CCA-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: ICD, IS ICD, Concept of Operations, AoA, Business Process Reengineering

## Excerpt (verbatim)

> ICD, IS ICD, Concept of Operations, AoA, Business Process Reengineering

---

Provenance: [https://www.waru.edu/aafdid/CCA-Compliance](https://www.waru.edu/aafdid/CCA-Compliance) · table "CCA Compliance"
· row 2 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `02e40040152fc71de17f7a5800201d1b5df81fa4de2a5b7aa50070f640e01e05` · note_captured: true



---

## Section 134: Requirement: Determine that no private sector or government 4, 5 source can better support the function. (req.mca.4-determine-that-no-private-sector-or-government-4-5-source-)

# req.mca.4-determine-that-no-private-sector-or-government-4-5-source- — Determine that no private sector or government 4, 5 source can better support the function.

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Major Capability Acquisition programs subject to CCA determination.

## Plain language

4. Determine that no private sector or government 4, 5 source can better support the function. — a Clinger-Cohen Act compliance action, evidenced by Acquisition Strategy, AoA.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/CCA-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: Acquisition Strategy, AoA

## Excerpt (verbatim)

> Acquisition Strategy, AoA

---

Provenance: [https://www.waru.edu/aafdid/CCA-Compliance](https://www.waru.edu/aafdid/CCA-Compliance) · table "CCA Compliance"
· row 3 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `d5f4aaeb7ae44294a5b02dcdbad8930baa25ea358ee2c8df1ba0f1e492b5b15d` · note_captured: true



---

## Section 135: Requirement: 4, 5 5. Conduct an analysis of alternatives. (req.mca.4-5-5-conduct-an-analysis-of-alternatives)

# req.mca.4-5-5-conduct-an-analysis-of-alternatives — 4, 5 5. Conduct an analysis of alternatives.

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Major Capability Acquisition programs subject to CCA determination.

## Plain language

4, 5 5. Conduct an analysis of alternatives. — a Clinger-Cohen Act compliance action, evidenced by AoA.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/CCA-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: AoA

## Excerpt (verbatim)

> AoA

---

Provenance: [https://www.waru.edu/aafdid/CCA-Compliance](https://www.waru.edu/aafdid/CCA-Compliance) · table "CCA Compliance"
· row 4 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `a53abf988ccad1489a5a6745da95a5a4bdcb98dcddbd3b3858876294a52e1810` · note_captured: true



---

## Section 136: Requirement: Conduct an economic analysis that includes a calculation of the return on investment; or for non-AIS (req.mca.6-conduct-an-economic-analysis-that-includes-a-calculation-o)

# req.mca.6-conduct-an-economic-analysis-that-includes-a-calculation-o — Conduct an economic analysis that includes a calculation of the return on investment; or for non-AIS

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Major Capability Acquisition programs subject to CCA determination.

## Plain language

6. Conduct an economic analysis that includes a calculation of the return on investment; or for non-AIS — a Clinger-Cohen Act compliance action, evidenced by Component Cost Estimate, Component Cost Position.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/CCA-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: Component Cost Estimate, Component Cost Position

## Excerpt (verbatim)

> Component Cost Estimate, Component Cost Position

---

Provenance: [https://www.waru.edu/aafdid/CCA-Compliance](https://www.waru.edu/aafdid/CCA-Compliance) · table "CCA Compliance"
· row 5 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `051c85cea96a617c5228e1f43de30d4f021dc436733df7a25c54f1364a47173d` · note_captured: true



---

## Section 137: Requirement: Develop clearly established measures and 4 accountability for program progress. (req.mca.7-develop-clearly-established-measures-and-4-accountability-)

# req.mca.7-develop-clearly-established-measures-and-4-accountability- — Develop clearly established measures and 4 accountability for program progress.

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Major Capability Acquisition programs subject to CCA determination.

## Plain language

7. Develop clearly established measures and 4 accountability for program progress. — a Clinger-Cohen Act compliance action, evidenced by Acquisition Strategy, APB 7 TEMP 7 ,.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/CCA-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: Acquisition Strategy, APB 7 TEMP 7 ,

## Excerpt (verbatim)

> Acquisition Strategy, APB 7 TEMP 7 ,

---

Provenance: [https://www.waru.edu/aafdid/CCA-Compliance](https://www.waru.edu/aafdid/CCA-Compliance) · table "CCA Compliance"
· row 6 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `5e690d441e0e0c3c83dcfae8fa59a23664c4fba1378da67fe4f8afcd431021a6` · note_captured: true



---

## Section 138: Requirement: Ensure that the acquisition is consistent with the DoD Information Enterprise policies and architecture, 4 as described in DoDI 5000.82 . (req.mca.8-ensure-that-the-acquisition-is-consistent-with-the-dod-inf)

# req.mca.8-ensure-that-the-acquisition-is-consistent-with-the-dod-inf — Ensure that the acquisition is consistent with the DoD Information Enterprise policies and architecture, 4 as described in DoDI 5000.82 .

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Major Capability Acquisition programs subject to CCA determination.

## Plain language

8. Ensure that the acquisition is consistent with the DoD Information Enterprise policies and architecture, 4 as described in DoDI 5000.82 . — a Clinger-Cohen Act compliance action, evidenced by CDD NR-KPP, ISP, Applicable JIE Reference Architectures.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/CCA-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: CDD NR-KPP, ISP, Applicable JIE Reference Architectures

## Excerpt (verbatim)

> CDD NR-KPP, ISP, Applicable JIE Reference Architectures

---

Provenance: [https://www.waru.edu/aafdid/CCA-Compliance](https://www.waru.edu/aafdid/CCA-Compliance) · table "CCA Compliance"
· row 7 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `b0db9999fa352ee5f5d20b0520c803b491b087cf374270bae6768bf1be8b5865` · note_captured: true



---

## Section 139: Requirement: Ensure that the program has a Cybersecurity Strategy that is consistent with DoD policies, standards and architectures, to include relevant 4 standards. (req.mca.9-ensure-that-the-program-has-a-cybersecurity-strategy-that-)

# req.mca.9-ensure-that-the-program-has-a-cybersecurity-strategy-that- — Ensure that the program has a Cybersecurity Strategy that is consistent with DoD policies, standards and architectures, to include relevant 4 standards.

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Major Capability Acquisition programs subject to CCA determination.

## Plain language

9. Ensure that the program has a Cybersecurity Strategy that is consistent with DoD policies, standards and architectures, to include relevant 4 standards. — a Clinger-Cohen Act compliance action, evidenced by Cybersecurity Strategy, Program Protection Plan, Risk Management Framework Security Plan.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/CCA-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: Cybersecurity Strategy, Program Protection Plan, Risk Management Framework Security Plan

## Excerpt (verbatim)

> Cybersecurity Strategy, Program Protection Plan, Risk Management Framework Security Plan

---

Provenance: [https://www.waru.edu/aafdid/CCA-Compliance](https://www.waru.edu/aafdid/CCA-Compliance) · table "CCA Compliance"
· row 8 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `0bd91df215192433bcc55aef97d36129c7d2bc8d73e2954060c111ec7c47a9d1` · note_captured: true



---

## Section 140: Requirement: Ensure, to the maximum extent practicable, (2) modular contracting has been used, and the program is being implemented in phased, successive increments, each of which meets part of the mission need and delivers measurable benefit, independent 4 of future increments. (req.mca.10-ensure-to-the-maximum-extent-practicable-2-modular-contra)

# req.mca.10-ensure-to-the-maximum-extent-practicable-2-modular-contra — Ensure, to the maximum extent practicable, (2) modular contracting has been used, and the program is being implemented in phased, successive increments, each of which meets part of the mission need and delivers measurable benefit, independent 4 of future increments.

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Major Capability Acquisition programs subject to CCA determination.

## Plain language

10. Ensure, to the maximum extent practicable, (2) modular contracting has been used, and the program is being implemented in phased, successive increments, each of which meets part of the mission need and delivers measurable benefit, independent 4 of future increments. — a Clinger-Cohen Act compliance action, evidenced by Acquisition Strategy.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/CCA-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: Acquisition Strategy

## Excerpt (verbatim)

> Acquisition Strategy

---

Provenance: [https://www.waru.edu/aafdid/CCA-Compliance](https://www.waru.edu/aafdid/CCA-Compliance) · table "CCA Compliance"
· row 9 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `3b27690643d1b50259c2a391fba20a9427838abc96b932517abca85bd736f5e2` · note_captured: true



---

## Section 141: Requirement: Register Mission-Critical and Mission-Essential 4, 6 systems with the DoD CIO. (req.mca.11-register-mission-critical-and-mission-essential-4-6-syste)

# req.mca.11-register-mission-critical-and-mission-essential-4-6-syste — Register Mission-Critical and Mission-Essential 4, 6 systems with the DoD CIO.

| Field | Value |
| --- | --- |
| Pathways | mca |
| Events | (recurring / unconditional) |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | unstated |

**Applicability (prose):** Clinger-Cohen Act (CCA) compliance action; applies to all Major Capability Acquisition programs subject to CCA determination.

## Plain language

11. Register Mission-Critical and Mission-Essential 4, 6 systems with the DoD CIO. — a Clinger-Cohen Act compliance action, evidenced by DoD Information Technology Portfolio Repository.

## Sources

- Current: `Clinger-Cohen Act (CCA)` — Clinger-Cohen Act compliance, as named by this AAFDID table (CCA Compliance) <https://www.waru.edu/aafdid/CCA-Compliance>

## Verbatim note from AAFDID table row

> Evidenced by: DoD Information Technology Portfolio Repository

## Excerpt (verbatim)

> DoD Information Technology Portfolio Repository

---

Provenance: [https://www.waru.edu/aafdid/CCA-Compliance](https://www.waru.edu/aafdid/CCA-Compliance) · table "CCA Compliance"
· row 10 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `895ae34b263b10fd1b0fca8ffb1fb73d16ce3589590ce37e40fcfac214a353b3` · note_captured: true
