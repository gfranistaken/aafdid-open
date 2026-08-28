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
