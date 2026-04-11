# Knowledge Frame Creation Walkthrough

## Overview

This guide walks you through creating your first knowledge frame step-by-step. By the end, you'll have a complete, well-linked frame ready to commit to KOS.

**Time:** 20-30 minutes for your first frame. Subsequent frames get faster.

---

## Step 1: Choose Your Content

**What can become a frame?**
- An idea, concept, or principle (→ Concept template)
- A how-to or step-by-step guide (→ Technique template)
- Working code or implementation (→ Implementation template)
- A comparison between approaches (→ Comparison template)
- A structured learning sequence (→ Learning Path template)
- A tool, process, or workflow (→ Process template)
- A business metric, customer, or decision (→ Business template)

**Examples:**
- Blog post: "5 Ways to Optimize SQL Queries" → Break into Concept + 5 Technique frames
- Your notes: "How we use cohort analysis" → Technique frame
- Code snippet: "Python script for customer segmentation" → Implementation frame
- Business question: "What's the difference between retention and churn?" → Comparison frame

**Key principle:** ONE idea per frame. Not "everything I know about analytics" in one frame.

---

## Step 2: Determine the Right Template

**Decision tree:**

```
What are you capturing?

├─ A principle, definition, or theory
│  └─ USE: Concept template
│     (e.g., "What is cohort analysis?")
│
├─ A step-by-step process or technique
│  └─ USE: Technique template
│     (e.g., "How to build a cohort retention chart")
│
├─ Working code, implementation, or hands-on example
│  └─ USE: Implementation template
│     (e.g., "SQL code for customer cohorts")
│
├─ A comparison or trade-off analysis
│  └─ USE: Comparison template
│     (e.g., "Cohort vs Funnel analysis")
│
├─ A guided learning sequence
│  └─ USE: Learning Path template
│     (e.g., "From zero to cohort analysis expert")
│
├─ A repeatable process, workflow, or checklist
│  └─ USE: Process template
│     (e.g., "Monthly cohort analysis process")
│
├─ A business object (customer, metric, decision, product)
│  └─ USE: Business template
│     (e.g., "Customer Lifetime Value" as business metric)
│
└─ Something else?
   └─ USE: Glossary, Implementation, or custom template
```

**For business analytics specifically:**
- **Cohort Analysis** = Concept frame (what it is) + Technique frame (how to do it)
- **Retention Metric** = Concept frame + Decision frame (how we use it)
- **Churn Report** = Process frame (how to generate it) + Implementation frame (the SQL)

---

## Step 3: Gather Information

Create a simple outline with:
1. **What is this?** (1-2 sentence definition)
2. **Why does it matter?** (Context, use case)
3. **How do I understand it?** (Examples, analogies)
4. **What comes before?** (Prerequisites)
5. **What comes after?** (Related topics)
6. **Where did this come from?** (Source attribution)

**Example outline for "Cohort Analysis":**
```
What: Grouping customers by signup date/shared characteristic
Why: Understand how user behavior changes over time
How: Chart retention by cohort, compare cohorts side-by-side
Before: Understanding user retention metrics
After: Churn analysis, segmentation strategies
Source: Our internal analytics wiki + Mixpanel docs
```

---

## Step 4: Create the Frame File

**Copy this template and fill it in:**

