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


# Middle Tier of Acquisition reference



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

## Section 6: Pathway: Middle Tier of Acquisition

# Middle Tier of Acquisition (MTA)

Governing directive: **DoDI 5000.80**

Middle Tier of Acquisition: rapid prototyping or rapid fielding of residual or fully-functioning capability within an approved MTA program, bypassing some traditional milestone oversight.

No AAFDID overview page for MTA was captured in this extraction (see EXTRACTION_REPORT.md). Structurally, the captured tables show an MTA Program Entrance (ADM signed by the Decision Authority starts the MTA clock), submissions throughout program execution, and an MTA Program Exit; statutory/regulatory items apply by major/non-major system designation rather than by named milestone.

## Events in sequence

| # | Event | Kind | Decision authority |
| --- | --- | --- | --- |
| 0 | MTA Program Entrance (`mta.program_entrance`) | phase_entry | DA |
| 1 | Throughout MTA Program Execution (`mta.program_execution`) | recurring | — |
| 2 | At MTA Program Exit (`mta.program_exit`) | phase_exit | DA |

## Requirements at MTA Program Entrance (`mta.program_entrance`)

- [`req.mta.acquisition-strategy-to-include-security-schedule-technical-`](requirements/req.mta.acquisition-strategy-to-include-security-schedule-technical-.md) Acquisition Strategy, to include – security, schedule, technical, and production risks; a test strategy or an assessment of test results with validation of required cybersecurity and interoperability as 4 applicable ; and a transition plan... — *unspecified*
- [`req.mta.adm-signed-by-the-da`](requirements/req.mta.adm-signed-by-the-da.md) ADM signed by the DA — *unspecified*
- [`req.mta.approved-requirement`](requirements/req.mta.approved-requirement.md) Approved Requirement — *unspecified*
- [`req.mta.cost-estimate`](requirements/req.mta.cost-estimate.md) Cost Estimate — *unspecified*
- [`req.mta.initial-pid-entry`](requirements/req.mta.initial-pid-entry.md) Initial PID Entry — *unspecified*
- [`req.mta.lifecycle-sustainment-plan`](requirements/req.mta.lifecycle-sustainment-plan.md) Lifecycle Sustainment Plan — *unspecified*
- [`req.mta.written-decision-by-usd-a-s`](requirements/req.mta.written-decision-by-usd-a-s.md) Written decision by USD(A&S) — *unspecified*

## Requirements at Throughout MTA Program Execution (`mta.program_execution`)

- [`req.mta.updated-pid-entry`](requirements/req.mta.updated-pid-entry.md) Updated PID Entry — *unspecified*

## Requirements at At MTA Program Exit (`mta.program_exit`)

- [`req.mta.an-assessment-of-test-results`](requirements/req.mta.an-assessment-of-test-results.md) An assessment of test results — *unspecified*
- [`req.mta.final-pid-capturing-updated-entries-to-include-the-outcome-s`](requirements/req.mta.final-pid-capturing-updated-entries-to-include-the-outcome-s.md) Final PID capturing updated entries, to include the outcome, sustainment, and final budget of the MTA program — *unspecified*
- [`req.mta.outcome-determination-adm-signed-by-the-da`](requirements/req.mta.outcome-determination-adm-signed-by-the-da.md) Outcome determination ADM signed by the DA — *unspecified*



---

## Section 7: Requirement: Acquisition Decision Memorandum (ADM) (req.mta.acquisition-decision-memorandum-adm)

# req.mta.acquisition-decision-memorandum-adm — Acquisition Decision Memorandum (ADM)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | Decision Authority (DA) |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

Acquisition Decision Memorandum (ADM) is a regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Documents MDA decisions and direction. Per new policy update dated Oct 20, 2022 - After approval of the program for use of the MTA pathway, the DA will sign their program ADM. The ADM signature will then start the MTA clock.

## Excerpt (verbatim)

> Regulatory. Documents MDA decisions and direction. Per new policy update dated Oct 20, 2022 - After approval of the program for use of the MTA pathway, the DA will sign their program ADM. The ADM signature will then start the MTA clock.

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 0 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `531e292076f1073adf275774a3df8f6d8d50a2701edb1935421074ed404487fa` · note_captured: true



---

## Section 8: Requirement: ACQUISITION STRATEGY (req.mta.acquisition-strategy)

# req.mta.acquisition-strategy — ACQUISITION STRATEGY

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to major MTA systems only. NOTE: 'is_major_system' is not yet a declared field in schema/program-profile.schema.json — this predicate always resolves UNDETERMINED until the intake schema adds it.

## Plain language

ACQUISITION STRATEGY is a mixed statutory/regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for Major systems. Regulatory for Non-major systems. The Acquisition Strategy includes STATUTORY and Regulatory information. Major changes to the plan reflected in the Acquisition Strategy require DA approval. The DA must review and approve the strategy when there has been a significant change to the cost, schedule, or performance of the program (or system) or there has been a critical change to the cost of the program (or system). The strategy may also be reviewed and approved at any time considered relevant by the DA. The following requirements will be satisfied in the Acquisition Strategy: ACQUISITION APPROACH BENEFIT ANALYSIS AND DETERMINATION, applies to bundled acquisitions only; BUSINESS STRATEGY; CONTRACTING STRATEGY, to include CONTRACT-TYPE DETERMINATION, satisfied when the DA approves the Acquisition Strategy with specified contract types, and Termination Liability Estimate; COOPERATIVE OPPORTUNITIES; GENERAL EQUIPMENT VALUATION; Industrial Base Capabilities Considerations; INTELLECTUAL PROPERTY (IP) STRATEGY, for major weapon systems and subsystems; MARKET RESEARCH; Modular Open Systems Approach (MOSA); MULTI-YEAR PROCUREMENT; PRODUCT SUPPORT, including sustainment, logistics and maintenance; RELIABILITY AND MAINTAINABILITY; RISK MANAGEMENT, including security, schedule, technical, and production risks; SMALL BUSINESS; INNOVATION RESEARCH (SBIR)/SMALL BUSINESS TECHNOLOGY TRANSFER (STTR) PROGRAM TECHNOLOGIES; Test Strategy / Assessment of Test Results; Transition Plan – within 2 years after MTA program start.

## Excerpt (verbatim)

> STATUTORY for Major systems. Regulatory for Non-major systems. The Acquisition Strategy includes STATUTORY and Regulatory information. Major changes to the plan reflected in the Acquisition Strategy require DA approval. The DA must review and approve the strategy when there has been a significant...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 1 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `e90027f2a024595928e6468e6c0f076741087ec8b2214bb54ab6eaae2b5eeda3` · note_captured: true



---

## Section 9: Requirement: ACQUISITION APPROACH (Part of Acquisition Strategy) (req.mta.acquisition-approach-part-of-acquisition-strategy)

# req.mta.acquisition-approach-part-of-acquisition-strategy — ACQUISITION APPROACH (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to major MTA systems only. NOTE: 'is_major_system' is not yet a declared field in schema/program-profile.schema.json — this predicate always resolves UNDETERMINED until the intake schema adds it.

## Plain language

