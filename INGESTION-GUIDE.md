# Content Ingestion Guide: From External Content to KOS Frames

## Overview

This guide walks you through the complete workflow for taking external content (blog posts, code, notes, research) and converting it into connected KOS frames.

**Workflow:** Collect → Analyze → Refactor → Create → Link → Test → Commit

---

## Phase 1: Collect

### Step 1A: Gather Source Material

Create a folder for your ingestion project:

```
ingestion-project-analytics/
├─ sources/
│  ├─ blog-retention-guide.md      (blog post)
│  ├─ cohort-analysis-script.py    (code)
│  ├─ my-notes.txt                 (personal notes)
│  └─ research-paper.pdf           (academic paper)
├─ analysis.txt                    (your breakdown)
└─ frames/                         (output folder)
```

### Step 1B: List All Atomic Ideas

Read through your source material and list every distinct idea:

**Example: "The Complete Guide to Cohort Analysis" blog post**

Raw list of ideas:
```
1. What cohort analysis is
2. Why it matters (retention tracking)
3. Cohort retention formula
4. Time-based cohorts (signup date)
5. Behavioral cohorts (user type)
6. Building a cohort chart step-by-step
7. Interpreting cohort retention curves
8. Cohort analysis vs. funnel analysis
9. Common mistakes in cohort analysis
10. SQL implementation
11. Tools that support cohorts
12. Real-world case studies
13. When NOT to use cohort analysis
14. Advanced: multi-level cohort analysis
```

---

## Phase 2: Analyze

### Step 2A: Map Ideas to Templates

For each idea, decide which KOS template it belongs in:

```
1. What cohort analysis is
   → Concept-Cohort-Analysis

2. Why it matters (retention tracking)
   → Part of Concept-Cohort-Analysis
   → Link to Concept-User-Retention

3. Cohort retention formula
   → Part of Technique-Calculate-Retention
   OR Concept-Cohort-Analysis

4. Time-based vs. behavioral cohorts
   → Comparison-Cohort-Types

5. Building a cohort chart step-by-step
   → Technique-Build-Cohort-Chart

6. Interpreting cohort retention curves
   → Technique-Interpret-Cohort-Curves

7. Cohort analysis vs. funnel analysis
   → Comparison-Cohort-vs-Funnel

8. Common mistakes in cohort analysis
   → Lesson-Cohort-Analysis-Mistakes

9. SQL implementation
   → Implementation-Cohort-SQL

10. Tools that support cohorts
    → Part of Comparison or Glossary

11. Real-world case studies
    → Decision frames or Lesson frames
    → Document what was learned

12. When NOT to use cohort analysis
    → Part of Comparison-Cohort-vs-Funnel

13. Advanced multi-level cohorts
    → Technique-Advanced-Cohort-Patterns
    → Links to Concept-Cohort-Analysis

14. Other tools
    → Glossary or tool-specific Implementation
```

**Result: 1 blog post → 9-11 frames**

### Step 2B: Identify Prerequisites

For each frame, determine what must be understood first:

```
Concept-Cohort-Analysis
  └─ Prerequisites: [Concept-User-Retention]

Technique-Build-Cohort-Chart
  └─ Prerequisites: [Concept-Cohort-Analysis]

Technique-Interpret-Cohort-Curves
  └─ Prerequisites: [Concept-Cohort-Analysis, Concept-Statistics-Basics]

Comparison-Cohort-vs-Funnel
  └─ Prerequisites: [Concept-Cohort-Analysis, Concept-Funnel-Analysis]

Implementation-Cohort-SQL
  └─ Prerequisites: [Technique-Build-Cohort-Chart, Concept-SQL-Basics]
```

### Step 2C: Create Link Map

Draw (or write) the graph structure:

```
Concept-User-Retention
  ↑
  ├─ Concept-Cohort-Analysis ← Entry point for cohort content
  │   ├─ Technique-Build-Cohort-Chart
  │   │   └─ Implementation-Cohort-SQL
  │   ├─ Technique-Interpret-Cohort-Curves
  │   ├─ Comparison-Cohort-vs-Funnel
  │   └─ Lesson-Cohort-Analysis-Mistakes
  │
  └─ Comparison-Cohort-Types
```

---

## Phase 3: Refactor

### Step 3A: Extract Content for Each Frame

Go through source material and pull out content for each frame:

**For: Concept-Cohort-Analysis**
```
FROM: Blog post, pages 1-3
EXTRACT:
- Definition of cohort analysis
- Why it matters (paragraphs 2-4)
- Real-world example (case study)
- When to use (use cases)
- Variations (time-based vs. behavioral)
```

**For: Technique-Build-Cohort-Chart**
```
FROM: Blog post, pages 4-6 + your experience
EXTRACT:
- Step-by-step process
- Screenshot/example
- Common pitfalls
- Tools you can use
```

### Step 3B: Create Content Snippets

Create a file for each frame with the raw extracted content:

```
# Frame: Concept-Cohort-Analysis
[Paste extracted content here, roughly organized]

# Frame: Technique-Build-Cohort-Chart
[Paste extracted content here, roughly organized]

# Frame: Technique-Interpret-Cohort-Curves
[Paste extracted content here, roughly organized]

... (rest of frames)
```

### Step 3C: Organize & Clean Content

For each frame's content:
1. Organize into logical sections
2. Remove duplication (if multiple sources cover the same thing)
3. Add your own insights and examples
4. Cite sources explicitly

**Example reorganization:**

```
BEFORE (Raw extraction):
"Cohort analysis is where you group users by something.
Usually signup date but could be anything. Then you track
them over time. The blog post from Mixpanel explained this
really well. I also learned about it in a class."

AFTER (Organized):
## Definition
Cohort analysis groups users by a shared characteristic
(typically signup date) and tracks their behavior over time.

## Why It Matters
- Understand if product changes improve retention
- Identify cohort-specific behaviors
- Spot trends (are newer cohorts stickier?)

## Sources
- Mixpanel Cohort Analysis Guide (https://...)
- Personal learning from analytics course
```

---

## Phase 4: Create

### Step 4A: Create Frame Files

For each analyzed frame, create the actual KOS file:

Create in your `frames/` folder:
```
frames/
├─ kf-concept-cohort-analysis.md
├─ kf-technique-build-cohort-chart.md
├─ kf-technique-interpret-cohort-curves.md
├─ kf-comparison-cohort-vs-funnel.md
├─ kf-implementation-cohort-sql.md
├─ kf-lesson-cohort-analysis-mistakes.md
├─ kf-comparison-cohort-types.md
└─ kf-learning-path-cohort-mastery.md
```

**Template for each file:**

```yaml
---
kf-id: concept-cohort-analysis-001
kf-slug: cohort-analysis-basics
kf-title: What is Cohort Analysis?
kf-author: Your Name
kf-created: 2026-03-31
kf-status: draft
kf-template: Concept
kf-tags: [cohort-analysis, analytics, retention]
kf-prerequisites: [concept-user-retention]
kf-version: 1.0
kf-visibility: public
kf-license: CC-BY-4.0
kf-source: |
  - Mixpanel Cohort Analysis Guide: https://help.mixpanel.com/
  - Internal analytics course
---

[Your organized content here, in Markdown]

## Related Frames

See also:
- [[technique-build-cohort-chart]] for implementation
- [[comparison-cohort-vs-funnel]] for alternatives
- [[concept-user-retention]] for retention fundamentals
```

### Step 4B: Fill in Required Fields

**Always include:**
- kf-id (unique, descriptive)
- kf-slug (human-readable)
- kf-title
- kf-author (you)
- kf-created (today)
- kf-status (draft)
- kf-template
- kf-tags (4-6)
- kf-prerequisites (what must be known first)
- kf-source (where you got this content)

**Optional but recommended:**
- kf-version (1.0 for first version)
- kf-visibility (public/private)
- kf-license (CC-BY-4.0, MIT, etc.)

### Step 4C: Verify Completeness

For each frame, ask:
- [ ] Is the content clear and standalone?
- [ ] Are all terms defined or linked?
- [ ] Is there at least one example?
- [ ] Are sources cited?
- [ ] Is the length reasonable (800-2000 words)?

**Frame size guidelines:**
- Too short: < 300 words (expand or combine)
- Ideal: 500-1500 words (focused, complete, not overwhelming)
- Too long: > 3000 words (break into multiple frames)

---

## Phase 5: Link

### Step 5A: Create Prerequisites

For each frame, verify its prerequisites exist in KOS:

```yaml
# For: Technique-Build-Cohort-Chart
kf-prerequisites:
  - concept-cohort-analysis           # Must understand what cohorts are
  - concept-analytics-basics          # Basic analytics terminology
```

**If a prerequisite doesn't exist:**
- Option A: Create it (add to your ingestion project)
- Option B: Link to existing similar frame
- Option C: Remove if not truly necessary

