---
kf-id: "KF-SVmBw-5610293847"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "survey-master"
kf-template-version: "1.0.0"

kf-title: "Survey: Employee Wellbeing — Q2 2026"
kf-created: "2026-03-20T10:00:00Z"
kf-published: null
kf-author: "sudhanshu"
kf-status: "active"
kf-visibility: "shared"

kf-domain: "business"
kf-category: "surveys"
kf-tags:
  - "#survey#hr#wellbeing"
  - "#priority#medium"
  - "#date#2026#q2"
  - "#domain#business#people"
  - "#status#active"

kf-links: []

kf-references:
  - "KF-SVq01-5610293001"
  - "KF-SVq02-5610293002"
  - "KF-SVq03-5610293003"
  - "KF-SVq04-5610293004"
  - "KF-SVq05-5610293005"
  - "KF-PBr4Mw-7612038492"

kf-rating: null
kf-summary: "Quarterly employee wellbeing survey for the KOS core team. Five questions covering workload, support, purpose, remote-work experience, and one open-ended improvement suggestion."

kf-properties:
  survey-code: "SRV-2026-HR-002"
  survey-type: "pulse"
  target-audience: "All full-time contributors to the KOS project"
  collection-method: "offline"
  anonymised: true
  start-date: "2026-04-01"
  end-date: "2026-04-07"
  response-target: 10
  responses-received: 0
  status: "scheduled"
  question-count: 5
  question-frames:
    - "KF-SVq01-5610293001"   # Q1: Overall workload rating
    - "KF-SVq02-5610293002"   # Q2: Feeling supported
    - "KF-SVq03-5610293003"   # Q3: Sense of purpose
    - "KF-SVq04-5610293004"   # Q4: Remote work effectiveness
    - "KF-SVq05-5610293005"   # Q5: One thing to improve
  output-formats:
    - "csv"
    - "obsidian-frames"
  export-path: "99_Attachments/surveys/SRV-2026-HR-002/"
  owner: "Sudhanshu Singh"
  reviewer: "Ananya Sharma"
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Survey Master — Employee Wellbeing Q2 2026
> **Project hub:** [[S02-ProjectBrief-HealthcareKnowledgeBase|← Healthcare Pilot Project]]
> **Questions:** [[S05-Q1-Workload|Q1 Workload]] · [[S05-Q2-TeamSupport|Q2 Support]] · [[S05-Q3-PurposeConnection|Q3 Purpose]] · [[S05-Q4-RemoteSetup|Q4 Remote]] · [[S05-Q5-ImprovementSuggestion|Q5 Improve]]
> **Referenced in:** [[S08-DailyJournal-20260327|📔 Daily Journal 2026-03-27]]
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Survey Overview

**Survey code:** SRV-2026-HR-002
**Period:** Q2 2026 (1–7 April 2026)
**Target respondents:** All active KOS project contributors
**Collection:** Anonymous offline forms → CSV export → Knowledge Frames

This pulse survey measures team wellbeing across five dimensions: workload, support, purpose, remote effectiveness, and improvement suggestions. Results are exported as both CSV aggregates and individual Knowledge Frames for longitudinal tracking.

## Purpose

Quarterly pulse surveys allow the KOS team to spot wellbeing trends early and act before issues become significant. Each response is captured as a set of linked Knowledge Frames — the survey data becomes part of the knowledge base rather than living in a disconnected spreadsheet.

## Question Index

| # | Frame | Question | Type |
|---|-------|----------|------|
| 1 | [[S05-Q1-Workload\|Q1 · Workload Rating]] | How manageable is your workload this month? | Rating 1–5 |
| 2 | [[S05-Q2-TeamSupport\|Q2 · Team Support]] | Do you feel supported by your team? | Yes/No + Comment |
| 3 | [[S05-Q3-PurposeConnection\|Q3 · Sense of Purpose]] | How strongly do you feel connected to the KOS mission? | Likert 1–5 |
| 4 | [[S05-Q4-RemoteSetup\|Q4 · Remote Work]] | How effective is your current remote working setup? | Rating 1–5 |
| 5 | [[S05-Q5-ImprovementSuggestion\|Q5 · One Improvement]] | What one thing would most improve your working experience? | Open text |

## Instructions for Respondents

1. Open each Survey Question frame (links above) in sequence.
2. Fill in `response-count` and `response-summary` fields with your answer.
3. Save the frame — do **not** change the kf-status to "published".
4. Completed responses are exported weekly to CSV by the survey coordinator.

## Results Summary

*To be completed after survey closes on 2026-04-07.*

| Metric | Value |
|--------|-------|
| Response rate | — |
| Avg workload score (Q1) | — |
| % feeling supported (Q2) | — |
| Avg purpose score (Q3) | — |
| Avg remote effectiveness (Q4) | — |
| Top improvement theme (Q5) | — |

## Next Steps

- [ ] Distribute survey link to all contributors — 2026-04-01
- [ ] Send reminder to non-responders — 2026-04-05
- [ ] Export and analyse results — 2026-04-08
- [ ] Share findings with team — 2026-04-10
- [ ] Update next survey date — 2026-04-10

## Connected Frames

| Frame | Type | Relationship |
|-------|------|--------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S02-ProjectBrief-HealthcareKnowledgeBase\|📋 Healthcare KB Project Brief]] | Project Brief | Organisational context for this survey |
| [[S05-Q1-Workload\|Q1 · Workload Rating]] | Survey Question | Child question frame |
| [[S05-Q2-TeamSupport\|Q2 · Team Support]] | Survey Question | Child question frame |
| [[S05-Q3-PurposeConnection\|Q3 · Sense of Purpose]] | Survey Question | Child question frame |
| [[S05-Q4-RemoteSetup\|Q4 · Remote Work]] | Survey Question | Child question frame |
| [[S05-Q5-ImprovementSuggestion\|Q5 · One Improvement]] | Survey Question | Child question frame |
| [[S08-DailyJournal-20260327\|📔 Daily Journal 2026-03-27]] | Daily Journal | References this survey in progress log |

> [!tip] ➕ Add a Question or a New Survey
> **Add a question to this survey:**
> 1. Duplicate **T06-SurveyQuestion.md** from `templates/core/`
> 2. Set `kf-parent-id: "KF-SVmBw-5610293847"` (this survey's ID)
> 3. Add your question's KF-ID to `kf-references` and `question-frames[]` above
> 4. Add a row to the Question Index table
>
> **Start a new survey:**
> 1. Duplicate **KF-Survey.md** from `templates/core/`
> 2. Set `kf-parent-id: "KF-PBr4Mw-7612038492"` (project brief ID)
> 3. Link it in the [[S00-MOC-KOSPilotProject|project map]]

---
*KOS Sample 05 — Survey Master — Employee Wellbeing Q2 2026*