ACQUISITION APPROACH (Part of Acquisition Strategy) is a statutory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`

## Verbatim note from AAFDID table row

> STATUTORY; Describe the top-level business and technical management approach in sufficient detail to allow the DA to assess (1) the viability of the approach; (2) the method of implementing laws and policies; and (3) program objectives. Provide a clear explanation of how the strategy is designed to be implemented within the available resources of time, funding, and management capacity. Discuss the tailoring that will address program requirements and constraints. Where appropriate, the strategy should consider the delivery of required capability in increments, each dependent on available, mature technology, and recognizing up front the need for future capability improvements.

## Excerpt (verbatim)

> STATUTORY; Describe the top-level business and technical management approach in sufficient detail to allow the DA to assess (1) the viability of the approach; (2) the method of implementing laws and policies; and (3) program objectives. Provide a clear explanation of how the strategy is designed ...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 2 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `43849195bbb38429f5d499469d144b0b99cf862b13a79395130b3760b93a20f7` · note_captured: true



---

## Section 10: Requirement: BENEFIT ANALYSIS AND DETERMINATION (Part of Acquisition Strategy) (req.mta.benefit-analysis-and-determination-part-of-acquisition-strat)

# req.mta.benefit-analysis-and-determination-part-of-acquisition-strat — BENEFIT ANALYSIS AND DETERMINATION (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to major MTA systems only. NOTE: 'is_major_system' is not yet a declared field in schema/program-profile.schema.json — this predicate always resolves UNDETERMINED until the intake schema adds it.

## Plain language

BENEFIT ANALYSIS AND DETERMINATION (Part of Acquisition Strategy) is a statutory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `15 U.S.C. § 644` — Title 15 U.S.C. § 644 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `15 U.S.C. § 632` — Title 15 U.S.C. § 632 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>
- Current: `15 U.S.C. § 657q` — Title 15 U.S.C. § 657q <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Applies to bundled acquisitions only. Includes MARKET RESEARCH to determine whether consolidation of the requirements is necessary and justified. 15 U.S.C. 632 defines a bundled contract as a contract that is entered into to meet requirements that are consolidated in a bundling of contract requirements. The term "bundling of contract requirements" means consolidating two or more procurement requirements for goods or services previously provided or performed under separate smaller contracts into a solicitation of offers for a single contract that is likely to be unsuitable for award to a small-business concern.

## Excerpt (verbatim)

> STATUTORY. Applies to bundled acquisitions only. Includes MARKET RESEARCH to determine whether consolidation of the requirements is necessary and justified. 15 U.S.C. 632 defines a bundled contract as a contract that is entered into to meet requirements that are consolidated in a bundling of cont...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 3 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `b13e772935e178d21a6d2e71af8ad2182a52f25b6e7eddfd5d3945a6b2557eed` · note_captured: true



---

## Section 11: Requirement: BUSINESS STRATEGY (Part of Acquisition Strategy) (req.mta.business-strategy-part-of-acquisition-strategy)

# req.mta.business-strategy-part-of-acquisition-strategy — BUSINESS STRATEGY (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to major MTA systems only. NOTE: 'is_major_system' is not yet a declared field in schema/program-profile.schema.json — this predicate always resolves UNDETERMINED until the intake schema adds it.

## Plain language

BUSINESS STRATEGY (Part of Acquisition Strategy) is a statutory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `10 U.S.C. § 4324` — Title 10 U.S.C. § 4324 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2337`

## Verbatim note from AAFDID table row

> STATUTORY. The business strategy will describe the rationale for the contracting approach and how competition will be maintained at the system and subsystem levels throughout the program life cycle; the strategy will detail how contract incentives will be employed to support Department goals.

## Excerpt (verbatim)

> STATUTORY. The business strategy will describe the rationale for the contracting approach and how competition will be maintained at the system and subsystem levels throughout the program life cycle; the strategy will detail how contract incentives will be employed to support Department goals.

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 4 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `8428ea39e011d7fecf11c8188b81f246c073af58f5734fdeb5d27696792a1780` · note_captured: true



---

## Section 12: Requirement: CONTRACTING STRATEGY (Part of Acquisition Strategy) (req.mta.contracting-strategy-part-of-acquisition-strategy)

# req.mta.contracting-strategy-part-of-acquisition-strategy — CONTRACTING STRATEGY (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to major MTA systems only. NOTE: 'is_major_system' is not yet a declared field in schema/program-profile.schema.json — this predicate always resolves UNDETERMINED until the intake schema adds it.

## Plain language

