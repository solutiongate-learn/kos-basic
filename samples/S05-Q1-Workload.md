---
kf-id: KF-SQwl51-1003270007
kf-hash: null
kf-version: 1.0.0
kf-parent-id: KF-SVew05-1003270005
kf-chain: []
kf-template: survey-question
kf-template-version: 1.0.0
kf-title: 'Q1: Workload Manageability'
kf-created: '2026-03-27T00:00:00Z'
kf-published: null
kf-author: sudhanshu
kf-status: published
kf-visibility: public
kf-domain: hr
kf-category: survey-questions
kf-tags: []
kf-links: []
kf-references: []
kf-rating: null
kf-summary: 'Q1: Workload Manageability'
---

# S05-Q1: Workload Manageability

**Navigation:** ← [[S05-SurveyMaster-EmployeeWellbeing|Parent Survey]] · **S05-Q1** · [[S05-Q2-TeamSupport|Next →]]

---

## Question Content

**Survey Question:**
> On a scale of 1–5, how manageable is your current workload?

**Answer Format:** Likert scale (single-select)

**Response Options:**
1. **1 – Overwhelming** — I'm constantly stressed and falling behind
2. **2 – Challenging** — Frequently too much; struggling to stay on top
3. **3 – Manageable** — Busy but sustainable; I can prioritize effectively
4. **4 – Comfortable** — Good balance of challenge and capacity
5. **5 – Underutilized** — I have capacity for more work

---

## Design Rationale & Implementation Notes

### Why This Is Question #1

This question opens the wellbeing survey for **psychological safety reasons**:

- **Non-threatening baseline:** Workload is objective and concrete—respondents feel comfortable answering candidly without fear of judgment
- **Sets tone:** An approachable, practical question establishes trust before moving to softer topics (team support, purpose)
- **Early signal:** Captures the most visceral employee experience; high burnout at Q1 often correlates with poor responses elsewhere
- **Validates survey context:** Respondents understand this is about their actual working conditions, not personality assessment

### Scoring & Analysis

- **High risk indicators:** Scores 1–2 suggest immediate wellbeing concerns
- **Optimal range:** Scores 3–4 indicate sustainable performance
- **Outlier insight:** Score 5 may indicate underutilization or disengagement—investigate context
- **Aggregation:** Q1 average < 3.0 signals organizational capacity crisis

### Response Pattern Insights

- **Longitudinal tracking:** Monthly S05-Q1 trends reveal effectiveness of workload interventions
- **Department segmentation:** Compare Q1 scores across teams to identify burnout hotspots
- **Correlation with Q3 (Purpose):** Low Q1 + High Q3 suggests motivation masking fatigue; High Q1 + Low Q3 suggests structural job design issues

---

## Survey Implementation Checklist

- [ ] Confirm response scale labels are visible and unambiguous
- [ ] Test on mobile (scales must be tap-friendly)
- [ ] Set 30-second average completion time per question
- [ ] Ensure anonymity if results are shared department-wide
- [ ] Plan Q1 analysis before survey launch (define action thresholds)

---

## Connected Frames

| Frame ID | Title | Relationship | Relevance |
|----------|-------|--------------|-----------|
| KF-SVew05-1003270005 | S05-SurveyMaster-EmployeeWellbeing | Parent | Survey container; defines survey schedule, respondent pool |
| KF-SQts52-1003270008 | S05-Q2-TeamSupport | Sibling | Next question; builds on workload baseline |
| KF-SQpc53-1003270009 | S05-Q3-PurposeConnection | Sibling | Explores meaning-making despite workload |
| KF-SQrs54-1003270010 | S05-Q4-RemoteSetup | Sibling | Environmental factor supporting workload sustainability |
| KF-SQis55-1003270011 | S05-Q5-ImprovementSuggestion | Sibling | Open-ended solutions to workload friction |

---

**Last Updated:** 2026-03-27 | **Status:** Published | **KF Version:** 1.0
