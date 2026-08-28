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
