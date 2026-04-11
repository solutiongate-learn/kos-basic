# Linking Strategy: Creating Meaningful Knowledge Graph Connections

## Overview

The power of KOS comes from **how frames connect to each other**, not from individual frames. This guide shows you how to create meaningful links that form a coherent knowledge graph.

**Core principle:** Links answer a question: "Why does this matter?" "What must I know first?" "What comes next?"

---

## The Four Types of Links in KOS

### 1. Prerequisites (kf-prerequisites)
**Meaning:** "You must understand these frames first"
**When to use:** Foundation knowledge
**Analogy:** Learning math: algebra → geometry → calculus

**Example: Cohort Analysis Learning Path**
```
To understand: Technique-Build-Cohort-Chart
You need:     [concept-user-retention, concept-analytics-basics]

To understand: Technique-Interpret-Cohort-Curves
You need:     [concept-cohort-analysis, concept-statistics-basics]
```

**Business Analytics Example:**
```yaml
# Frame: Technique-Improve-Retention-With-Cohorts
kf-prerequisites:
  - concept-cohort-analysis
  - concept-user-retention
  - concept-statistical-significance
```

**ML + Analytics Example:**
```yaml
# Frame: Technique-Deploy-Churn-Model
kf-prerequisites:
  - concept-churn-prediction
  - implementation-churn-model-code
  - concept-model-performance-metrics
```

### 2. Tags (kf-tags)
**Meaning:** "This frame relates to these topics"
**When to use:** Searching, discovering related content
**Analogy:** Labels on a filing cabinet

**Example: Cohort Analysis Tags**
```yaml
kf-tags: [analytics, cohort-analysis, retention, product-metrics, business]
```

**Business Analytics Tags Taxonomy:**
```
Primary Topics:
- analytics
- metrics
- retention
- churn
- segmentation
- forecasting

Business Functions:
- product
- sales
- marketing
- customer-success
- growth

Technical:
- sql
- python
- statistics
- visualization
```

**ML Domain Tags:**
```
- machine-learning
- classification
- prediction
- churn-prediction
- customer-lifetime-value
- model-evaluation
```

### 3. Inline Links (in Markdown content)
**Meaning:** "This is related to that frame"
**When to use:** Reference in explanations
**Format:** `[[frame-slug-name]]`

**Example:**
```markdown
## Related Concepts

Before diving into this technique, understand [[concept-cohort-analysis]].
This is the ML implementation of [[concept-churn-prediction]].
Compare this with [[comparison-cohort-vs-funnel]].

For more on metrics, see [[concept-user-retention]].
```

### 4. Optional Related/Contradicts Fields
**Meaning:** Explicit relationships
**When to use:** Strong connections that deserve prominence

**Example YAML:**
```yaml
kf-related-frames:
  - concept-user-retention
  - technique-segment-analysis

kf-contradicts-frame:
  - comparison-funnel-analysis  # Explicitly different approach

kf-extends-frame:
  - concept-cohort-analysis  # This is a deeper dive
```

---

## Link Patterns: Common Structures

### Pattern 1: Foundation → Application → Implementation

**Use case:** Teaching progression from theory to practice

```
concept-cohort-analysis
  ↑ (prerequisite)
  │
technique-build-cohort-chart
  ↑ (prerequisite)
  │
implementation-cohort-sql
```

**In YAML:**
```yaml
# Frame: concept-cohort-analysis
kf-tags: [cohort-analysis, analytics]
kf-related-frames: [technique-build-cohort-chart]

# Frame: technique-build-cohort-chart
kf-prerequisites: [concept-cohort-analysis]
kf-related-frames: [implementation-cohort-sql]
kf-tags: [cohort-analysis, analytics, technique]

# Frame: implementation-cohort-sql
kf-prerequisites: [technique-build-cohort-chart]
kf-tags: [cohort-analysis, sql, implementation]
```

**In Markdown:**
```markdown
# Technique: Build a Cohort Chart

First, understand [[concept-cohort-analysis]].

Now that you understand cohorts, here's how to build one:

[steps...]

For the actual SQL, see [[implementation-cohort-sql]].
```

---

### Pattern 2: Concept Hub with Multiple Techniques

**Use case:** One idea with multiple ways to implement it

```
        concept-retention
        ↑        ↑         ↑
        │        │         │
technique-cohort  technique-segment  technique-behavioral
        │        │         │
        ↓        ↓         ↓
    impl-sql  impl-python  impl-javascript
```

**In YAML:**
```yaml
# Frame: concept-user-retention
kf-tags: [retention, analytics, metrics]
kf-related-frames:
  - technique-cohort-analysis
  - technique-segment-analysis
  - technique-behavioral-analysis

# Frame: technique-cohort-analysis
kf-prerequisites: [concept-user-retention]
kf-tags: [retention, analytics, technique]
kf-related-frames: [implementation-cohort-sql]

# Frame: technique-segment-analysis
kf-prerequisites: [concept-user-retention]
kf-tags: [retention, analytics, technique]
kf-related-frames: [implementation-segment-python]

# Similar for technique-behavioral-analysis...
```

