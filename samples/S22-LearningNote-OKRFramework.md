---
kf-id: KF-LNok22-1003270020
kf-hash: null
kf-version: 1.0.0
kf-parent-id: null
kf-chain: []
kf-template: learning-note
kf-template-version: 1.0.0
kf-title: 'Learning: OKR Framework — Objectives and Key Results for KOS'
kf-created: '2026-03-27T00:00:00Z'
kf-published: null
kf-author: sudhanshu
kf-status: published
kf-visibility: public
kf-domain: strategy
kf-category: learning
kf-tags:
- OKR
- Goal-Setting
- Measure-What-Matters
- John-Doerr
- KOS-Planning
- Quarterly-Planning
kf-links: []
kf-references:
- Doerr-Measure-What-Matters-2018
- OKR-Methodology
- Goal-Setting-Systems
kf-rating: null
kf-summary: 'Learning: OKR Framework — Objectives and Key Results for KOS'
---

> [!info] Navigation
> **Related Frames:** [[S01-Overview-KOS]] · [[S20-ProjectBrief-EducationKOS]] · [[S24-ResearchNote-KnowledgeManagementROI]] · [[S30-LearningNote-JobsToBeDone]] · [[S19-ResearchNote-AIandKnowledgeManagement]]

## Source: "Measure What Matters" (2018)

John Doerr's seminal work on Objectives and Key Results (OKRs) provides a practical goal-setting framework used by Google, Intel, Amazon, and Spotify. This note distills the core concepts and maps them to KOS's planning templates.

**Source Rating:** 8/10 (Highly practical; some case studies feel dated by 2026 standards)

---

## OKR Fundamentals: What Are They?

An **Objective** is *what you want to achieve*. A **Key Result** is *how you measure success*.

### Example: Education KOS Pilot

**Objective:** Launch successful university pilot, demonstrating KOS value to students and faculty

**Key Results:**
1. 70% of 100-student cohort creates 50+ frames by semester end
2. Curated course briefs (E01 template) adopted by 5 faculty members for teaching
3. Student satisfaction score reaches 4.2/5.0 on knowledge synthesis surveys
4. Pilot case study published; generates 3+ university partnership inquiries

Notice:
- Objective is *directional* (we want adoption + quality)
- Key Results are *measurable* (specific numbers, timelines)
- Together they create *alignment* (everyone knows the goal)

---

## The 3 Core Principles

### 1. **Ambitious (But Not Impossible)**
Set OKRs that stretch you, but aren't delusional. Doerr calls the "Goldilocks zone": 60-70% confidence you'll hit them.

- ❌ Bad: "Increase student adoption to 99%" (almost impossible)
- ❌ Bad: "Increase student adoption to 5%" (too easy, uninspiring)
- ✅ Good: "Increase adoption to 70%" (ambitious, achievable)

### 2. **Measurable (Not Fuzzy)**
"Improve student learning" is vague. "70% of cohort create 50+ frames" is measurable.

| Fuzzy | Measurable |
|-------|-----------|
| "Better student outcomes" | "GPA increases 0.3 points vs control group" |
| "Improve faculty adoption" | "5 faculty integrate KOS into curriculum" |
| "Build strong community" | "50% of students contribute peer-reviewed frames" |

### 3. **Time-Bound (Quarterly, Not Annual)**
Doerr advocates quarterly OKRs, not annual. Quarterly cadence allows for:
- Rapid iteration (fail, learn, adjust)
- Accountability (13-week sprint creates urgency)
- Celebration of wins (every quarter, not year)

---

## Mapping OKRs to KOS Templates

Here's the elegant part: **KOS templates naturally align with OKR planning.**

| OKR Layer | KOS Template | Relationship |
|-----------|--------------|--------------|
| **Objective** | ProjectBrief | Defines the goal; includes success criteria |
| **Key Result** | Task frame | Each KR becomes a Task with subtasks |
| **Weekly Check-in** | DailyJournal | Log progress every Monday + Friday |
| **Blocker/Risk** | DecisionFrame | Document obstacles + decisions made |
| **Outcome (Post-Quarter)** | RetroFrame | Postmortem: what hit, what missed, why |

