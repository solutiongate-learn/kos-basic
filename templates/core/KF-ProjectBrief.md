---
# ═══════════════════════════════════════════════════════
# KNOWLEDGE OPERATING SYSTEM — Project Brief Template
# Version: 1.0.0 | Domain: Project Management / Any
# ═══════════════════════════════════════════════════════

# ── IDENTITY (REQUIRED) ──────────────────────────────────
kf-id: "KF-XXXXXX-0000000000"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

# ── TEMPLATE ─────────────────────────────────────────────
kf-template: "project-brief"
kf-template-version: "1.0.0"

# ── CONTENT METADATA (REQUIRED) ──────────────────────────
kf-title: "Project: [Project Name]"
kf-created: null
kf-author: "your-username"
kf-status: "draft"                      # draft | review | approved | active | completed | archived

# ── VISIBILITY ───────────────────────────────────────────
kf-visibility: "private"

# ── CLASSIFICATION (REQUIRED: minimum 4 tags) ────────────
kf-domain: "projects"
kf-category: "project-management"
kf-tags:
  - "#project#management#name"          # Replace 'name' with project name
  - "#status#draft"
  - "#priority#medium"                  # low | medium | high | critical
  - "#phase#initiation"                 # initiation | planning | execution | closing
  # Add more tags up to 50

# ── RELATIONSHIPS ─────────────────────────────────────────
kf-links: []
kf-references: []                       # Link to related frames (decisions, meeting minutes, tasks)

# ── INTERACTION ──────────────────────────────────────────
kf-rating: null
kf-summary: null

# ── TEMPLATE-SPECIFIC PROPERTIES ─────────────────────────
kf-properties:
  project-code: null                    # Unique project identifier (e.g. PRJ-2026-001)
  project-type: null                    # internal | external | research | infrastructure | product
  start-date: null                      # ISO date: YYYY-MM-DD
  end-date: null                        # ISO date: YYYY-MM-DD
  planned-duration-weeks: null          # Number of weeks
  priority: "medium"                    # low | medium | high | critical
  owner: null                           # Project owner name/username
  sponsor: null                         # Executive sponsor
  team-size: null                       # Number of team members
  budget-range: null                    # small (<10K) | medium (10K-100K) | large (>100K)
  budget-currency: "USD"
  primary-stakeholders: []              # List of stakeholder names/roles
  success-criteria: []                  # List of measurable outcomes
  constraints: []                       # Time | Budget | Resource | Technical constraints
  assumptions: []                       # What we're assuming to be true
  risks: []                             # Top risks (link to risk frames via kf-references)
  dependencies: []                      # KF-IDs of frames this project depends on
  deliverables: []                      # List of main deliverables

# ── STATUS WORKFLOW ───────────────────────────────────────
# draft → review → approved → active → completed → archived
---

## Project Overview

<!--
  What is this project? Write 2-3 sentences that anyone in the organisation
  can understand. Avoid jargon. Focus on the outcome, not the activity.
-->

[What this project does and why it exists]

## Problem Statement

<!--
  What specific problem does this project solve?
  Be precise. A well-defined problem is half the solution.
-->

**Current state:** [What is happening now that needs to change]

**Desired state:** [What we want to happen after this project]

**Impact of inaction:** [What happens if we do nothing]

## Objectives

<!-- SMART objectives: Specific, Measurable, Achievable, Relevant, Time-bound -->

1. [Objective 1 — measurable, time-bound]
2. [Objective 2 — measurable, time-bound]
3. [Objective 3 — measurable, time-bound]

## Scope

### In Scope
- [What this project will deliver]
- [Feature / work item]

### Out of Scope
- [What this project explicitly will NOT do]
- [Work deferred to a future project]

## Approach

<!-- How will this project be executed? Methods, phases, key decisions. -->

[High-level approach and methodology]

## Timeline

| Phase | Start | End | Milestone |
|-------|-------|-----|-----------|
| Initiation | YYYY-MM-DD | YYYY-MM-DD | Brief approved |
| Planning | YYYY-MM-DD | YYYY-MM-DD | Plan signed off |
| Execution | YYYY-MM-DD | YYYY-MM-DD | [Key delivery] |
| Closing | YYYY-MM-DD | YYYY-MM-DD | Project closed |

## Resource Requirements

| Resource | Type | Effort (days) | Notes |
|----------|------|---------------|-------|
| [Name/Role] | Human | [N] | [Context] |
| [Tool/Platform] | Technology | - | [Context] |

## Risk Summary

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|-----------|
| [Risk 1] | High/Med/Low | High/Med/Low | [Action] |

## Approvals Required

- [ ] [Approver 1 — Role]
- [ ] [Approver 2 — Role]

---
*Knowledge Frame — [kf-title] — KOS v1.0*
