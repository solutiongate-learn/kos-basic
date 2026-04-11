# Refactoring Templates: Breaking Content Into Knowledge Frames

## Overview

This document shows you how to take any external content—blog posts, code, notes, research—and break it into connected KOS frames.

**Key principle:** 1 piece of content ≠ 1 frame. A blog post becomes 3-5 frames. A code repo becomes 1 Project frame + N Implementation frames. A book chapter becomes a Learning Path + N Concept frames.

---

## Template Decision Matrix

Use this matrix to determine which templates fit your content:

| Content Type | Best Template(s) | Why | Example |
|--------------|-----------------|-----|---------|
| **Theory, principle, definition** | Concept | Explains what something is and why it matters | "What is cohort analysis?" |
| **Process, steps, workflow** | Technique | Teaches how to do something | "How to build a cohort chart" |
| **Working code, implementation** | Implementation | Shows practical, executable example | "SQL query for customer cohorts" |
| **Choice between approaches** | Comparison | Analyzes trade-offs | "Cohort analysis vs. funnel analysis" |
| **Guided learning sequence** | Learning Path | Orders frames for learning | "Learning: Retention analytics" |
| **Metric, KPI, business object** | Concept + Business | Defines and contextualizes | "Customer Lifetime Value (CLV)" |
| **Decision, trade-off, choice** | Decision | Documents a choice and reasoning | "Decision: Use cohort analysis for Q2" |
| **Checklist, workflow, process** | Process | Structured repeatable activity | "Monthly cohort analysis process" |
| **Definitions, terminology** | Glossary | Indexed reference terms | "Analytics terminology glossary" |
| **Tool, integration, system** | Project | Larger structure with components | "Analytics Dashboard system" |
| **Bug, incident, learnings** | Incident + Lesson | Records what went wrong & lessons | "Churn spike Q1 2025: RCA & lessons" |

---

## Refactoring Patterns By Content Type

### PATTERN 1: Blog Post / Article

**Source:** Medium article, company blog, documentation page
**Duration:** 2,000-4,000 words
**Becomes:** 3-5 frames

**Example: "The Complete Guide to Customer Retention Metrics"**

**BEFORE (One 3,500-word article):**
- Introduction to retention
- Retention formula & calculation
- Cohort analysis for retention
- Retention by segment
- Tools & implementation
- Case study: SaaS retention

**AFTER (5 connected frames):**

```
FRAME 1: Concept-Customer-Retention
├─ What is retention?
├─ Why it matters
├─ Simple formula
└─ Common mistakes

FRAME 2: Technique-Calculate-Retention
├─ Step-by-step calculation
├─ Common pitfalls
├─ Tools to use
└─ Validation checks

FRAME 3: Concept-Cohort-Analysis
├─ What is cohort analysis?
├─ When to use it
├─ Real example
└─ [LINKS TO: Concept-Customer-Retention]

FRAME 4: Technique-Segment-Retention
├─ How to segment users
├─ Retention by segment
├─ Interpreting results
└─ [LINKS TO: Concept-Customer-Retention + Technique-Calculate-Retention]

FRAME 5: Learning-Path-Retention-Mastery
├─ Recommended reading order
├─ Why each frame matters
├─ Time commitment
└─ [INCLUDES: Frames 1-4]
```

**Link structure:**
- All lead with Concept-Customer-Retention (foundation)
- Techniques link to concepts they implement
- Learning Path ties them together

---

### PATTERN 2: Code Repository / Implementation

**Source:** GitHub repo, gist, code examples
**Scope:** Function, script, or small application
**Becomes:** 1 Project + 2-4 Implementation frames + 1-2 Concept frames

**Example: "Python script for customer segmentation"**

**BEFORE (GitHub repo with 3 Python files):**
```
segmentation/
├─ main.py          (RFM segmentation algorithm)
├─ data_loader.py   (Load customer data)
└─ viz.py           (Visualization charts)
```

**AFTER (5 connected frames):**