CONTRACTING STRATEGY (Part of Acquisition Strategy) is a statutory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `10 U.S.C. § 3453` — Title 10 U.S.C. § 3453 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2377`
- Current: `41 U.S.C. § 3306` — Title 41 U.S.C. § 3306 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Discuss (1) the planned contract type and how it relates to risk management; (2) whether risk management enables the use of fixed-price elements in subsequent contracts; (3) market research; and (4) small business participation. Include the following sub-elements: CONTRACT-TYPE DETERMINATION Termination Liability Estimate

## Excerpt (verbatim)

> STATUTORY. Discuss (1) the planned contract type and how it relates to risk management; (2) whether risk management enables the use of fixed-price elements in subsequent contracts; (3) market research; and (4) small business participation. Include the following sub-elements: CONTRACT-TYPE DETERMI...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 5 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `81df123da8c9f34eecabcaf58ca9cc906943e81dd7a86e1e2125361685c8bb55` · note_captured: true



---

## Section 13: Requirement: CONTRACT-TYPE DETERMINATION (Part of Acquisition Strategy) (req.mta.contract-type-determination-part-of-acquisition-strategy)

# req.mta.contract-type-determination-part-of-acquisition-strategy — CONTRACT-TYPE DETERMINATION (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to major MTA systems only. NOTE: 'is_major_system' is not yet a declared field in schema/program-profile.schema.json — this predicate always resolves UNDETERMINED until the intake schema adds it.

## Plain language

CONTRACT-TYPE DETERMINATION (Part of Acquisition Strategy) is a statutory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `P.L. 109-364 § 818` — Public Law 109-364 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `P.L. 112-239 § 811` — Public Law 112-239 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Satisfied when the DA approves the Acquisition Strategy with specified contract types

## Excerpt (verbatim)

> STATUTORY. Satisfied when the DA approves the Acquisition Strategy with specified contract types

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 6 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `142a7d9fca8722528aa02276f4bce6c6ebe1d1f6e80247eb7f4eb842a61fba50` · note_captured: true



---

## Section 14: Requirement: Industrial Base Capabilities Considerations (Part of Acquisition Strategy) (req.mta.industrial-base-capabilities-considerations-part-of-acquisit)

# req.mta.industrial-base-capabilities-considerations-part-of-acquisit — Industrial Base Capabilities Considerations (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to major MTA systems only. NOTE: 'is_major_system' is not yet a declared field in schema/program-profile.schema.json — this predicate always resolves UNDETERMINED until the intake schema adds it.

## Plain language

Industrial Base Capabilities Considerations (Part of Acquisition Strategy) is a mixed statutory/regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `DoDI 5000.60` — DoDI 5000.60 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Summarizes the results of the industrial base capabilities' analysis.

## Excerpt (verbatim)

> Regulatory. Summarizes the results of the industrial base capabilities' analysis.

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 7 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `2e974c41e22a28896d9c4cd80e082b3a8a13bdf5e5fc8fcf4372c22ba248340a` · note_captured: true



---

## Section 15: Requirement: INTELLECTUAL PROPERTY (IP) STRATEGY (Part of Acquisition Strategy) (req.mta.intellectual-property-ip-strategy-part-of-acquisition-strate)

# req.mta.intellectual-property-ip-strategy-part-of-acquisition-strate — INTELLECTUAL PROPERTY (IP) STRATEGY (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | Decision Authority (DA) |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

INTELLECTUAL PROPERTY (IP) STRATEGY (Part of Acquisition Strategy) is a mixed statutory/regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 3771-3775` — Title 10 U.S.C. § 3771 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2320`
- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `DoDI 5010.44` — DoDI 5010.44 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for Major systems and subsystems; Regulatory for Non-major systems. The IP Strategy must be updated as appropriate to support and account for evolving IP considerations associated with the award and administration of all contracts throughout the program life cycle. Becomes part of the Product Support Strategy (PSS) during Operations and Support (O&S).

## Excerpt (verbatim)

> STATUTORY for Major systems and subsystems; Regulatory for Non-major systems. The IP Strategy must be updated as appropriate to support and account for evolving IP considerations associated with the award and administration of all contracts throughout the program life cycle. Becomes part of the P...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 8 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `38c57caf1a59259d90e684118cdd67fc83a1ee2b8798bc5e1ba778265cb6483a` · note_captured: true



---

## Section 16: Requirement: International Involvement (Part of Acquisition Strategy) (req.mta.international-involvement-part-of-acquisition-strategy)

# req.mta.international-involvement-part-of-acquisition-strategy — International Involvement (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

International Involvement (Part of Acquisition Strategy) is a regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Satisfies the Statutory requirement to consider Cooperative Opportunities. IAW 5000.80 Not all programs are appropriate for the MTA pathway. Major systems intended to satisfy requirements that are critical to a major interagency requirement, are primarily focused on technology development, or have significant international partner involvement are discouraged from using the MTA pathway.

## Excerpt (verbatim)

> Regulatory. Satisfies the Statutory requirement to consider Cooperative Opportunities. IAW 5000.80 Not all programs are appropriate for the MTA pathway. Major systems intended to satisfy requirements that are critical to a major interagency requirement, are primarily focused on technology develop...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 9 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `787b49caaa96b0f234bd35f43e779d3b12474d3151fe565853bc3db0f81dbd92` · note_captured: true



---

## Section 17: Requirement: MARKET RESEARCH (Part of Acquisition Strategy) (req.mta.market-research-part-of-acquisition-strategy)

# req.mta.market-research-part-of-acquisition-strategy — MARKET RESEARCH (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to major MTA systems only. NOTE: 'is_major_system' is not yet a declared field in schema/program-profile.schema.json — this predicate always resolves UNDETERMINED until the intake schema adds it.

## Plain language

MARKET RESEARCH (Part of Acquisition Strategy) is a statutory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 3453` — Title 10 U.S.C. § 3453 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2377`
- Current: `41 U.S.C. § 3306` — Title 41 U.S.C. § 3306 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Conducted to reduce the duplication of existing technologies and products, and to understand potential materiel solutions, technology maturity, and potential sources, to assure maximum participation of small business concerns, and possible strategies to acquire them.

## Excerpt (verbatim)

> STATUTORY. Conducted to reduce the duplication of existing technologies and products, and to understand potential materiel solutions, technology maturity, and potential sources, to assure maximum participation of small business concerns, and possible strategies to acquire them.

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 10 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `669ce0a65c78b6772f6d4d0ae29fa821e291b7c6a9d5df9d5429d3fd3e1b7a06` · note_captured: true



---

## Section 18: Requirement: Modular Open System Approach (MOSA) (Part of Acquisition Strategy) (req.mta.modular-open-system-approach-mosa-part-of-acquisition-strate)

# req.mta.modular-open-system-approach-mosa-part-of-acquisition-strate — Modular Open System Approach (MOSA) (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to major MTA systems only. NOTE: 'is_major_system' is not yet a declared field in schema/program-profile.schema.json — this predicate always resolves UNDETERMINED until the intake schema adds it.

## Plain language

Modular Open System Approach (MOSA) (Part of Acquisition Strategy) is a regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `DoDI 5000.88` — DoDI 5000.88 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Describe how a MOSA will or will not be used to evolve system capability, improve interoperability, reduce cost or schedule, and refresh technology.

## Excerpt (verbatim)

> Regulatory. Describe how a MOSA will or will not be used to evolve system capability, improve interoperability, reduce cost or schedule, and refresh technology.

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 11 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `d858f32c9d34ec94d621257d7ab0cac0835d7359fdc0521341e8ffc8cee1b831` · note_captured: true



---

## Section 19: Requirement: MULTI-YEAR PROCURMENT (Part of Acquisition Strategy) (req.mta.multi-year-procurment-part-of-acquisition-strategy)

# req.mta.multi-year-procurment-part-of-acquisition-strategy — MULTI-YEAR PROCURMENT (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to major MTA systems only. NOTE: 'is_major_system' is not yet a declared field in schema/program-profile.schema.json — this predicate always resolves UNDETERMINED until the intake schema adds it.

## Plain language

MULTI-YEAR PROCURMENT (Part of Acquisition Strategy) is a statutory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 3501` — Title 10 U.S.C. § 3501 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2306b`
- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. When appropriate, include a summary discussion of multi-year procurement (further discussed in DoDI 5000.73).

## Excerpt (verbatim)

> STATUTORY. When appropriate, include a summary discussion of multi-year procurement (further discussed in DoDI 5000.73).

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 12 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `72f5a8e0e2cde881b06ef4aa2f8e4b458dc72a43179854bd8ad6637360e51c47` · note_captured: true



---

## Section 20: Requirement: PRODUCT SUPPORT, including sustainment, logistics, and maintenance (Part of Acquisition Strategy) (req.mta.product-support-including-sustainment-logistics-and-maintena)

# req.mta.product-support-including-sustainment-logistics-and-maintena — PRODUCT SUPPORT, including sustainment, logistics, and maintenance (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to major MTA systems only. NOTE: 'is_major_system' is not yet a declared field in schema/program-profile.schema.json — this predicate always resolves UNDETERMINED until the intake schema adds it.

## Plain language

PRODUCT SUPPORT, including sustainment, logistics, and maintenance (Part of Acquisition Strategy) is a mixed statutory/regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 2464` — Title 10 U.S.C. § 2464 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `10 U.S.C. § 2466` — Title 10 U.S.C. § 2466 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `DoDI 5000.91` — DoDI 5000.91 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. For Major systems. Content requirements of an Acquisition Strategy will ensure that each strategy will consider requirements related to product support, logistics, maintenance, and sustainment IAW 10 U.S.C. 2464 and 2466. REGULATORY. DoD 5000.91: General Statement Up Front: Establishes policy, assigns responsibilities, and prescribes procedures for product support management to establish product support factors early in the requirements development and acquisition process to achieve effective and efficient weapon system capability and life cycle management. Prescribes procedures for program managers (PMs), product support managers (PSMs), and life cycle logisticians (LCLs) to implement the adaptive acquisition framework (AAF) tenets to: Emphasize sustainment. Make data driven decisions. Tailor product support

## Excerpt (verbatim)

