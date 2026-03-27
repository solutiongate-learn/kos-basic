---
kf-id: KF-SVew05-1003270005
kf-hash: null
kf-version: 1.0.0
kf-parent-id: null
kf-chain: []
kf-template: survey-master
kf-template-version: 1.0.0
kf-title: 'Survey: Employee Wellbeing Pulse — Q2 2026'
kf-created: '2026-03-27T00:00:00Z'
kf-published: null
kf-author: sudhanshu
kf-status: active
kf-visibility: public
kf-domain: hr
kf-category: wellbeing
kf-tags:
- '#survey'
- '#engagement'
- '#organizational-health'
- '#feedback'
kf-links: []
kf-references:
- '[[S02-ProjectBrief-HealthcareKnowledgeBase]]'
- '[[S04-MeetingMinutes-ArchitectureReview]]'
kf-rating: null
kf-summary: 5-question survey assessing employee wellbeing, team support, purpose connection, remote setup adequacy, and improvement suggestions. Designed for monthly administration with structured analysis
  and feedback loops.
---

> [!info] Survey Navigation
> **Questions**: [[S05-Q1-Workload]] | [[S05-Q2-TeamSupport]] | [[S05-Q3-PurposeConnection]] | [[S05-Q4-RemoteSetup]] | [[S05-Q5-ImprovementSuggestion]]
> **Analysis**: Results processed in 05-Tasks/SurveyAnalysis-Monthly
> **Previous Results**: Link to 02-Projects/EmployeeWellbeing-Dashboard for historical trend data
> **Purpose**: Monthly pulse check enabling rapid response to emerging wellbeing issues

---

## Survey Purpose & Objectives

**Primary Objective**: Track month-to-month changes in employee wellbeing across five key dimensions (workload, support, purpose, work environment, continuous improvement).

**Why This Survey Matters**:
- Early warning system: declining scores in Workload or TeamSupport signal burnout before it becomes critical
- Actionable feedback: Question 5 (improvement suggestions) captures bottom-up ideas that leadership might miss
- Minimal burden: 3-minute completion time = high response rate (target: 85%+)
- Trend tracking: Month-over-month comparison reveals whether initiatives (e.g., flexible scheduling) actually improve experience

**Governance**: HR Director sponsors; results reviewed in monthly all-hands; action items tracked in parallel Task frames.

---

## Survey Administration

**Timing**:
- Distribution: First Monday of each month
- Collection window: 7 days (Monday-Sunday)
- Reminder: Sent on Wednesday if response rate < 50%
- Analysis complete: Friday of collection week
- Results shared: Following Monday in all-hands meeting

**Method**: Online form (Google Form, Typeform, or Qualtrics—no email loops)

**Anonymity**: Responses are anonymous EXCEPT optional field "Department" for sub-group analysis. No individual identification unless employee opts in with comments.

**Incentive**: Completion tracking (not individual scores) linked to monthly team raffle ($50 gift card, 3 winners). This encourages participation without creating peer pressure.

---

## Question Index

| # | Question | Type | Analysis Method | Links |
|---|----------|------|-----------------|-------|
| **1** | How would you rate your current workload? | Likert 1-5 | Mean + distribution; flag if >20% score 1-2 | [[S05-Q1-Workload]] |
| **2** | Do you feel supported by your team and manager? | Likert 1-5 | Correlation with Q1; segment by department | [[S05-Q2-TeamSupport]] |
| **3** | Do you understand how your work contributes to organizational goals? | Likert 1-5 | Compare across teams; drives retention metric | [[S05-Q3-PurposeConnection]] |
| **4** | Does your work setup (equipment, space, tools) support your productivity? | Likert 1-5 | Identify infrastructure gaps; inform budget planning | [[S05-Q4-RemoteSetup]] |
| **5** | What's one thing we could improve? | Open text | Thematic coding; monthly trends | [[S05-Q5-ImprovementSuggestion]] |

---

## Detailed Question Specifications

### Question 1: Workload Assessment
```
"How would you rate your current workload?"
1 = Significantly understaffed / not enough work
2 = Somewhat lighter than ideal
3 = Just right
4 = Somewhat overwhelming
5 = Severely unsustainable

Rationale: Measures overwork (4-5) and underutilization (1-2).
Target: 70%+ score 3, <15% score 4-5
```

### Question 2: Team Support
```
"Do you feel supported by your team and manager?"
1 = No support; frequent conflicts or neglect
2 = Limited support; some responsiveness
3 = Adequate support; can rely on team
4 = Strong support; team actively helps
5 = Exceptional support; feel part of something

Rationale: Directly tied to retention; leading indicator of turnover risk.
Target: 75%+ score 4-5
```

### Question 3: Purpose & Connection
```
"Do you understand how your work contributes to organizational goals?"
1 = No connection; unclear how my work matters
2 = Weak connection; vague sense of purpose
3 = Moderate connection; understand my role
4 = Strong connection; clear impact
5 = Very strong; deeply aligned with mission

Rationale: Engagement proxy. Low scores indicate communication failure, not performance issue.
Target: 80%+ score 4-5
```

### Question 4: Work Environment & Tools
```
"Does your work setup (equipment, space, tools) support your productivity?"
1 = Setup actively hinders productivity
2 = Significant limitations
3 = Adequate for the job
4 = Good setup; mostly productive
5 = Excellent setup; optimized for work

Rationale: Identifies infrastructure investments with high ROI (e.g., better monitors, faster internet).
Target: 65%+ score 4-5
```

### Question 5: Open-Ended Improvement
```
"What's one thing we could improve?"
(Open text, 100 words max)

Rationale: Captures ideas leadership hasn't thought of. Often reveals systemic issues (outdated tools, unclear processes, communication gaps).
Analysis: Thematic coding; group responses into categories (e.g., Tools, Communication, Flexibility, Recognition).
```