```
FRAME 1: Concept-RFM-Segmentation
├─ What is RFM analysis?
├─ Why it works
├─ Real example (e-commerce)
└─ When to use vs. not use

FRAME 2: Implementation-RFM-Python
├─ Working Python code
├─ Detailed comments
├─ Input/output examples
├─ [LINKS TO: Concept-RFM-Segmentation]

FRAME 3: Implementation-Customer-Data-Loader
├─ How to load customer data
├─ Data format expectations
├─ Error handling
└─ [LINKS TO: Implementation-RFM-Python]

FRAME 4: Implementation-RFM-Visualization
├─ Charting RFM results
├─ Matplotlib examples
├─ Interpreting visualizations
└─ [LINKS TO: Implementation-RFM-Python]

FRAME 5: Project-RFM-Segmentation-System
├─ Full project overview
├─ Components (data loader, RFM, viz)
├─ How they work together
└─ [INCLUDES: Frames 1-4]
```

**Link structure:**
- Project frame is the hub
- Implementation frames are spokes
- All implementations reference the Concept frame

---

### PATTERN 3: Personal Notes / Learning

**Source:** Your notes, learnings from a course, internal documentation
**Scope:** Unstructured observations
**Becomes:** 2-6 frames depending on depth

**Example: "My cohort analysis learnings"**

**BEFORE (Personal notes - unstructured):**
```
Cohort Analysis Notes

Learned this at analytics training. It's where you group users
by signup date and track them over time.

Example: We looked at 3 months of users:
- Jan cohort: 85% week 1 retention, 45% month 3
- Feb cohort: 82% week 1 retention, 48% month 3
- Mar cohort: 88% week 1 retention, 52% month 3

Interesting insight: March cohort sticking around longer.
Think our onboarding changes in Feb helped.

Also learned about cohort retention curves and how to interpret them.

Saw a good case study where a SaaS company improved retention
by improving onboarding. Could apply to our product.

Need to remember: Cohort analysis is different from funnel analysis.
Funnels track a single session flow. Cohorts track behavior over time.
```

**AFTER (4 connected frames):**

```
FRAME 1: Concept-Cohort-Analysis
├─ Definition and purpose
├─ When to use
├─ Real example (your data)
└─ Comparison to related techniques

FRAME 2: Technique-Interpret-Cohort-Curves
├─ How to read retention curves
├─ What patterns mean what
├─ Common interpretations
├─ [LINKS TO: Concept-Cohort-Analysis]

FRAME 3: Decision-Cohort-Analysis-Onboarding
├─ Decision: "Should we use cohorts to test onboarding?"
├─ Reasoning (your observation about March cohort)
├─ Success criteria
├─ [LINKS TO: Concept-Cohort-Analysis + Technique-Interpret-Cohort-Curves]

FRAME 4: Comparison-Cohort-vs-Funnel
├─ When to use each
├─ Trade-offs
├─ [LINKS TO: Concept-Cohort-Analysis]
```

---

### PATTERN 4: Research Paper / Academic Content

**Source:** Peer-reviewed paper, whitepaper, technical specification
**Complexity:** High
**Becomes:** 1-2 Concept frames + 1 Comparison frame + implementations

**Example: "Building Robust Machine Learning Models" (research paper)**

**AFTER (5 connected frames):**

```
FRAME 1: Concept-Model-Robustness
├─ What makes models robust?
├─ Why it matters
├─ Academic definition
├─ [SOURCED FROM: Research paper citation]

FRAME 2: Technique-Cross-Validation-Strategy
├─ Cross-validation approaches
├─ When to use each
├─ Step-by-step implementation guide
├─ [LINKS TO: Concept-Model-Robustness]

FRAME 3: Comparison-Validation-Approaches
├─ Hold-out validation vs. k-fold vs. stratified
├─ Trade-offs
├─ When to use each
├─ [LINKS TO: Concept-Model-Robustness]

FRAME 4: Implementation-Cross-Validation-Python
├─ sklearn cross_val_score example
├─ Working code with comments
├─ Interpreting results
└─ [LINKS TO: Technique-Cross-Validation-Strategy]

FRAME 5: Lesson-Model-Robustness-Key-Takeaways
├─ 3-5 key insights from the paper
├─ How to apply them
├─ Common mistakes in practice
└─ [LINKS TO: All above frames]
```

---