> STATUTORY. For Major systems. Content requirements of an Acquisition Strategy will ensure that each strategy will consider requirements related to product support, logistics, maintenance, and sustainment IAW 10 U.S.C. 2464 and 2466. REGULATORY. DoD 5000.91: General Statement Up Front: Establishes...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 13 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `1b9677af73dbe05a2983b0ff4f0511ce51a6f892e92bc491f6119937bd284721` · note_captured: true



---

## Section 21: Requirement: RELIABILITY AND MAINTAINABILITY (Part of Acquisition Strategy) (req.mta.reliability-and-maintainability-part-of-acquisition-strategy)

# req.mta.reliability-and-maintainability-part-of-acquisition-strategy — RELIABILITY AND MAINTAINABILITY (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

RELIABILITY AND MAINTAINABILITY (Part of Acquisition Strategy) is a mixed statutory/regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 4328` — Title 10 U.S.C. § 4328 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2443`
- Current: `DoDI 5000.88` — DoDI 5000.88 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. For Major systems, the PM must, as part of the ACQUISITION STRATEGY: Include measurable requirements for engineering activities and design specifications for R&M; otherwise justify in writing the determination to exclude engineering activities and design specifications for reliability or maintainability. Indicate if sustainment factors, including R&M, are included in the process for source selection; Describe incentive fees and penalties (as appropriate) to incentivize achievement of design specification requirements for R&M. The DA will notify the congressional defense committees upon entering into an EMD or Production contract that includes incentive fees or penalties. DoDI 5000.88, Section 3.b.1 For all defense acquisition programs, the LSE (lead systems engineer), working for the PM, will integrate R&M engineering as an integral part of the overall engineering process and the digital representation of the system being developed.

## Excerpt (verbatim)

> STATUTORY. For Major systems, the PM must, as part of the ACQUISITION STRATEGY: Include measurable requirements for engineering activities and design specifications for R&M; otherwise justify in writing the determination to exclude engineering activities and design specifications for reliability ...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 14 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `20262fc92033738a7b1d3a13d29f25d64c5ddcf19e1c088770230fd37f2efeba` · note_captured: true



---

## Section 22: Requirement: RISK MANAGEMENT (Part of Acquisition Strategy) (req.mta.risk-management-part-of-acquisition-strategy)

# req.mta.risk-management-part-of-acquisition-strategy — RISK MANAGEMENT (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to major MTA systems only. NOTE: 'is_major_system' is not yet a declared field in schema/program-profile.schema.json — this predicate always resolves UNDETERMINED until the intake schema adds it.

## Plain language

RISK MANAGEMENT (Part of Acquisition Strategy) is a mixed statutory/regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 4211` — Title 10 U.S.C. § 4211 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431a`
  - Legacy (renumbered): `10 U.S.C. § 2440`