```yaml
---
kf-id: concept-cohort-analysis-001
kf-slug: cohort-analysis-basics
kf-title: What is Cohort Analysis?
kf-author: Your Name
kf-created: 2026-03-31
kf-status: draft
kf-template: Concept
kf-tags: [analytics, cohort-analysis, retention, business-metrics]
kf-prerequisites: [concept-user-retention-001]
kf-version: 1.0
kf-visibility: public
kf-license: CC-BY-4.0
---

## Definition

Cohort analysis is a behavioral analytics technique that groups users who share a common characteristic or experience within a defined time period (typically signup date). You then track how that group behaves over time.

**Simple example:** Compare all users who signed up in January vs. February. Track their retention week-by-week. Do Jan signups stick around longer than Feb signups? Why?

## Why It Matters

- **Understand product fit:** Are early users stickier than recent users?
- **Spot trends:** Is each new cohort stickier or stickier? (Improving or declining?)
- **Segment analysis:** Different cohorts may have different behavior
- **Measure improvements:** Did our onboarding change increase retention?

## Real-World Example: SaaS Company

| Cohort (Signup Month) | Week 1 Retention | Week 4 Retention | Week 12 Retention |
|----------------------|-----------------|-----------------|-------------------|
| Jan 2025            | 85%            | 60%             | 45%              |
| Feb 2025            | 82%            | 62%             | 48%              |
| Mar 2025            | 88%            | 65%             | 52%              |

**Insight:** Retention improving each month → our product changes are working.

## When to Use Cohort Analysis

- **Timing question:** "Do early customers behave differently?"
- **Feature impact:** "Did our new onboarding improve retention?"
- **Seasonal patterns:** "Do summer signups have different behavior than winter?"
- **Segment comparison:** "Are enterprise customers stickier than self-serve?"

## Related Frames (Prerequisites & Next Steps)

- **Before:** Understanding [[concept-user-retention-001]] (what is retention?)
- **After:** [[technique-build-cohort-chart]], [[comparison-cohort-vs-funnel]], [[impl-cohort-sql]]

## Sources

- Mixpanel Cohort Analysis Guide: https://help.mixpanel.com/
- Our internal analytics handbook (confidential)
```