### PATTERN 5: Slide Deck / Presentation

**Source:** Conference talk, internal presentation, webinar
**Scope:** 20-40 slides
**Becomes:** 1 Learning Path + 5-8 Concept/Technique frames

**Example: "How to Improve Customer Retention" (30-slide presentation)**

**AFTER (8 connected frames):**

```
FRAME 1: Concept-Retention-Definition
│   (From Slide 1-5)

FRAME 2: Concept-Retention-Metrics
│   (From Slide 6-10)

FRAME 3: Technique-Measure-Retention
│   (From Slide 11-15)

FRAME 4: Comparison-Retention-Strategies
│   (From Slide 16-20)

FRAME 5: Technique-Improve-Onboarding
│   (From Slide 21-25)

FRAME 6: Lesson-Retention-Case-Studies
│   (From Slide 26-30: Real examples)

FRAME 7: Decision-Retention-Strategy-For-Us
│   (Your decision based on the presentation)

FRAME 8: Learning-Path-Retention-Mastery
│   └─ Ordered reading: 1→2→3→4→5→6→7
```

---

### PATTERN 6: Internal Documentation / Process

**Source:** Runbooks, wikis, internal guides
**Scope:** Step-by-step processes
**Becomes:** 1-2 Process frames + supporting Technique/Implementation frames

**Example: "Monthly Analytics Report Process"**

**AFTER (4 connected frames):**

```
FRAME 1: Process-Monthly-Analytics-Report
├─ Overview of the process
├─ Roles and responsibilities
├─ Timeline
└─ Quality checklist

FRAME 2: Technique-Generate-Retention-Report
├─ Specific SQL/tool steps
├─ Common pitfalls
├─ Validation
└─ [LINKS TO: Process-Monthly-Analytics-Report]

FRAME 3: Technique-Generate-Cohort-Report
├─ Specific SQL/tool steps
├─ Interpreting results
├─ [LINKS TO: Process-Monthly-Analytics-Report]

FRAME 4: Implementation-Analytics-Report-SQL
├─ Full SQL templates
├─ Parameter explanations
├─ Testing the queries
└─ [LINKS TO: Technique-Generate-Retention-Report + Technique-Generate-Cohort-Report]
```

---

### PATTERN 7: Open-Source Project Documentation

**Source:** GitHub README, contributing guide, architecture docs
**Scope:** Multi-page documentation
**Becomes:** 1 Project frame + 6-10 Implementation/Process frames

**Example: "Analytics Library Documentation"**

**AFTER (Project + 8 frames):**

```
FRAME 1: Project-Analytics-Library
├─ What is it?
├─ Components
├─ How to get started
└─ [CONTAINS: Frames 2-8]

FRAME 2: Concept-Analytics-Library-Purpose
├─ Design philosophy
├─ Use cases
├─ [LINKS TO: Project-Analytics-Library]

FRAME 3: Implementation-Installation
├─ Setup steps
├─ Dependencies
├─ Testing installation
└─ [LINKS TO: Project-Analytics-Library]

FRAME 4: Implementation-Basic-Usage
├─ Getting started example
├─ First analysis
├─ Output interpretation
└─ [LINKS TO: Implementation-Installation]

FRAME 5: Technique-Cohort-Analysis-With-Library
├─ Using library for cohorts
├─ Advanced parameters
├─ Performance tips
└─ [LINKS TO: Implementation-Basic-Usage]

FRAME 6: Technique-Segmentation-With-Library
├─ Using library for segmentation
├─ [LINKS TO: Implementation-Basic-Usage]

FRAME 7: Process-Contributing
├─ Development setup
├─ PR guidelines
├─ Testing requirements
└─ [LINKS TO: Project-Analytics-Library]

FRAME 8: Decision-When-To-Use-Library
├─ Is it right for your use case?
├─ Comparison to alternatives
└─ [LINKS TO: Concept-Analytics-Library-Purpose]
```

---

## Business Analytics Specific Patterns

### Metric Definition Pattern
**Content:** Business metric, KPI definition
**Becomes:** Concept + Business frame + optional Decision/Process frames