- Current: `10 U.S.C. § 4212` — Title 10 U.S.C. § 4212 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2431b`
- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. Include a comprehensive approach to risk management and mitigation for security, schedule, technical, and production risks. REGULATORY. DoDI 5000.80 Section 2.6. DOD AND OSD COMPONENT HEADS WITH MTA PROGRAMS. The DoD and OSD Component heads with MTA programs oversee their MTA programs through their component acquisition executives (CAEs) and program managers (PMs).

## Excerpt (verbatim)

> STATUTORY. Include a comprehensive approach to risk management and mitigation for security, schedule, technical, and production risks. REGULATORY. DoDI 5000.80 Section 2.6. DOD AND OSD COMPONENT HEADS WITH MTA PROGRAMS. The DoD and OSD Component heads with MTA programs oversee their MTA programs ...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 15 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `d7594fe8a11c3dd40e966202a2986f1bb9d89eb6da35b52a77270e77f9042b69` · note_captured: true



---

## Section 23: Requirement: Test Strategy/Assessment of Test results (Part of Acquisition Strategy) (req.mta.test-strategy-assessment-of-test-results-part-of-acquisition)

# req.mta.test-strategy-assessment-of-test-results-part-of-acquisition — Test Strategy/Assessment of Test results (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

Test Strategy/Assessment of Test results (Part of Acquisition Strategy) is a regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>
- Current: `DoDI 5000.89` — DoDI 5000.89 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. DoD Components will develop a process for demonstrating performance and evaluating for current operational purposes the proposed products and technologies. This process will result in a test strategy or an assessment of test results documenting the evaluation of the demonstrated operational performance, to include validation of required cybersecurity and interoperability as applicable. The operational demonstration assessment will support the initial production decision by the DA. Programs on the DOT&E oversight list will follow applicable procedures.

## Excerpt (verbatim)

> Regulatory. DoD Components will develop a process for demonstrating performance and evaluating for current operational purposes the proposed products and technologies. This process will result in a test strategy or an assessment of test results documenting the evaluation of the demonstrated opera...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 16 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `e7046bb8dbb5593291029ecef0e5683e17546ac52c4eb1f250c92691e6d408b9` · note_captured: true



---

## Section 24: Requirement: Transition Plan (Part of Acquisition Strategy) (req.mta.transition-plan-part-of-acquisition-strategy)

# req.mta.transition-plan-part-of-acquisition-strategy — Transition Plan (Part of Acquisition Strategy)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

Transition Plan (Part of Acquisition Strategy) is a regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. For each MTA program, DoD Components will develop a process for transitioning successful prototypes to new or existing acquisition programs for production, fielding, and operations and sustainment under the rapid fielding pathway or other acquisition pathway. This process will result in a transition plan, included in the acquisition strategy, which provides a timeline for completion within 2 years of all necessary documentation required for transition, as determined by the DA, after MTA program start. This applies to both major and non-major programs. MTA Transition Plan Template

## Excerpt (verbatim)

> Regulatory. For each MTA program, DoD Components will develop a process for transitioning successful prototypes to new or existing acquisition programs for production, fielding, and operations and sustainment under the rapid fielding pathway or other acquisition pathway. This process will result ...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 17 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `7187d0cb947652ba95c49311c0df9851078220e174f81e7d405fc18e1a7f863a` · note_captured: true



---

## Section 25: Requirement: CLINGER-COHEN ACT (CCA) COMPLIANCE (req.mta.clinger-cohen-act-cca-compliance)

# req.mta.clinger-cohen-act-cca-compliance — CLINGER-COHEN ACT (CCA) COMPLIANCE

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA and Component CIO or designee |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

CLINGER-COHEN ACT (CCA) COMPLIANCE is a mixed statutory/regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `DoDI 5000.82` — DoDI 5000.82 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `P.L. 106-398 § 811` — Public Law 106-398 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for all programs that acquire information technology (IT); Regulatory for other programs. See DoDI 5000.82 for amplifying regulatory guidance. A summary of required actions is in the CCA Compliance Table. The PM will report CCA compliance to the DA and the Component CIO or designee. For IT programs employing an incremental development model, the program manager will report CCA compliance at each Limited Deployment Decision Point.

## Excerpt (verbatim)

> STATUTORY for all programs that acquire information technology (IT); Regulatory for other programs. See DoDI 5000.82 for amplifying regulatory guidance. A summary of required actions is in the CCA Compliance Table. The PM will report CCA compliance to the DA and the Component CIO or designee. For...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 18 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `15a5e9c46dce384dcc6828de2a799a3eae282a4fd686657b7cc5a53aa1f6d9c6` · note_captured: true



---

## Section 26: Requirement: CYBERSECURITY STRATEGY (req.mta.cybersecurity-strategy)

# req.mta.cybersecurity-strategy — CYBERSECURITY STRATEGY

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | Component CIO |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

CYBERSECURITY STRATEGY is a mixed statutory/regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `40 U.S.C. § 1131` — Title 40 U.S.C. § 1131 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 8500.01` — DoDI 8500.01 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.82` — DoDI 5000.82 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `P.L. 106-398 § 811` — Public Law 106-398 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for mission critical and mission essential information technology programs and regulatory for all programs requiring an Authority to Operate (ATO). The Cybersecurity Strategy can serve as the System Security Plan during the Risk Management Framework process. See DoDI 8510.01 and DoDI 5000.82. The CYBERSECURITY STRATEGY is a stand-alone appendix to the Program Protection Plan (PPP). The CYBERSECURITY STRATEGY will be updated prior to receiving an ATO. The Component CIO is the approval authority.

## Excerpt (verbatim)

> STATUTORY for mission critical and mission essential information technology programs and regulatory for all programs requiring an Authority to Operate (ATO). The Cybersecurity Strategy can serve as the System Security Plan during the Risk Management Framework process. See DoDI 8510.01 and DoDI 50...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 19 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `985c6a77d2f20033f1bb80725ddda3f5df72dd829f0214d374da385a79b8b1d4` · note_captured: true



---

## Section 27: Requirement: DoD Component Cost Estimate (req.mta.dod-component-cost-estimate)

# req.mta.dod-component-cost-estimate — DoD Component Cost Estimate

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DoD Component |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

DoD Component Cost Estimate is a regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. See the direction in DoDI 5000.80 and DoDI 5000.73. The DoD Component will determine the cost estimating requirements for Major systems and below.

## Excerpt (verbatim)

> Regulatory. See the direction in DoDI 5000.80 and DoDI 5000.73. The DoD Component will determine the cost estimating requirements for Major systems and below.

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 20 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `2845155345ef36a2a20a4680b4ff79e2af5a5d0cdc62f06e187e6589cdf99a27` · note_captured: true



---

## Section 28: Requirement: Exit Criteria (req.mta.exit-criteria)

# req.mta.exit-criteria — Exit Criteria

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

Exit Criteria is a regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `This table` — This table <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Exit criteria are specific events and accomplishments that must be achieved before a program can proceed; documented in the ADM.

## Excerpt (verbatim)

> Regulatory. Exit criteria are specific events and accomplishments that must be achieved before a program can proceed; documented in the ADM.

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 21 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `f477bf58559f38d2de1f87bd02171b3531aa66879d4685a47a9a0ca44efd46eb` · note_captured: true



---

## Section 29: Requirement: FREQUENCY ALLOCATION APPLICATION (DD FORM 1494) (req.mta.frequency-allocation-application-dd-form-1494)

# req.mta.frequency-allocation-application-dd-form-1494 — FREQUENCY ALLOCATION APPLICATION (DD FORM 1494)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | National Telecommunications and Information Administration (NTIA) |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

FREQUENCY ALLOCATION APPLICATION (DD FORM 1494) is a statutory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `47 U.S.C. § 305` — Title 47 U.S.C. § 305 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `P.L. 102-538 § 104` — Public Law 102-538 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for all systems/equipment that use the electromagnetic spectrum while operating in the United States and its possessions. The DD Form 1494, Application for Equipment Frequency https://www.esd.whs.mil/Directives/forms/dd1000_1499/ Allocation, is available from The Title 47 STATUTORY requirement is satisfied when the NTIA has authorized national spectrum certification(s) for the program at Stage 1, 2, 3 or 4, as applicable, in response to submitted DD Form(s) 1494 by the program manager.

## Excerpt (verbatim)

> STATUTORY for all systems/equipment that use the electromagnetic spectrum while operating in the United States and its possessions. The DD Form 1494, Application for Equipment Frequency https://www.esd.whs.mil/Directives/forms/dd1000_1499/ Allocation, is available from The Title 47 STATUTORY requ...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 22 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `6f6c267d1faf4a6c9bdbcd9c99bff00991ca7a6a545295b4579986e9c226e7ca` · note_captured: true



---

## Section 30: Requirement: Full Funding Certification Memorandum (req.mta.full-funding-certification-memorandum)

# req.mta.full-funding-certification-memorandum — Full Funding Certification Memorandum

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

Full Funding Certification Memorandum is a regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. See DoDI 5000.73 for details, including coordination requirements.

## Excerpt (verbatim)

> Regulatory. See DoDI 5000.73 for details, including coordination requirements.

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 23 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `3c5f367beb7142b3ba02193fa2f1ed1b3b151de701ce8f13634d516a70208584` · note_captured: true



---

## Section 31: Requirement: Independent Cost Estimate (ICE) (req.mta.independent-cost-estimate-ice)

# req.mta.independent-cost-estimate-ice — Independent Cost Estimate (ICE)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DCAPE |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

Independent Cost Estimate (ICE) is a mixed statutory/regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 4323` — Title 10 U.S.C. § 4323 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2441`
- Current: `DoDI 5000.73` — DoDI 5000.73 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. DoDI 5000.73 provides detailed instructions. (1) Rapid Prototyping Programs. CAPE will conduct an estimate of life-cycle costs for programs likely to exceed acquisition category (ACAT) I threshold pursued using the MTA rapid prototyping pathway. CAPE may, in its discretion, delegate the authority for the conduct of the cost estimate to the SCA. Estimates for rapid prototyping programs that do not exceed the ACAT I threshold must be conducted in accordance with guidance issued by the relevant SCA. (2) Rapid Fielding Programs. CAPE will conduct an estimate of life-cycle costs for programs likely to exceed ACAT I or II thresholds pursued using the MTA rapid fielding pathway. CAPE may, in its discretion, delegate the authority for the conduct of the cost estimate to the SCA. DoD Components must conduct life-cycle cost estimates for rapid fielding programs that do not exceed the ACAT II threshold in accordance with guidance issued by the relevant SCA.

## Excerpt (verbatim)

> Regulatory. DoDI 5000.73 provides detailed instructions. (1) Rapid Prototyping Programs. CAPE will conduct an estimate of life-cycle costs for programs likely to exceed acquisition category (ACAT) I threshold pursued using the MTA rapid prototyping pathway. CAPE may, in its discretion, delegate t...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 24 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `9faae098b725e8387b6b49e07962483527125ddfaf28ab7adf2bcd8c61513d85` · note_captured: true



---

## Section 32: Requirement: Information Support Plan (ISP) (req.mta.information-support-plan-isp)

# req.mta.information-support-plan-isp — Information Support Plan (ISP)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DoD Component or as delegated |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

Information Support Plan (ISP) is a regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `DoDI 8330.01` — DoDI 8330.01 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 8320.02` — DoDI 8320.02 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>
- Current: `DoDI 8410.03` — DoDI 8410.03 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Applicable to all IT, including NSS. An updated ISP of record may be required during O&S. Enter data on-line at https://gtg.csd.disa.mil/ (requires an account and login with CAC).

## Excerpt (verbatim)