---

### Pattern 3: Decision Point with Supporting Frames

**Use case:** Making a choice, showing reasoning

```
decision-use-cohort-analysis-for-onboarding
  ↑
  ├─ prerequisite: concept-cohort-analysis
  ├─ prerequisite: concept-user-retention
  ├─ related: comparison-cohort-vs-funnel
  └─ related: lesson-previous-cohort-analysis
```

**In YAML:**
```yaml
# Frame: decision-use-cohort-analysis-for-onboarding
kf-prerequisites:
  - concept-cohort-analysis
  - concept-user-retention
kf-related-frames:
  - comparison-cohort-vs-funnel
  - lesson-previous-cohort-analysis
kf-tags: [decision, cohort-analysis, onboarding, product]
```

**In Markdown:**
```markdown
# Decision: Use Cohort Analysis for Onboarding Metrics

## Context
We need to measure whether our new onboarding improves retention.

## Options Considered
- Cohort analysis (see [[comparison-cohort-vs-funnel]])
- Funnel analysis
- Behavioral analysis

## Reasoning
Understanding [[concept-cohort-analysis]] and [[concept-user-retention]],
we decided cohort analysis is best because:
[reasoning...]

## Decision
Use [[technique-build-cohort-chart]] to track onboarding cohorts monthly.

## Next Steps
Implement using [[implementation-cohort-sql]].
See also: [[lesson-previous-cohort-analysis]] for lessons from our 2024 cohort work.

## Outcome
[Results will be documented in a future frame...]
```

---

### Pattern 4: Learning Path (Orchestration Frame)

**Use case:** Guided sequence through related frames

```
learning-path-analytics-fundamentals
├─ 1. concept-analytics-basics
├─ 2. concept-user-retention
├─ 3. concept-cohort-analysis
├─ 4. technique-build-cohort-chart
├─ 5. implementation-cohort-sql
└─ 6. lesson-common-mistakes
```

**In YAML:**
```yaml
# Frame: learning-path-analytics-fundamentals
kf-template: Learning Path
kf-status: published
kf-tags: [learning-path, analytics, fundamentals]
kf-learning-sequence:
  - frame: concept-analytics-basics
    time: 15 minutes
    description: "Why analytics matters"
  - frame: concept-user-retention
    time: 20 minutes
    description: "Understanding retention metrics"
  - frame: concept-cohort-analysis
    time: 15 minutes
    description: "What is cohort analysis?"
  - frame: technique-build-cohort-chart
    time: 30 minutes
    description: "Building your first cohort chart"
  - frame: implementation-cohort-sql
    time: 45 minutes
    description: "SQL implementation"
  - frame: lesson-common-mistakes
    time: 10 minutes
    description: "What to watch out for"
```

**In Markdown:**
```markdown
# Learning Path: Analytics Fundamentals (2.5 hours)

This path guides you from zero to building your first analytics.

## Sequence

### 1. Why Analytics Matters (15 min)
[[concept-analytics-basics]] — Understand what analytics is and why it matters.

### 2. User Retention Concept (20 min)
[[concept-user-retention]] — Learn the most important product metric.

### 3. Cohort Analysis (15 min)
[[concept-cohort-analysis]] — Understand this powerful analysis technique.

### 4. Build Your First Cohort (30 min)
[[technique-build-cohort-chart]] — Hands-on walkthrough of creating one.

### 5. SQL Implementation (45 min)
[[implementation-cohort-sql]] — Actually write the query that generates cohorts.

### 6. Common Mistakes (10 min)
[[lesson-common-mistakes]] — Learn from others' errors.

## Outcomes

After completing this path, you will:
- Understand user retention and how to measure it
- Build cohort analyses to track retention over time
- Write the SQL to calculate cohorts automatically
- Know common pitfalls to avoid

## Next

Ready for more? Try [[learning-path-advanced-analytics]].
```

---

## ML + Business Analytics Cross-Domain Linking

**Key insight:** ML models have business applications. Link them together.

### Example: Churn Prediction

**ML Domain:**
```yaml
# Frame: concept-churn-prediction-models
kf-tags: [machine-learning, classification, churn-prediction]

# Frame: technique-train-churn-model
kf-prerequisites: [concept-classification-models, concept-model-evaluation]

# Frame: implementation-churn-model-sklearn
kf-prerequisites: [technique-train-churn-model]
```

**Business Domain:**
```yaml
# Frame: concept-customer-churn
kf-tags: [analytics, metrics, churn, customer-success]

# Frame: decision-deploy-churn-prediction-model
kf-prerequisites: [concept-customer-churn, concept-churn-prediction-models]

# Frame: process-churn-response-workflow
kf-prerequisites: [decision-deploy-churn-prediction-model]
```

