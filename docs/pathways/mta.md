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
