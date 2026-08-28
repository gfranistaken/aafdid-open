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