**The Bridge:**
```yaml
# Frame: implementation-churn-model-deployment
kf-prerequisites:
  - implementation-churn-model-sklearn  # ML technical implementation
  - process-churn-response-workflow      # Business process
kf-tags: [churn-prediction, deployment, machine-learning, operations]
kf-description: |
  Deploy the churn model and integrate it into our customer response workflow.
  This bridges ML science with business operations.
```

**Graph visualization:**
```
concept-customer-churn (Business)
  ↑
  └── concept-churn-prediction-models (ML)
      └── technique-train-churn-model
          └── implementation-churn-model-sklearn
              └── implementation-churn-model-deployment ← The bridge
                  └── process-churn-response-workflow (Business)
```

---

## Linking Anti-Patterns (What NOT to Do)

### ❌ Anti-Pattern 1: Too Many Prerequisites
**Problem:**
```yaml
# Frame A needs B, B needs C, C needs D, D needs E
# Chain is too long: A→B→C→D→E→F
```

**Fix:** Create a Learning Path that guides through the chain, or reorganize prerequisites to be shallower.

### ❌ Anti-Pattern 2: Circular Dependencies
**Problem:**
```yaml
# Frame A requires B, B requires A
# This creates impossible prerequisites
```

**Fix:** Break the cycle. Usually one frame is foundational and shouldn't require the other.

### ❌ Anti-Pattern 3: Orphaned Frames
**Problem:**
```yaml
# Frame has no prerequisites and no related frames
# No one will ever discover it
```

**Fix:** Add tags, link from related concept frames, include in a Learning Path.

### ❌ Anti-Pattern 4: Vague Tags
**Problem:**
```yaml
kf-tags: [stuff, things, analytics, data]  # Too generic
```

**Fix:** Use specific, hierarchical tags that others can search for.

### ❌ Anti-Pattern 5: Dead Links
**Problem:**
```markdown
See [[concept-that-doesnt-exist]].
# This frame doesn't actually exist!
```

**Fix:** Test all links in Obsidian before submitting. Use validation scripts.

---

## Linking Checklist

Before you commit a frame, verify:

- [ ] **Prerequisites exist:** Every frame in kf-prerequisites actually exists
- [ ] **Hierarchy is logical:** A→B→C flows naturally (not backwards)
- [ ] **Not isolated:** Frame has at least 1 prerequisite OR 1 related frame OR tags
- [ ] **Depth is reasonable:** Prerequisite chain isn't longer than 5 frames
- [ ] **No circular deps:** No frame depends on something that depends on it
- [ ] **Tags are specific:** 4-6 tags, all searchable and relevant
- [ ] **Inline links tested:** All [[frame-slug]] links work in Obsidian
- [ ] **Related frames exist:** Every related-frame actually exists
- [ ] **Graph view looks good:** Open in Obsidian and verify connections visually

---

## Advanced: Graph Health Patterns

### Healthy Knowledge Graph Characteristics

✅ **Many branches from one concept**
```
concept-analytics (hub)
├─ technique-cohort-analysis
├─ technique-segment-analysis
├─ technique-funnel-analysis
└─ technique-ab-testing
```

✅ **Multiple paths to learning**
```
learning-path-fast (2 hours)
├─ concept-basics
├─ technique-basic
└─ implementation-basic

learning-path-comprehensive (8 hours)
├─ concept-basics
├─ concept-advanced
├─ technique-basic
├─ technique-advanced
├─ implementation-basic
└─ implementation-advanced
```

✅ **Cross-domain bridges**
```
ML domain ←→ Business domain
concept-model ←→ decision-deploy-model
implementation-train ←→ process-monitor-model
```

❌ **Graph anti-patterns**

❌ Long linear chains (A→B→C→D→E→F with no branches)
❌ Isolated clusters (set of frames with no external links)
❌ Heavy fan-in (20 frames all point to one concept, too much weight)
❌ No cross-domain bridges (separate graph islands for each topic)

---

## Creating Your Linking Strategy

When adding a new frame:

1. **Ask:** "What must people know before this?"
   → Add to kf-prerequisites

2. **Ask:** "What topics does this relate to?"
   → Add to kf-tags

3. **Ask:** "What comes next after this?"
   → Add to kf-related-frames or create inline [[links]]

4. **Ask:** "Does this belong in a learning path?"
   → Add to an existing learning path, or create one

5. **Ask:** "Does this bridge two domains (e.g., ML + Business)?"
   → Explicitly mark it as a bridge frame

6. **Test in Obsidian:**
   → Verify all links work, graph looks coherent

7. **Ask yourself:** "Would a new user be able to discover this frame?"
   → If no, add more links or tags

---

## Next Steps

1. When creating frames (see FRAME-CREATION-WALKTHROUGH.md), use this guide to inform linking
2. Use REFACTORING-TEMPLATES.md to understand which frames should connect
3. Test all links in Obsidian graph view before submitting
4. See INGESTION-GUIDE.md for bulk ingestion strategies

**Questions?** See COMMON-MISTAKES.md for more linking pitfalls, or QUALITY-CHECKLIST.md for validation.