> Regulatory. Applicable to all IT, including NSS. An updated ISP of record may be required during O&S. Enter data on-line at https://gtg.csd.disa.mil/ (requires an account and login with CAC).

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 25 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `c95c32529da6690116c07456533bd2a2815ef2c26a1397b6eb93aabfdbf9a214` · note_captured: true



---

## Section 33: Requirement: Information Technology and National Security System Interoperability Certification (req.mta.information-technology-and-national-security-system-interope)

# req.mta.information-technology-and-national-security-system-interope — Information Technology and National Security System Interoperability Certification

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | JITC or DoD Component |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

Information Technology and National Security System Interoperability Certification is a regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>
- Current: `DoDI 8330.01` — DoDI 8330.01 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. Applicable to all IT, including NSS. Testing completed before or during OT&E. The Joint Interoperability Test Command (JITC) certifies interoperability of IT with joint, multinational, and/or interagency interoperability requirements. DoD Components certify all other IT. Certification must occur prior to deployment.

## Excerpt (verbatim)

> Regulatory. Applicable to all IT, including NSS. Testing completed before or during OT&E. The Joint Interoperability Test Command (JITC) certifies interoperability of IT with joint, multinational, and/or interagency interoperability requirements. DoD Components certify all other IT. Certification...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 26 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `783b7a3d78a5f51883095448a2efea8e3445e681dfa7856ae0a3e397b11a7a00` · note_captured: true



---

## Section 34: Requirement: LIFECYCLE SUSTAINMENT PLAN (LCSP)/PRODUCT SUPPORT STRATEGY (PSS) (req.mta.lifecycle-sustainment-plan-lcsp-product-support-strategy-pss)

# req.mta.lifecycle-sustainment-plan-lcsp-product-support-strategy-pss — LIFECYCLE SUSTAINMENT PLAN (LCSP)/PRODUCT SUPPORT STRATEGY (PSS)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | mixed |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | CAE or designee |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

LIFECYCLE SUSTAINMENT PLAN (LCSP)/PRODUCT SUPPORT STRATEGY (PSS) is a mixed statutory/regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 4324` — Title 10 U.S.C. § 4324 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2337`
- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>
- Current: `DoDI 5000.91` — DoDI 5000.91 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY for “covered systems” before a decision to enter into system development and demonstration. The LCSP/PSS satisfies the statutory requirements of Section 4324 of Title 10 U.S.C. See DoDI 5000.91 for details about the LCSP/PSS . The PSM will support the PM in developing and implementing the LCSP/PSS (or a tailored LCSP for non-covered systems). The LCSP/PSS has required annexes that are reflective of the program's latest planned and completed activities tied to a program's life-cycle sustainment that correlate with statute. The following requirements will be satisfied in the LCSP/PSS: PRODUCT SUPPORT BUSINESS CASE ANALYSIS—The BCA and the cost-benefit analyses (CBA) satisfies statutory requirement to conduct appropriate cost, risk, and trades analyses to validate the product support strategy. CORE LOGISTICS DETERMINATION IP STRATEGY—prepared for the acquisition strategy. PRESERVATION AND STORAGE OF UNIQUE TOOLING PLAN PROGRAMMATIC, ENVIRONMENT, SAFETY, AND OCCUPATIONAL HEALTH (ESOH) (PESHE) REPLACED SYSTEM SUSTAINMENT PLAN SOFTWARE PRODUCT SUPPORT STRATEGY System Disposal Plan

## Excerpt (verbatim)

> STATUTORY for “covered systems” before a decision to enter into system development and demonstration. The LCSP/PSS satisfies the statutory requirements of Section 4324 of Title 10 U.S.C. See DoDI 5000.91 for details about the LCSP/PSS . The PSM will support the PM in developing and implementing t...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 27 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `84569528a33d48076487477f0d5216a84cf80c45e632bcfb54947b97e9f3a2a1` · note_captured: true



---

## Section 35: Requirement: PESHE AND NEPA/E.O. 12114 COMPLIANCE SCHEDULE (Part of LCSP/PSS) (req.mta.peshe-and-nepa-e-o-12114-compliance-schedule-part-of-lcsp-ps)

# req.mta.peshe-and-nepa-e-o-12114-compliance-schedule-part-of-lcsp-ps — PESHE AND NEPA/E.O. 12114 COMPLIANCE SCHEDULE (Part of LCSP/PSS)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | DA or designee |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

PESHE AND NEPA/E.O. 12114 COMPLIANCE SCHEDULE (Part of LCSP/PSS) is a statutory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `42 U.S.C. § 4321-4347` — Title 42 U.S.C. § 4321 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

> STATUTORY. The Programmatic Environment, Safety, and Occupational Health Evaluation (PESHE) and National Environmental Policy Act (NEPA) / Executive Order (E.O.) 12114 Compliance Schedule is approved by the DA or designee. Related design considerations must be included in the SEP; related operations or sustainment considerations will be included in the PSS.

## Excerpt (verbatim)

> STATUTORY. The Programmatic Environment, Safety, and Occupational Health Evaluation (PESHE) and National Environmental Policy Act (NEPA) / Executive Order (E.O.) 12114 Compliance Schedule is approved by the DA or designee. Related design considerations must be included in the SEP; related operati...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 28 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `3a6198879b89a01083b490bb04357ca9d5a48cba157c6d22adac182f0ca6f602` · note_captured: true



---

## Section 36: Requirement: Program Protection Plan (PPP) (req.mta.program-protection-plan-ppp)

# req.mta.program-protection-plan-ppp — Program Protection Plan (PPP)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | CAE or designee |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

Program Protection Plan (PPP) is a regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `DoDI 5200.39` — DoDI 5200.39 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
- Current: `DoDI 5200.44` — DoDI 5200.44 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. If applicable, after the Full Rate Production or Full Deployment decision, the PPP will transition to the PM responsible for system sustainment and disposal. The PPP includes appropriate appendixes or links to required information. The official designated by the DoD Component head will be the approval authority.

## Excerpt (verbatim)

> Regulatory. If applicable, after the Full Rate Production or Full Deployment decision, the PPP will transition to the PM responsible for system sustainment and disposal. The PPP includes appropriate appendixes or links to required information. The official designated by the DoD Component head wil...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 29 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `2812176698877455e43403b80ddbf7ce65fd5b7f21bfe966b8a5114286027561` · note_captured: true



---

## Section 37: Requirement: Request for Proposal (RFP) (req.mta.request-for-proposal-rfp)

# req.mta.request-for-proposal-rfp — Request for Proposal (RFP)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA is release authority |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

Request for Proposal (RFP) is a regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `Federal Acquisition Regulation (FAR) Subpart 15.203` — Federal Acquisition Regulation (FAR) Subpart 15.203 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

> Regulatory. RFPs are issued as necessary; they include specifications, deliverable lists, and statement of work. See also Defense Federal Acquisition Regulation Supplement (DFARS) subpart 201.170 and Class Deviation 2019-O00010, dated August 20, 2019, for peer review requirements. For acquisitions where government property will be provided to a contractor for the performance of a contract, a business case analysis must be performed, demonstrating it is in the government's best interest to provide government property, otherwise the contract could not be performed. In addition, the solicitation and ensuing contract must have the appropriate government property clause and mandatory clauses incorporated. SOURCE: FAR 45.102.b and DFARS 245.103-70.

