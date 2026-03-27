---
# ═══════════════════════════════════════════════════════
# KNOWLEDGE OPERATING SYSTEM — Decision Log Template
# Version: 1.0.0 | Domain: Governance / Management / Any
# ═══════════════════════════════════════════════════════
#
# CRITICAL: Decision Logs are among the most important frames to
# make immutable. A decision, once published, should NEVER be edited.
# If the decision changes, create a NEW frame with kf-parent-id
# pointing here, explaining what changed and why.

# ── IDENTITY (REQUIRED) ──────────────────────────────────
kf-id: "KF-XXXXXX-0000000000"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

# ── TEMPLATE ─────────────────────────────────────────────
kf-template: "decision-log"
kf-template-version: "1.0.0"

# ── CONTENT METADATA (REQUIRED) ──────────────────────────
kf-title: "Decision: [Decision Title]"
kf-created: null
kf-author: "your-username"
kf-status: "draft"                      # draft | under-review | decided | implemented | reversed

# ── VISIBILITY ───────────────────────────────────────────
kf-visibility: "private"

# ── CLASSIFICATION (REQUIRED: minimum 4 tags) ────────────
kf-domain: "governance"
kf-category: "decisions"
kf-tags:
  - "#decision#governance#topic"
  - "#risk-level#medium"                # low | medium | high | critical
  - "#decision-type#strategic"          # strategic | operational | tactical | technical
  - "#status#draft"
  # Add more tags up to 50

# ── RELATIONSHIPS ─────────────────────────────────────────
kf-links: []
kf-references: []                       # Link to project briefs, research notes, or related decisions

# ── INTERACTION ──────────────────────────────────────────
kf-rating: null
kf-summary: null

# ── TEMPLATE-SPECIFIC PROPERTIES ─────────────────────────
kf-properties:
  decision-date: null                   # YYYY-MM-DD when the decision was made
  decision-by: null                     # Who made the decision (role/name)
  decision-type: null                   # strategic | operational | tactical | technical | financial
  urgency: null                         # routine | time-sensitive | urgent | crisis
  risk-level: null                      # low | medium | high | critical
  reversibility: null                   # irreversible | costly-to-reverse | easily-reversed
  stakeholders: []                      # Who was consulted / informed
  options-considered: []                # List of options that were evaluated
  chosen-option: null                   # The option that was selected
  rationale: null                       # One-line reason for the chosen option
  implementation-owner: null            # Who is responsible for implementing
  review-date: null                     # YYYY-MM-DD: when this decision should be reviewed
  success-metric: null                  # How will we know this decision was right?
  related-decisions: []                 # KF-IDs of related or preceding decisions

# ── STATUS WORKFLOW ───────────────────────────────────────
# draft → under-review → decided → implemented → reversed
# "decided" = IMMUTABLE. Create new frame with parent-id to reverse/update.
---

## Decision Summary

<!-- One clear sentence: What was decided? -->

> **Decision:** [What was decided, in one precise sentence]

**Decision date:** YYYY-MM-DD
**Decided by:** [Name / Role]
**Status:** [Draft / Decided / Implemented]

## Context

<!--
  What situation forced this decision?
  What would happen if no decision was made?
  Provide enough context that someone reading this in 5 years understands why.
-->

[Background and context leading to this decision]

## Problem / Question Being Decided

<!-- Frame the decision as a question. E.g. "Which database should we use for the analytics pipeline?" -->

**Question:** [The specific question this decision answers]

**Constraints:** [Time, budget, technical, or organisational constraints that limited options]

## Options Considered

### Option 1: [Name]
- **Description:** [Brief description]
- **Pros:** [Benefits]
- **Cons:** [Drawbacks]
- **Estimated cost/effort:** [If applicable]

### Option 2: [Name]
- **Description:** [Brief description]
- **Pros:** [Benefits]
- **Cons:** [Drawbacks]
- **Estimated cost/effort:** [If applicable]

### Option 3: [Name] *(if applicable)*
- **Description:** [Brief description]
- **Pros:** [Benefits]
- **Cons:** [Drawbacks]

## Decision & Rationale

**Chosen option:** [Option Name]

**Primary reason:** [The single most important reason for this choice]

**Supporting reasons:**
1. [Reason 1]
2. [Reason 2]
3. [Reason 3]

**What we are NOT doing and why:** [Explicitly state what was rejected and the reason]

## Risks & Mitigations

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|-----------|
| [Risk 1] | H/M/L | H/M/L | [Action] |

## Implementation

**Owner:** [Name / Role responsible for implementing]
**Target date:** YYYY-MM-DD
**Success metric:** [How we'll know the decision was implemented correctly and successfully]

## Review

**Review date:** YYYY-MM-DD
**Review criteria:** [What will be assessed at review to determine if decision was correct]

---
*Knowledge Frame — [kf-title] — KOS v1.0 | Once published, this frame is immutable.*
