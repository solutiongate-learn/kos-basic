---
# ═══════════════════════════════════════════════════════
# KNOWLEDGE OPERATING SYSTEM — Task / Action Item Template
# Version: 1.0.0 | Domain: Productivity / Project Management
# ═══════════════════════════════════════════════════════
#
# This template is designed for individual tasks and action items.
# For a collection of tasks in a project, create a Project Brief frame
# and reference individual Task frames from it.
#
# GROUPING: Tasks can be grouped by creating a parent Project Brief frame
# and adding the Task KF-IDs to the project's kf-references.

# ── IDENTITY (REQUIRED) ──────────────────────────────────
kf-id: "KF-XXXXXX-0000000000"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null                      # Parent Project Brief KF-ID if this task belongs to a project
kf-chain: []

# ── TEMPLATE ─────────────────────────────────────────────
kf-template: "task"
kf-template-version: "1.0.0"

# ── CONTENT METADATA (REQUIRED) ──────────────────────────
kf-title: "Task: [Action Verb] [Object]"  # e.g. "Task: Write quarterly report"
kf-created: null
kf-author: "your-username"
kf-status: "todo"                       # todo | in-progress | blocked | done | cancelled | deferred

# ── VISIBILITY ───────────────────────────────────────────
kf-visibility: "private"

# ── CLASSIFICATION (REQUIRED: minimum 4 tags) ────────────
kf-domain: "productivity"
kf-category: "tasks"
kf-tags:
  - "#task#project#name"                # e.g. #task#project#kos
  - "#priority#medium"                  # low | medium | high | critical
  - "#type#task"                        # task | bug | feature | improvement | research
  - "#status#todo"
  # Add more tags up to 50

# ── RELATIONSHIPS ─────────────────────────────────────────
kf-links: []
kf-references: []                       # KF-IDs this task depends on or is related to

# ── INTERACTION ──────────────────────────────────────────
kf-rating: null
kf-summary: null

# ── TEMPLATE-SPECIFIC PROPERTIES ─────────────────────────
kf-properties:
  assignee: null                        # Username or name of person responsible
  due-date: null                        # YYYY-MM-DD
  start-date: null                      # YYYY-MM-DD (when work begins)
  completed-date: null                  # YYYY-MM-DD (auto-set when status = done)
  priority: "medium"                    # critical | high | medium | low
  effort-estimate: null                 # e.g. "2h", "0.5d", "3d"
  actual-effort: null                   # Filled in after completion
  task-type: "task"                     # task | bug | feature | improvement | research | review
  parent-project: null                  # KF-ID of parent Project Brief frame
  depends-on: []                        # KF-IDs of tasks that must be completed before this one
  blocks: []                            # KF-IDs of tasks that are blocked until this is done
  sprint: null                          # Sprint number or name (if using sprint methodology)
  story-points: null                    # Effort in story points (Fibonacci: 1,2,3,5,8,13)
  checklist: []                         # Sub-tasks as a list of strings
  blocked-by: null                      # If status=blocked: what is blocking this task?
  resolution: null                      # How was this task resolved (filled on completion)

# ── STATUS WORKFLOW ───────────────────────────────────────
# todo → in-progress → blocked | done | cancelled | deferred
# "done": task is complete. Record actual-effort and completed-date.
---

## Task Description

<!--
  What needs to be done? Be specific enough that anyone could pick this up.
  Include the "why" so the assignee understands the purpose.
-->

**What:** [Clear description of what needs to be done]

**Why:** [Why this task matters — what problem does it solve or what goal does it advance]

**Definition of Done:** [How will we know this task is complete? Be specific.]

## Context

<!-- Optional: any background information helpful for completing this task -->

[Background context, links to relevant documents, or instructions]

## Checklist

<!-- Break the task into concrete steps -->

- [ ] [Step 1]
- [ ] [Step 2]
- [ ] [Step 3]
- [ ] Review and confirm done

## Dependencies

<!-- What must be done before this task can start? What will be unblocked when this is done? -->

**Blocked by:** [Nothing / KF-ID of blocking task]

**Unblocks:** [KF-ID of tasks that depend on this being done]

## Notes

<!-- Working notes, progress updates, blockers -->

**[YYYY-MM-DD]:** [Progress note or update]

---
*Knowledge Frame — [kf-title] — KOS v1.0*