## Excerpt (verbatim)

> Regulatory. RFPs are issued as necessary; they include specifications, deliverable lists, and statement of work. See also Defense Federal Acquisition Regulation Supplement (DFARS) subpart 201.170 and Class Deviation 2019-O00010, dated August 20, 2019, for peer review requirements. For acquisition...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 30 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `504adf1b318742e9da1337eb55411053e444b1691eb03a7024a261404db189b6` · note_captured: true



---

## Section 38: Requirement: Sustainment Review (SR) (req.mta.sustainment-review-sr)

# req.mta.sustainment-review-sr — Sustainment Review (SR)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | statutory |
| Tailorable | False |
| Waiver authority | unstated |
| Approver | CAE |
| Recipients | unstated |

**Applicability (prose):** Applies to major MTA systems only. NOTE: 'is_major_system' is not yet a declared field in schema/program-profile.schema.json — this predicate always resolves UNDETERMINED until the intake schema adds it.

## Plain language

Sustainment Review (SR) is a statutory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `10 U.S.C. § 4323` — Title 10 U.S.C. § 4323 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>
  - Legacy (renumbered): `10 U.S.C. § 2441`

## Verbatim note from AAFDID table row

> SRs begin 5 years after initial operational capability and repeat every 5 years thereafter. Statute only requires sustainment reviews for an MTA program that meets or breaches the MDAP dollar threshold. Submitted to Congress by 30-Sep of the fiscal year conducted.

## Excerpt (verbatim)

> SRs begin 5 years after initial operational capability and repeat every 5 years thereafter. Statute only requires sustainment reviews for an MTA program that meets or breaches the MDAP dollar threshold. Submitted to Congress by 30-Sep of the fiscal year conducted.

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 31 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `af200c68c9c6b4a788031843776d550bb1d2111004feffd32f1430a9626704c8` · note_captured: true



---

## Section 39: Requirement: Systems Engineering Plan (SEP) (req.mta.systems-engineering-plan-sep)

# req.mta.systems-engineering-plan-sep — Systems Engineering Plan (SEP)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | (recurring / unconditional) |
| Authority | regulatory |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA or designee |
| Recipients | unstated |

**Applicability (prose):** Applies to both major and non-major MTA systems.

## Plain language

Systems Engineering Plan (SEP) is a regulatory information/document requirement under the Middle Tier of Acquisition (MTA) pathway.

## Sources

- Current: `DoDI 5000.88` — DoDI 5000.88 <https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Systems Engineering Plan (SEP)

---

Provenance: [https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements](https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements) · table "MTA — Statutory/Regulatory Requirements"
· row 32 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `e98e53eeee2291f7304998c87e5abdfe75b9684a4c2d8a725f5bbce7c9a90424` · note_captured: false



---

## Section 40: Requirement: Acquisition Strategy, to include – security, schedule, technical, and production risks; a test strategy or an assessment of test results with validation of required cybersecurity and interoperability as 4 applicable ; and a transition plan... (req.mta.acquisition-strategy-to-include-security-schedule-technical-)

# req.mta.acquisition-strategy-to-include-security-schedule-technical- — Acquisition Strategy, to include – security, schedule, technical, and production risks; a test strategy or an assessment of test results with validation of required cybersecurity and interoperability as 4 applicable ; and a transition plan...

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | mta.program_entrance |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | OSD |

**Applicability (prose):** Submission to OSD required for: major, exceeds_mdap. Due: At MTA Program Entrance.

## Plain language

Acquisition Strategy, to include – security, schedule, technical, and production risks; a test strategy or an assessment of test results with validation of required cybersecurity and interoperability as 4 applicable ; and a transition plan is an information/document requirement under the Middle Tier of Acquisition (MTA) pathway (OSD submission deliverable, due At MTA Program Entrance).

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Acquisition Strategy, to include – security, schedule, technical, and production risks; a test strategy or an assessment of test results with validation of required cybersecurity and interoperability as 4 applicable ; and a transition plan...

---