### Step 5B: Add Related Frames

Link to related content:

```yaml
# Inline in markdown:
Learn [[concept-cohort-analysis]] first, then this technique.
Compare with [[comparison-cohort-vs-funnel]].
See [[lesson-cohort-analysis-mistakes]] to avoid pitfalls.
```

### Step 5C: Add to Learning Path (if appropriate)

If you have 5+ related frames, create a Learning Path:

```yaml
---
kf-id: lp-cohort-mastery
kf-slug: cohort-analysis-mastery
kf-title: Learning Path: Cohort Analysis Mastery
kf-author: Your Name
kf-created: 2026-03-31
kf-status: draft
kf-template: Learning Path
kf-tags: [learning-path, cohort-analysis, analytics]
---

## Recommended Sequence

### 1. Foundation (20 min)
[[concept-user-retention]] — Understand the metric being tracked.

### 2. Cohort Concept (15 min)
[[concept-cohort-analysis]] — What are cohorts and why they matter.

### 3. Building Cohorts (30 min)
[[technique-build-cohort-chart]] — Step-by-step how-to.

### 4. Interpreting Results (20 min)
[[technique-interpret-cohort-curves]] — What the data means.

### 5. Implementation (45 min)
[[implementation-cohort-sql]] — The SQL to automate this.

### 6. Comparisons (15 min)
[[comparison-cohort-vs-funnel]] — When to use alternatives.

### 7. Lessons (10 min)
[[lesson-cohort-analysis-mistakes]] — Learn from mistakes.

**Total time: ~2.5 hours**

## Next Steps
After completing this path:
- Try running your own cohort analysis on your product's data
- See [[learning-path-advanced-analytics]] for deeper topics
```

---

## Phase 6: Test

### Step 6A: Local Obsidian Testing

```bash
# 1. Copy your frames/ folder to your KOS vault
cp frames/* ~/path-to-kos-vault/

# 2. Open Obsidian
# 3. Verify all frames appear in vault

# 4. For each frame, test:
```

**Checklist:**
- [ ] Frame appears in Obsidian file list
- [ ] YAML frontmatter is valid (no red errors)
- [ ] All inline links [[...]] are recognized (not red)
- [ ] Prerequisites frames exist
- [ ] Related frame links work
- [ ] Graph view shows connections
- [ ] Markdown renders properly
- [ ] No typos or broken formatting

### Step 6B: Graph Visualization

In Obsidian:
1. Open Graph View (Cmd/Ctrl + G)
2. Verify:
   - New frames are visible
   - Prerequisites form a DAG (Directed Acyclic Graph)
   - No circular dependencies
   - Frames aren't isolated (unless intentionally)

### Step 6C: Validate YAML

Run a simple validation:

```bash
# Check YAML syntax (if you have Python installed)
python3 -c "
import yaml
import os
for file in os.listdir('frames'):
    if file.endswith('.md'):
        with open(f'frames/{file}') as f:
            content = f.read()
            yaml_part = content.split('---')[1]
            try:
                yaml.safe_load(yaml_part)
                print(f'✓ {file}')
            except yaml.YAMLError as e:
                print(f'✗ {file}: {e}')
"
```

---

## Phase 7: Commit & Share

### Step 7A: Organize for GitHub

Create proper directory structure:

```
your-fork/
└─ knowledge-frames/
   ├─ analytics/
   │  ├─ kf-concept-cohort-analysis.md
   │  ├─ kf-technique-build-cohort-chart.md
   │  ├─ kf-technique-interpret-cohort-curves.md
   │  ├─ kf-implementation-cohort-sql.md
   │  └─ ...
   └─ machine-learning/
      ├─ kf-concept-classification.md
      └─ ...
```

### Step 7B: Create Git Commit

```bash
git add knowledge-frames/analytics/*
git commit -m "Add: Cohort Analysis Knowledge Frames

- concept-cohort-analysis: Foundation and use cases
- technique-build-cohort-chart: Step-by-step implementation
- technique-interpret-cohort-curves: Reading and interpreting results
- comparison-cohort-vs-funnel: When to use each approach
- implementation-cohort-sql: SQL implementation
- lesson-cohort-analysis-mistakes: Common pitfalls
- comparison-cohort-types: Time-based vs behavioral cohorts
- learning-path-cohort-mastery: Guided learning sequence

All frames are linked and tested in Obsidian.
Source: Blog post (Mixpanel) + internal analytics course
License: CC-BY-4.0 (with attribution)

Closes: #[issue-number]"
```

