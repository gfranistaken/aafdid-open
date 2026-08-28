# Urgent Capability Acquisition (UCA)

Governing directive: **DoDI 5000.81**

Urgent Capability Acquisition: fields capability urgently to meet a specific, urgent operational need, layering a small set of unique information requirements on top of whichever other pathway a program would otherwise use.

No AAFDID overview page for UCA was captured in this extraction (see EXTRACTION_REPORT.md); this summary is limited to what the UCA Unique Information Requirements table itself shows: a Development Milestone and a Production and Deployment Milestone, each gated on ACAT level, plus items applying at other decision points.

## Events in sequence

| # | Event | Kind | Decision authority |
| --- | --- | --- | --- |
| 0 | Development Milestone (`uca.development`) | milestone | MDA / Service level (if not under DOT&E oversight) |
| 1 | Production and Deployment Milestone (`uca.production`) | milestone | MDA / Service level (if not under DOT&E oversight) |
| 2 | Other (`uca.other`) | conditional | — |

## Requirements at Development Milestone (`uca.development`)

- [`req.uca.assessment-approach`](requirements/req.uca.assessment-approach.md) Assessment Approach — *statutory*
- [`req.uca.course-of-action-analysis`](requirements/req.uca.course-of-action-analysis.md) Course of Action Analysis — *statutory*

## Requirements at Production and Deployment Milestone (`uca.production`)

- [`req.uca.assessment-approach`](requirements/req.uca.assessment-approach.md) Assessment Approach — *statutory*

## Requirements at Other (`uca.other`)

- [`req.uca.disposition-authority-s-report-to-the-dod-component-head`](requirements/req.uca.disposition-authority-s-report-to-the-dod-component-head.md) Disposition Authority's Report to the DoD Component Head — *regulatory*
- [`req.uca.rapid-acquisition-authority-raa-recommendation`](requirements/req.uca.rapid-acquisition-authority-raa-recommendation.md) Rapid Acquisition Authority (RAA) Recommendation — *statutory*