**Key things to fill in:**
- `kf-id`: Unique, lowercase-with-dashes, descriptive (you'll never change this)
- `kf-slug`: Human-readable URL-safe identifier
- `kf-title`: Searchable, clear title
- `kf-author`: You (will be immutable)
- `kf-created`: Today's date (immutable)
- `kf-status`: draft (until reviewed)
- `kf-template`: Which template this uses
- `kf-tags`: 4-6 searchable tags
- `kf-prerequisites`: Frames people should understand first
- `kf-tags`: Make discoverable by topic

---

## Step 5: Create Meaningful Links

**How to link to other frames:**

In your Markdown content, reference other frames like this:
```markdown
Before understanding this, read [[concept-user-retention-001]].

Then move on to [[technique-build-cohort-chart]] to see how to actually build one.

Compare this with [[comparison-cohort-vs-funnel]] to understand trade-offs.

For code implementation, see [[impl-cohort-sql]].
```

**In YAML metadata, use kf-prerequisites:**
```yaml
kf-prerequisites: [concept-user-retention-001, concept-analytics-basics-001]
```

**Link strategy:**
- **Prerequisites:** What must you know first?
- **Tags:** What topics does this relate to?
- **Related frames:** What comes next? What contradicts this?
- **Glossary links:** Define technical terms inline

---

## Step 6: Test in Obsidian

**Before submitting:**

1. Save the file to your KOS vault
2. Open Obsidian
3. Search for your frame (Cmd/Ctrl + P, type frame title)
4. Verify:
   - ✅ All links show up in the graph view
   - ✅ Prerequisites exist and link back
   - ✅ Tags are correct and consistent
   - ✅ Metadata reads cleanly
   - ✅ Markdown renders properly
   - ✅ Examples are clear

**What to look for:**
- Red links (broken references) = frame doesn't exist yet
- Missing prerequisites = learning path incomplete
- Isolated frames = needs more connections

---

## Step 7: Quality Checklist

Before you commit, verify:

- [ ] **One idea only:** This frame covers one concept, not five
- [ ] **Atomic:** Someone can understand this without reading 10 other frames (though prerequisites help)
- [ ] **Well-titled:** Title is searchable and describes the content
- [ ] **Linked:** Has at least 1 prerequisite, 1-2 next steps
- [ ] **Exemplified:** Has a real example, code, or diagram
- [ ] **Sourced:** Attribution or source link provided
- [ ] **Complete:** All required YAML fields filled
- [ ] **Scanned:** Read through for typos, clarity, logic flow
- [ ] **Tested in Obsidian:** Links work, graph view shows connections

---

## Before/After Example: Business Analytics

### BEFORE (Raw Notes)

```
Cohort analysis notes from yesterday:

Cohort analysis is where you group users by when they signed up and
track how they behave over time. Really useful for understanding retention.

I read about it in the Mixpanel docs. Also saw a great example on their blog
where they showed how SaaS companies use it.

We should do more cohort analysis internally. Could help us understand
if our onboarding changes actually improved retention.

Compare this to funnel analysis which is different.

SQL to do this:
SELECT signup_month, COUNT(*) as users
FROM users
GROUP BY signup_month
```

### AFTER (KOS Frames)

**Frame 1: Concept-Cohort-Analysis**
- What it is, why it matters
- Real example
- Links to prerequisites

**Frame 2: Technique-Build-Cohort-Chart**
- Step-by-step how to build one
- Common mistakes
- Links to Concept frame + SQL implementation

**Frame 3: Comparison-Cohort-vs-Funnel**
- When to use each
- Trade-offs
- Links to both concept frames

**Frame 4: Implementation-Cohort-SQL**
- Working SQL code
- Commented explanations
- Links to Technique frame

**Frame 5: Decision-Cohort-Analysis-For-Onboarding**
- Decision: "Should we use cohorts to measure onboarding?"
- Reasoning, success criteria
- Links to Concept + Comparison frames

Result: One paragraph of notes becomes **5 linked frames** that teach cohort analysis end-to-end and show exactly how/why to use it.

---

## Common Mistakes (And How to Fix Them)

### ❌ Mistake 1: Too Much in One Frame
**Problem:** "The Complete Guide to Analytics" (3,000 words)
**Fix:** Break it into atomic frames:
- Concept-Analytics-Basics
- Concept-Descriptive-Analytics
- Concept-Predictive-Analytics
- Concept-Prescriptive-Analytics
- Learning-Path-Analytics-Fundamentals (ties them together)

### ❌ Mistake 2: No Links to Other Frames
**Problem:** Frame stands alone, isolated in the graph
**Fix:** Ask yourself:
- "What must someone know first?"  → Add to kf-prerequisites
- "What comes next?"  → Add related frame links
- "What contradicts this?"  → Create Comparison frame

### ❌ Mistake 3: Copied Without Attribution
**Problem:** Text from blog post without source
**Fix:** Always cite
```yaml
kf-source: https://mixpanel.com/blog/cohort-analysis-guide
kf-author: "You (adapted from Mixpanel)"
```

### ❌ Mistake 4: Vague Titles
**Bad:** "Analytics Stuff", "How to Do Things"
**Good:** "Cohort Analysis for Retention Metrics", "SQL Implementation: Customer Cohorts"

### ❌ Mistake 5: Too Many Prerequisites
**Problem:** Frame A needs B, B needs C, C needs D, D needs E (5-step chain)
**Fix:**
- Check if prerequisites are truly necessary
- Use Learning Path frames to guide people through chains
- Add cross-links showing alternative paths

---

## Next Steps

Once you've created your first frame:

1. **Commit locally:** `git add frame-file.md && git commit -m "Add: [Frame Title]"`
2. **Push to your fork:** `git push origin main`
3. **Open a PR:** Request to merge into KOS main
4. **Gather feedback:** Community reviews and suggests improvements
5. **Iterate:** Update based on feedback
6. **Merge:** Your frame becomes official part of KOS

---

## Quick Reference: Template Fields Explained

| Field | Required? | Description | Example |
|-------|-----------|-------------|---------|
| `kf-id` | ✅ | Unique, immutable identifier | `concept-cohort-001` |
| `kf-slug` | ✅ | Human-readable, URL-safe | `cohort-analysis` |
| `kf-title` | ✅ | Searchable title | `What is Cohort Analysis?` |
| `kf-author` | ✅ | Original creator (immutable) | `Your Name` |
| `kf-created` | ✅ | Creation date (immutable) | `2026-03-31` |
| `kf-status` | ✅ | draft/review/published/archived | `draft` |
| `kf-template` | ✅ | Template type used | `Concept` |
| `kf-tags` | ✅ | 4-6 searchable keywords | `[analytics, cohort, retention]` |
| `kf-prerequisites` | ❓ | Frames to understand first | `[concept-retention-001]` |
| `kf-version` | ❓ | Version number | `1.0` |
| `kf-visibility` | ❓ | public/private/team | `public` |
| `kf-license` | ❓ | License type | `CC-BY-4.0` |

**Pro tip:** Fill in all fields from the start. It takes 2 minutes and prevents forgotten metadata.

---

## You're Ready!

Create your frame, test it in Obsidian, and share it. The community will help refine it. Every frame you create makes KOS more useful for everyone.

**Questions?** Check LINKING-STRATEGY.md, REFACTORING-TEMPLATES.md, or ask in the GitHub discussions.