**Workflow:**
1. Q2 starts → Create ProjectBrief "Education KOS Pilot Q2" with 3-4 OKRs
2. Week 1 → Create Task frame for each Key Result (break into subtasks)
3. Every Friday → Update DailyJournal with progress (% complete on each Task)
4. Obstacles arise → Create DecisionFrame documenting decision + rationale
5. Q2 ends → Create RetroFrame analyzing results + lessons learned

---

## Dataview Query: OKR Dashboard

Here's a **Dataview/Datacore query** for Obsidian that creates a live OKR dashboard:

```dataview
TABLE WITHOUT ID
  link(file.name, file.name) as "OKR",
  kf-type as "Type",
  kf-status as "Status",
  kf-target-date as "Target",
  kf-progress as "Progress %"
FROM "KOS-Basic/samples"
WHERE kf-type = "ProjectBrief" AND kf-domain = "KOS-Planning"
SORT kf-target-date ASC
```

**What this does:**
- Displays all active ProjectBrief frames (your OKRs)
- Shows status (Active/At-Risk/Completed)
- Shows target completion date
- Shows live progress percentage (pulls from frame metadata)
- Sorted by urgency (nearest deadline first)

**Advanced: Burndown Chart Query**

```dataview
TABLE WITHOUT ID
  link(file.name, file.name) as "OKR",
  (date(today) - date(kf-created)) as "Days Elapsed",
  (date(kf-target-date) - date(kf-created)) as "Total Days",
  round(((date(today) - date(kf-created)) / (date(kf-target-date) - date(kf-created))) * 100, 1) as "Burndown %",
  kf-progress as "Actual Progress %"
FROM "KOS-Basic/samples"
WHERE kf-type = "ProjectBrief" AND kf-status = "Active"
SORT kf-target-date ASC
```

This shows **burn-down analysis**: Are you on pace? Behind? Ahead?

---

## Q2 2026 OKRs for KOS (Sample)

Here's a real example of KOS's Q2 2026 OKRs, with linked frames:

### Objective 1: Establish KOS as the Knowledge Infrastructure Standard

**Key Results:**
1. 📊 Complete competitive landscape analysis (S28); identify 3 sustainable competitive moats
2. 🎓 Launch education pilot with partner university; 70% student adoption by May 31
3. 🤝 Establish 2 institutional partnerships (university + healthcare org) demonstrating value
4. 🌱 Grow community to 500 users across pilots demonstrating strong product-market fit

**Linked Frames:**
- [[S28-ResearchNote-CompetitiveLandscape]] (KR1 evidence)
- [[S20-ProjectBrief-EducationKOS]] (KR2 detail)
- [[S24-ResearchNote-KnowledgeManagementROI]] (Pitch material for KR3)

---

### Objective 2: AI Integration Becomes Core Product Feature

**Key Results:**
1. 🤖 Release beta RAG layer; integrate with local Ollama
2. 📈 Achieve 95% retrieval accuracy on 100-frame test vault
3. ✍️ Publish S32 (How-To: Local RAG); generate 500+ technical blog readers
4. 🎯 Pilot with 10 customers; achieve 4.0+ satisfaction on "AI assistant usefulness"

**Linked Frames:**
- [[S19-ResearchNote-AIandKnowledgeManagement]] (KR1 technical spec)
- [[S01-Overview-KOS]] (KR1 architecture integration)

---

### Objective 3: Build Knowledge Community & Network Effects

**Key Results:**
1. 👥 Launch community template sharing; curate 20 contributed frame libraries
2. 🔗 Curate "Knowledge Commons" (public frame sharing); 500+ frames contributed
3. 📚 Establish education templates E01-E07 as industry standard; adopted by 5 universities
4. 🌐 Grow community to 2,000 monthly active users