### Step 7C: Open Pull Request

```bash
git push origin feature/cohort-frames
# Then open PR on GitHub with detailed description
```

**PR template:**
```markdown
## Summary
Added 8 cohort analysis frames covering theory, practice, and comparison.

## Frames Added
- [ ] concept-cohort-analysis
- [ ] technique-build-cohort-chart
- [ ] technique-interpret-cohort-curves
- [ ] comparison-cohort-vs-funnel
- [ ] implementation-cohort-sql
- [ ] lesson-cohort-analysis-mistakes
- [ ] comparison-cohort-types
- [ ] learning-path-cohort-mastery

## Testing
- [x] Tested in Obsidian (all links verified)
- [x] Graph view connections verified
- [x] YAML syntax validated
- [x] No circular dependencies
- [x] Prerequisites exist

## Sources
- Mixpanel Cohort Analysis Guide
- Internal analytics course

## Questions/Notes
[Any notes for reviewers]
```

---

## Bulk Ingestion Workflow (For 50+ Frames)

If you're ingesting a large amount of content:

### 1. Create Inventory
```csv
Content,Type,Estimated Frames,Owner,Due Date
analytics-book.pdf,Book,30,You,2026-04-15
python-course,Course,20,You,2026-04-30
internal-wiki,Docs,40,Team,2026-05-15
```

### 2. Batch by Domain
- All analytics content first
- Then ML content
- Then business content

### 3. Stagger PRs
- Don't submit all 100 frames at once
- 8-12 frames per PR
- 3-5 PRs across 2-3 weeks
- Allows for feedback and iteration

### 4. Create Templates
For each domain, standardize:
- kf-id naming convention
- kf-tags taxonomy
- prerequisite patterns
- documentation style

### 5. Automate ID Generation
```bash
#!/bin/bash
# generate-kf-id.sh
DOMAIN=$1
COUNT=$2
for i in $(seq 1 $COUNT); do
    ID="${DOMAIN}-$(printf '%03d' $i)"
    echo "$ID"
done
```

---

## Business Analytics Specific Ingestion

### Common Analytics Content Sources

1. **Metric Definitions**
   - Internal wiki articles
   - Analytics documentation
   - → Concept + Business frames

2. **Analysis Requests**
   - Slack conversations
   - Email chains
   - → Decision + Lesson frames

3. **Dashboard Implementations**
   - BI tool documentation
   - SQL queries
   - → Project + Implementation frames

4. **Process Documentation**
   - Runbooks
   - SOPs
   - → Process + Technique frames

### Example: Ingesting "Customer Health Dashboard"

**Source material:**
- Dashboard screenshot
- SQL queries (3 queries)
- Process: "How we review customer health weekly"
- Dashboard components documented

**Becomes:**
```
├─ Project-Customer-Health-Dashboard
├─ Concept-Customer-Health-Signals
├─ Implementation-Customer-Health-Dashboard-Setup
├─ Implementation-Health-Metrics-SQL
├─ Technique-Interpret-Health-Dashboard
├─ Process-Weekly-Health-Review
└─ Learning-Path-Customer-Health-Operations
```

---

## Checklist: Before You Submit

- [ ] **All frames created** with required YAML fields
- [ ] **Tested in Obsidian** (no red links, graph looks right)
- [ ] **Sources cited** (kf-source filled)
- [ ] **Inline links tested** ([[frame-slug]] all work)
- [ ] **Prerequisites verified** (all exist or will be added)
- [ ] **No circular deps** (A→B→C, not A→B→A)
- [ ] **Frames aren't too long** (< 2000 words each)
- [ ] **YAML valid** (no syntax errors)
- [ ] **Consistent naming** (all follow kf-id pattern)
- [ ] **Learning path created** (if 5+ related frames)
- [ ] **Git commit message clear** (describes what was added)

---

## Next Steps

1. **Choose your source material** (blog, course, code, docs)
2. **Follow Phase 1-7** step by step
3. **Create and test** your frames locally
4. **Get feedback** from community via PR
5. **Iterate** based on suggestions
6. **Merge** and celebrate your contribution!

See also:
- FRAME-CREATION-WALKTHROUGH.md (frame creation details)
- REFACTORING-TEMPLATES.md (template selection)
- LINKING-STRATEGY.md (graph structure)
- QUALITY-CHECKLIST.md (validation)