---

## Analysis & Reporting

**Monthly Workflow**:

1. **Raw Data Collection** (Friday of collection week)
   - Export responses from survey platform
   - Remove any PII if non-anonymous responses included
   - Save as CSV in 02-Projects/EmployeeWellbeing-Data/

2. **Quantitative Analysis** (Friday afternoon)
   - Compute mean, median, mode, standard deviation for each Q1-Q4
   - Create segment comparisons (by department, by tenure, by team)
   - Flag any question with >25% decline from previous month
   - Identify "at-risk" departments (e.g., Support team Q2 drops from 4.2 to 3.1)

3. **Qualitative Coding** (Saturday)
   - Read all Q5 responses
   - Group into themes (Tools=8 mentions, Flexibility=5, Recognition=3, etc.)
   - Identify recurring issues (e.g., "Slack notifications are overwhelming" appears 4 times)
   - Extract 3-5 representative quotes for all-hands presentation

4. **Action Planning** (Sunday-Monday)
   - Draft response to top 3 themes
   - Create Task frames for each action (owner, deadline, success metric)
   - Prepare all-hands presentation (10-minute slot)

**Coding Categories for Q5 (Open Text)**:

| Category | Definition | Example |
|----------|-----------|---------|
| **Tools & Infrastructure** | Requests for equipment, software, or technical improvements | "Better laptop" "Faster WiFi" "Project management tool" |
| **Communication & Clarity** | Requests for clearer goals, roadmaps, or feedback mechanisms | "Clearer project priorities" "More manager feedback" |
| **Flexibility & Autonomy** | Requests for flexible schedules, WFH options, or decision authority | "Flexible hours" "Trust to work from anywhere" |
| **Recognition & Compensation** | Requests for acknowledgment or pay adjustments | "Recognition program" "Raise conversation" |
| **Process & Efficiency** | Requests to streamline workflows or reduce bureaucracy | "Fewer meetings" "Simpler approval process" |
| **Professional Development** | Requests for learning, mentorship, or career growth | "Training budget" "Mentorship program" |
| **Team Dynamics** | Requests for team building or conflict resolution | "More team time" "Better conflict resolution" |
| **Work-Life Balance** | Requests related to burnout, time-off, or wellbeing | "More vacation days" "Better boundaries" |

---

## Success Metrics

**Survey Health** (process-level):
- Response rate: ≥85% (indicates trust and psychological safety)
- Completion time: Average 3 minutes (should be quick, not burdensome)
- Survey duration: Consistent month-to-month (same 5 questions, no scope creep)

**Wellbeing Metrics** (outcome-level):
- Mean Q1 Workload: 3.0-3.5 (avoid extremes)
- Mean Q2 Support: ≥4.0 (strong teams = retention)
- Mean Q3 Purpose: ≥3.8 (engagement proxy)
- Mean Q4 Setup: ≥3.5 (infrastructure adequate)
- Q5 Action Response Rate: ≥60% of themes result in visible action within 90 days

**Trend Metric**:
- Month-over-month correlation: Track whether actions from Month N show improvement in Month N+1 (e.g., "Added Slack focus mode" → Q1 workload should improve)

---

## Data Protection & Privacy

- **Storage**: Responses stored in Google Forms/Qualtrics; exported to encrypted folder in KOS vault
- **Retention**: Raw data kept for 12 months (allows annual trend analysis); deleted annually
- **Anonymity**: No employee names linked to scores (unless employee opts in for feedback)
- **Reporting**: Results shared as aggregate statistics only; never individual scores
- **Exceptions**: If an employee explicitly requests feedback, manager can share their own response with them (optional)

---

## Connected Frames

| Frame ID | Title | Relationship |
|----------|-------|--------------|
| [[S05-Q1-Workload]] | Question 1 Details & Analysis | Full specification and interpretation guidelines |
| [[S05-Q2-TeamSupport]] | Question 2 Details & Analysis | Retention impact analysis |
| [[S05-Q3-PurposeConnection]] | Question 3 Details & Analysis | Engagement correlation data |
| [[S05-Q4-RemoteSetup]] | Question 4 Details & Analysis | Infrastructure investment ROI |
| [[S05-Q5-ImprovementSuggestion]] | Question 5 Details & Coding | Thematic analysis and action tracking |
| [[S02-ProjectBrief-HealthcareKnowledgeBase]] | Healthcare implementation | May use this survey template for staff wellbeing during KOS rollout |

---

## Template for Monthly Results Frame

Each month, create a new frame:
- **Title**: "Survey Results - March 2026 (Wellbeing Pulse)"
- **Type**: Survey Results (new type; inherits Survey Master structure)
- **Link to Master**: `master-survey: [[S05-SurveyMaster-EmployeeWellbeing]]`
- **Key sections**: Executive summary, graphs for Q1-Q4, Q5 themes table, actions proposed
- **Deadline for analysis**: Always Friday of collection week

---

> [!tip] How to Extend This Frame
> - **Add demographic segments** (track wellbeing by tenure, role, location to identify equity gaps)
> - **Build predictive model** (does Q1+Q2 combination predict turnover within 90 days?)
> - **Create feedback loops** (share individual feedback loop: "You said X in Q5 → We did Y → Here's the result")
> - **Integrate with task tracking** (auto-create Task frames for top 3 Q5 themes; link completion back to next month's survey)
> - **Expand to 360 feedback** (add peer and upward feedback to supplement this pulse survey)
> - **Conduct focus groups** (if a metric drops significantly, conduct 30-min interviews to understand why)