```
FRAME 1: Concept-Customer-Lifetime-Value
├─ What is CLV?
├─ Why it matters
├─ Formula
└─ Common variations

FRAME 2: Business-Customer-Lifetime-Value
├─ How we define CLV internally
├─ Calculation specifics
├─ Who owns this metric
├─ [LINKS TO: Concept-Customer-Lifetime-Value]

FRAME 3: Implementation-CLV-Calculation-SQL
├─ SQL implementation
├─ [LINKS TO: Concept-Customer-Lifetime-Value]

FRAME 4: Process-CLV-Reporting
├─ How we report CLV monthly
├─ [LINKS TO: Business-Customer-Lifetime-Value]
```

### Analysis Request Pattern
**Content:** "Can we analyze X?" request
**Becomes:** Decision frame + supporting Concept/Technique/Implementation frames

```
FRAME 1: Decision-Analyze-Churn-Drivers
├─ Question: What drives churn in our product?
├─ Approach: Cohort + segment analysis
├─ Success metrics
├─ Owner and timeline
└─ [LINKS TO: Technique-Cohort-Analysis, Technique-Segment-Analysis]

FRAME 2: Lesson-Churn-Analysis-Results
├─ What we found
├─ Top churn drivers
├─ Actions taken
└─ [LINKS TO: Decision-Analyze-Churn-Drivers]
```

### Dashboard Pattern
**Content:** New dashboard or analytics tool
**Becomes:** Project frame + Implementation frames + Process frame

```
FRAME 1: Project-Customer-Health-Dashboard
├─ Purpose and metrics
├─ Components
├─ How to use
└─ [CONTAINS: Frames 2-4]

FRAME 2: Implementation-Customer-Health-Dashboard-Setup
├─ How to build it in [tool]
├─ SQL/metrics definitions
├─ [LINKS TO: Project-Customer-Health-Dashboard]

FRAME 3: Technique-Interpret-Dashboard-Metrics
├─ What each metric means
├─ How to spot issues
├─ [LINKS TO: Project-Customer-Health-Dashboard]

FRAME 4: Process-Customer-Health-Review
├─ Weekly/monthly review process
├─ Who participates
├─ Decisions and actions
└─ [LINKS TO: Project-Customer-Health-Dashboard]
```

---

## Machine Learning ↔ Business Analytics Cross-Domain Pattern

**Content:** ML model for business use (e.g., churn prediction)
**Becomes:** Connected frames across both domains

```
ML DOMAIN:
├─ Concept-Churn-Prediction-Models
├─ Technique-Train-Churn-Model
└─ Implementation-Churn-Model-Code

BUSINESS DOMAIN:
├─ Concept-Customer-Churn
├─ Decision-Deploy-Churn-Model
└─ Process-Use-Churn-Predictions

CONNECTIONS:
├─ ML Concept → Business Concept (what's being modeled)
├─ ML Implementation → Business Technique (how to deploy)
├─ ML Results → Business Decision (what to do with predictions)
└─ Business Process ← ML Model (feeding predictions)
```

---

## Refactoring Checklist

When converting content to frames:

- [ ] **Identified all atomic ideas** - Each idea becomes a frame
- [ ] **Assigned templates correctly** - Used decision matrix to choose templates
- [ ] **Created prerequisites chain** - Frame A → B → C logical progression
- [ ] **Added business context** - Why does this matter? When to use?
- [ ] **Included real examples** - At least one concrete example per frame
- [ ] **Cited sources** - Original content attribution in kf-source
- [ ] **Tested in Obsidian** - Links work, graph view looks right
- [ ] **Verified completeness** - All required YAML fields filled
- [ ] **Connected to existing** - New frames link to already-existing frames in KOS
- [ ] **Named consistently** - Frame IDs follow convention

---

## Next Steps

1. **Choose your content** to refactor (blog post, code, notes)
2. **Use this guide** to determine template breakdown
3. **Create frames** using FRAME-CREATION-WALKTHROUGH.md
4. **Link them** using LINKING-STRATEGY.md
5. **Test in Obsidian** before submitting
6. **Commit and PR** to KOS

**Questions?** See LINKING-STRATEGY.md for graph patterns, or INGESTION-GUIDE.md for workflow.
