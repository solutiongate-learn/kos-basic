---
kf-id: "KF-LNokr22-1003260013"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "learning-note"
kf-template-version: "1.0.0"

kf-title: "Learning: OKRs for Knowledge Work — Goals That Connect Strategy to Daily Notes"
kf-created: "2026-03-20T11:00:00Z"
kf-published: null
kf-author: "sudhanshu"
kf-status: "draft"
kf-visibility: "public"

kf-domain: "business"
kf-category: "learning"
kf-tags:
  - "#learning#okr#goals"
  - "#knowledge-work#productivity#strategy"
  - "#kos#integration#workflow"
  - "#doerr#measure-what-matters"

kf-links:
  - url: "https://www.whatmatters.com/faqs/okr-meaning-definition-example"
    title: "What Matters: OKR Definition and Examples"
    type: "source"

kf-references:
  - "KF-PBr4Mw-7612038492"
  - "KF-DJnA9c-2703264819"

kf-rating: 8
kf-summary: "OKRs (Objectives and Key Results) as designed by Andy Grove and popularised by John Doerr — mapped to KOS Knowledge Frames. How to use KF-Task for Key Results, KF-ProjectBrief for Objectives, and KF-DailyJournal for weekly check-ins against OKR progress."

kf-properties:
  source-title: "Measure What Matters"
  source-authors: ["John Doerr"]
  source-year: 2018
  source-type: "book"
  difficulty: "beginner"
  reading-time-hours: 5
  personal-rating: 8
  key-frameworks:
    - "Objective: What I want to achieve (qualitative, inspiring)"
    - "Key Result: How I know I've achieved it (quantitative, binary)"
    - "CFR: Conversations, Feedback, Recognition (the management layer)"
    - "Stretch Goals: 70% achievement = success"
    - "Alignment: company → team → individual OKRs"
  immediate-actions:
    - "Use KF-ProjectBrief for Objectives"
    - "Use KF-Task for Key Results (with due dates and success metrics)"
    - "Use KF-DailyJournal for weekly OKR check-ins"
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Learning Note — OKR Framework
> **Applied in:** [[S02-ProjectBrief-HealthcareKnowledgeBase|← Healthcare Pilot]] (has success-criteria = KRs)
> **Daily tracking:** [[S08-DailyJournal-20260327|📔 Daily Journal 2026-03-27]]
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## What I Learned

### The Core Formula

**Objective:** "I will [achieve something inspiring and qualitative]"
**Key Result:** "As measured by [specific, binary metric]"

Example:
- **Objective:** Make KOS the most trusted open-source PKM tool for structured knowledge
- **KR1:** Reach 1,000 GitHub stars by December 2026
- **KR2:** Publish 50+ templates in the marketplace before Q4 2026
- **KR3:** Complete healthcare pilot with 50+ published frames by September 2026

### The Four Superpowers of OKRs

1. **Focus:** Forces prioritisation — if everything is important, nothing is
2. **Alignment:** Connects individual daily tasks to company strategy
3. **Tracking:** Weekly check-ins make progress visible before deadlines
4. **Stretch:** 60–70% achievement of a stretch goal > 100% achievement of an easy goal

### Mapping OKRs to KOS Knowledge Frames

| OKR Element | KOS Template | Key Fields |
|-------------|-------------|-----------|
| Objective | `KF-ProjectBrief` | kf-title (= Objective statement), success-criteria[] (= KRs) |
| Key Result | `KF-Task` | task-type: "key-result", due-date, success-metric |
| Weekly Check-in | `KF-DailyJournal` | wins (= KR progress), tomorrow (= next KR actions) |
| Quarterly Review | New `KF-ResearchNote` | Reflection on OKR achievement, learnings |
| Team OKR alignment | `kf-references[]` | Team member KF-Tasks link to shared Objective |

### The KOS OKR Dashboard (using Datacore)

In Obsidian with the Datacore plugin, users can create an OKR dashboard query:

```datacore
TABLE kf-title, kf-status, kf-properties.due-date, kf-properties.success-metric
FROM "20_Frames"
WHERE kf-properties.task-type = "key-result"
SORT kf-properties.due-date ASC
```

This shows all Key Results as a live table — due dates, status, and success metrics in one view, automatically updated as frames are edited.

### OKRs vs KPIs: The Critical Distinction

| | OKRs | KPIs |
|--|------|------|
| **Direction** | Where are we going? | How are we performing? |
| **Frequency** | Quarterly set, weekly check | Monthly/quarterly review |
| **Ownership** | Individual + team | Management |
| **Response to underperformance** | Pivot the approach | Investigate root cause |
| **KOS template** | `KF-Task` (key-result type) | `KF-Survey` (metrics aggregation) |

### Application to KOS Project

**Q2 2026 OKRs for KOS:**

**Objective 1:** Launch KOS to the world with a clear value proposition
- KR1: Publish KOS v0.1 on GitHub by 2026-04-15 ← [[S14-Task-GitHubRelease]]
- KR2: Achieve 100 GitHub stars within 30 days of launch
- KR3: Healthcare pilot has 50+ published frames by 2026-06-30 ← [[S02-ProjectBrief-HealthcareKnowledgeBase]]

**Objective 2:** Validate KOS's educational value proposition
- KR1: Develop 7 education domain templates ← [[S21-Task-EducationTemplatePack]]
- KR2: Secure one university pilot partner by 2026-07-01 ← [[S20-ProjectBrief-EducationKOS]]
- KR3: Document 3 student case studies using KOS

## Connected Frames

| Frame | Type | Relationship |
|-------|------|--------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S02-ProjectBrief-HealthcareKnowledgeBase\|📋 Healthcare Pilot]] | Project Brief | First OKR Objective |
| [[S14-Task-GitHubRelease\|✅ GitHub Release Task]] | Task | Key Result for Objective 1 |
| [[S08-DailyJournal-20260327\|📔 Daily Journal]] | Daily Journal | Weekly OKR check-in format |
| [[S20-ProjectBrief-EducationKOS\|📋 Education KOS Project]] | Project Brief | Second OKR Objective |

---
*KOS Sample 22 — Learning Note — OKR Framework — Draft 2026-03-20*