Provenance: [https://www.waru.edu/aafdid/MTA-Program-Information-Requirements](https://www.waru.edu/aafdid/MTA-Program-Information-Requirements) · table "MTA — Submission Deliverables and Timelines to OSD"
· row 0 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `112c62767beb21e90a877095951ccbcfc2358f08b238cbdf4ee2ab1a1f0da75f` · note_captured: true



---

## Section 41: Requirement: ADM signed by the DA (req.mta.adm-signed-by-the-da)

# req.mta.adm-signed-by-the-da — ADM signed by the DA

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | mta.program_entrance |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | OSD |

**Applicability (prose):** Submission to OSD required for: major, non_major, exceeds_mdap. Due: At MTA Program Entrance.

## Plain language

ADM signed by the DA is an information/document requirement under the Middle Tier of Acquisition (MTA) pathway (OSD submission deliverable, due At MTA Program Entrance).

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> ADM signed by the DA

---

Provenance: [https://www.waru.edu/aafdid/MTA-Program-Information-Requirements](https://www.waru.edu/aafdid/MTA-Program-Information-Requirements) · table "MTA — Submission Deliverables and Timelines to OSD"
· row 1 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `5d530b1587a100407c1083ec42c1031fbf1100349bd6bb9ceed72695baacc745` · note_captured: true



---

## Section 42: Requirement: Approved Requirement (req.mta.approved-requirement)

# req.mta.approved-requirement — Approved Requirement

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | mta.program_entrance |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | OSD |

**Applicability (prose):** Submission to OSD required for: major, exceeds_mdap. Due: At MTA Program Entrance.

## Plain language

Approved Requirement is an information/document requirement under the Middle Tier of Acquisition (MTA) pathway (OSD submission deliverable, due At MTA Program Entrance).

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Approved Requirement

---

Provenance: [https://www.waru.edu/aafdid/MTA-Program-Information-Requirements](https://www.waru.edu/aafdid/MTA-Program-Information-Requirements) · table "MTA — Submission Deliverables and Timelines to OSD"
· row 2 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `84c72bbdaa6427dff725f6d813c46f99307f2eeeb8e1f18a59baf0fa3e666d21` · note_captured: true



---

## Section 43: Requirement: Cost Estimate (req.mta.cost-estimate)

# req.mta.cost-estimate — Cost Estimate

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | mta.program_entrance |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | OSD |

**Applicability (prose):** Submission to OSD required for: major, exceeds_mdap. Due: At MTA Program Entrance.

## Plain language

Cost Estimate is an information/document requirement under the Middle Tier of Acquisition (MTA) pathway (OSD submission deliverable, due At MTA Program Entrance).

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Cost Estimate

---

Provenance: [https://www.waru.edu/aafdid/MTA-Program-Information-Requirements](https://www.waru.edu/aafdid/MTA-Program-Information-Requirements) · table "MTA — Submission Deliverables and Timelines to OSD"
· row 3 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `0b83bdc5461bdbf6381857c751cb9e3d89f7b230d5dcfd060bf31254c349faba` · note_captured: true



---

## Section 44: Requirement: Initial PID Entry (req.mta.initial-pid-entry)

# req.mta.initial-pid-entry — Initial PID Entry

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | mta.program_entrance |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | OSD |

**Applicability (prose):** Submission to OSD required for: major, non_major, exceeds_mdap. Due: At MTA Program Entrance.

## Plain language

Initial PID Entry is an information/document requirement under the Middle Tier of Acquisition (MTA) pathway (OSD submission deliverable, due At MTA Program Entrance).

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Initial PID Entry

---

Provenance: [https://www.waru.edu/aafdid/MTA-Program-Information-Requirements](https://www.waru.edu/aafdid/MTA-Program-Information-Requirements) · table "MTA — Submission Deliverables and Timelines to OSD"
· row 4 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `89e6bad4a1a5f7e57417fc4b8dfad420239e5923140626cedee26a3fc0a9aa16` · note_captured: true



---

## Section 45: Requirement: Lifecycle Sustainment Plan (req.mta.lifecycle-sustainment-plan)

# req.mta.lifecycle-sustainment-plan — Lifecycle Sustainment Plan

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | mta.program_entrance |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | OSD |

**Applicability (prose):** Submission to OSD required for: major, exceeds_mdap. Due: At MTA Program Entrance.

## Plain language

Lifecycle Sustainment Plan is an information/document requirement under the Middle Tier of Acquisition (MTA) pathway (OSD submission deliverable, due At MTA Program Entrance).

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Lifecycle Sustainment Plan

---

Provenance: [https://www.waru.edu/aafdid/MTA-Program-Information-Requirements](https://www.waru.edu/aafdid/MTA-Program-Information-Requirements) · table "MTA — Submission Deliverables and Timelines to OSD"
· row 5 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `35d8b1f72eac3c3ea3fbabc174eafe8bba3c66fd444957853dd5c1943eab05b1` · note_captured: true



---

## Section 46: Requirement: Written decision by USD(A&S) (req.mta.written-decision-by-usd-a-s)

# req.mta.written-decision-by-usd-a-s — Written decision by USD(A&S)

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | mta.program_entrance |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | OSD |

**Applicability (prose):** Submission to OSD required for: exceeds_mdap. Due: At MTA Program Entrance.

## Plain language

Written decision by USD(A&S) is an information/document requirement under the Middle Tier of Acquisition (MTA) pathway (OSD submission deliverable, due At MTA Program Entrance).

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Written decision by USD(A&S)

---

Provenance: [https://www.waru.edu/aafdid/MTA-Program-Information-Requirements](https://www.waru.edu/aafdid/MTA-Program-Information-Requirements) · table "MTA — Submission Deliverables and Timelines to OSD"
· row 6 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `70adadb8ffcd92092f4461360aa2b1bfcd9aa7a211966d65708c75c8fbae5fd4` · note_captured: true



---

## Section 47: Requirement: Updated PID Entry (req.mta.updated-pid-entry)

# req.mta.updated-pid-entry — Updated PID Entry

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | mta.program_execution |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | OSD |

**Applicability (prose):** Submission to OSD required for: major, non_major, exceeds_mdap. Due: Throughout MTA Program Execution.

## Plain language

Updated PID Entry is an information/document requirement under the Middle Tier of Acquisition (MTA) pathway (OSD submission deliverable, due Throughout MTA Program Execution).

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Updated PID Entry

---

Provenance: [https://www.waru.edu/aafdid/MTA-Program-Information-Requirements](https://www.waru.edu/aafdid/MTA-Program-Information-Requirements) · table "MTA — Submission Deliverables and Timelines to OSD"
· row 7 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `43cf64eedf26ce3282d0d4591bec755a37d01e79565f00f5c207ac7635ebdacc` · note_captured: true



---

## Section 48: Requirement: An assessment of test results (req.mta.an-assessment-of-test-results)

# req.mta.an-assessment-of-test-results — An assessment of test results

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | mta.program_exit |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | OSD |

**Applicability (prose):** Submission to OSD required for: major, non_major, exceeds_mdap. Due: At MTA Program Exit.

## Plain language

An assessment of test results is an information/document requirement under the Middle Tier of Acquisition (MTA) pathway (OSD submission deliverable, due At MTA Program Exit).

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> An assessment of test results

---

Provenance: [https://www.waru.edu/aafdid/MTA-Program-Information-Requirements](https://www.waru.edu/aafdid/MTA-Program-Information-Requirements) · table "MTA — Submission Deliverables and Timelines to OSD"
· row 8 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `6f93359bfc5f7f3b9c65a2a56b4d25576dc276f96fc2efc2cb9c9ef5432cf2c1` · note_captured: true



---

## Section 49: Requirement: Final PID capturing updated entries, to include the outcome, sustainment, and final budget of the MTA program (req.mta.final-pid-capturing-updated-entries-to-include-the-outcome-s)

# req.mta.final-pid-capturing-updated-entries-to-include-the-outcome-s — Final PID capturing updated entries, to include the outcome, sustainment, and final budget of the MTA program

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | mta.program_exit |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | unstated |
| Recipients | OSD |

**Applicability (prose):** Submission to OSD required for: major, non_major, exceeds_mdap. Due: At MTA Program Exit.

## Plain language

Final PID capturing updated entries, to include the outcome, sustainment, and final budget of the MTA program is an information/document requirement under the Middle Tier of Acquisition (MTA) pathway (OSD submission deliverable, due At MTA Program Exit).

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Final PID capturing updated entries, to include the outcome, sustainment, and final budget of the MTA program

---

Provenance: [https://www.waru.edu/aafdid/MTA-Program-Information-Requirements](https://www.waru.edu/aafdid/MTA-Program-Information-Requirements) · table "MTA — Submission Deliverables and Timelines to OSD"
· row 9 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `488022bf68e7bf257bba5e07bfd5ed6137f8fe29df253d60ec8ac3b62547d5ec` · note_captured: true



---

## Section 50: Requirement: Outcome determination ADM signed by the DA (req.mta.outcome-determination-adm-signed-by-the-da)

# req.mta.outcome-determination-adm-signed-by-the-da — Outcome determination ADM signed by the DA

| Field | Value |
| --- | --- |
| Pathways | mta |
| Events | mta.program_exit |
| Authority | unspecified |
| Tailorable | unstated |
| Waiver authority | unstated |
| Approver | DA |
| Recipients | OSD |

**Applicability (prose):** Submission to OSD required for: major, non_major, exceeds_mdap. Due: At MTA Program Exit.

## Plain language

Outcome determination ADM signed by the DA is an information/document requirement under the Middle Tier of Acquisition (MTA) pathway (OSD submission deliverable, due At MTA Program Exit).

## Sources

- Current: `DoDI 5000.80` — DoDI 5000.80 <https://www.waru.edu/aafdid/MTA-Statutory-Regulatory-Requirements>

## Verbatim note from AAFDID table row

_No note text captured (note_captured: false) — consult the source page directly._

## Excerpt (verbatim)

> Outcome determination ADM signed by the DA

---

Provenance: [https://www.waru.edu/aafdid/MTA-Program-Information-Requirements](https://www.waru.edu/aafdid/MTA-Program-Information-Requirements) · table "MTA — Submission Deliverables and Timelines to OSD"
· row 10 · retrieved 2026-08-28T04:40:04+00:00 ·
hash `af8a8b34f389f0eb5c6d7ad80fe372cb1bd45d5c79b7bc83cf222c5cb6177357` · note_captured: true