**Linked Frames:**
- [[S20-ProjectBrief-EducationKOS]] (KR3 education standard effort)
- [[S30-LearningNote-JobsToBeDone]] (KR1 community value prop)

---

## Weekly OKR Review Structure

**Every Friday, 30 minutes:**

1. **Status Check (10 min):**
   - Update kf-progress on each Key Result
   - Green (on pace), Yellow (at risk), Red (off track)
   - Update linked Task frames with this week's work

2. **Blockers (10 min):**
   - Any risks? Create DecisionFrame documenting issue + proposed solution
   - Dependencies? Communicate with other teams

3. **Momentum (10 min):**
   - Celebrate wins (even small ones)
   - Adjust tactics if needed (but don't change KRs mid-quarter)

**Monthly deep-dive (90 min):**
- Analyze trends: Are we accelerating or decelerating?
- Adjust resourcing if needed
- Preview next month's expected progress

---

## End-of-Quarter Retrospective

On the last Friday of Q2, conduct a **Retro frame** postmortem:

```markdown
## Q2 2026 Retrospective

**Objective 1: Establish KOS as Knowledge Infrastructure Standard**
- KR1: ✅ 100% (S28 published, 4 competitive moats identified)
- KR2: ⚠️ 65% (University pilot achieved 65% adoption, target 70%)
- KR3: ✅ 120% (3 partnerships, 1 beyond target)
- KR4: ✅ 90% (Community grew to 450 users across pilots; strong engagement)

**Key Insights:**
- Education adoption slower than expected due to IT procurement delays
- Enterprise interest exceeded expectations; should have set higher targets
- Timing: next enterprise partnerships likely Q3

**Lessons for Q3:**
- [ ] Start education partnerships earlier in quarter
- [ ] Increase community outreach and engagement by 40%
- [ ] Add "implementation timeline" as negotiation buffer
```

---

## Key Takeaway

OKRs aren't just for startups. They're a **thinking tool** that forces clarity. By mapping OKRs to KOS frames (ProjectBrief → Task → DailyJournal → DecisionFrame → RetroFrame), you create a **connected planning system** where every piece of work is transparent and progress is visible.

The magic happens when the whole organization—founders, team leads, individual contributors—shares the same 3-4 OKRs and can see how their work contributes.

---

## Connected Frames

| Frame | Relationship | Purpose |
|-------|--------------|---------|
| [[S01-Overview-KOS]] | Parent context | KOS architecture foundation |
| [[S20-ProjectBrief-EducationKOS]] | Related OKR | Education is a Q2 objective |
| [[S24-ResearchNote-KnowledgeManagementROI]] | Business context | ROI justifies ambitious OKRs |
| [[S30-LearningNote-JobsToBeDone]] | Positioning | Help users achieve jobs, hence OKRs |
| [[S19-ResearchNote-AIandKnowledgeManagement]] | Technical OKR | AI integration is a Q2 objective |

---

> [!tip] How to Extend This Frame
>
> **Advanced topics:**
> - **Weighting Key Results:** Not all KRs are equal; assign 30/40/20/10 weights
> - **Cascading OKRs:** How company OKRs cascade to team/individual OKRs
> - **Failed OKRs:** Analyze when/why you miss; refine estimation
> - **Confidence scoring:** Update confidence % weekly (was 60% → now 45%)
> - **OKR health metrics:** Leading indicators (e.g., "shipped feature") vs lagging (e.g., "adoption")
>
> **Next actions:**
> - [ ] Create Q3 2026 OKRs using ProjectBrief template
> - [ ] Build custom Obsidian vault dashboard pulling from all OKR frames
> - [ ] Conduct first Friday review; test Dataview query
> - [ ] Interview 3 product teams on OKR challenges
> - [ ] Write S23 (How-To: Running OKR Cycles in KOS)
