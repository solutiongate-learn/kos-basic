---
# ═══════════════════════════════════════════════════════
# KNOWLEDGE OPERATING SYSTEM — Learning Path Template
# Version: 1.0.0 | Domain: Any Subject Domain
# ═══════════════════════════════════════════════════════
#
# HOW TO USE THIS TEMPLATE:
#   1. Copy this file to /frames/{domain}/
#   2. Rename to: KF-LP-{SubjectName}-{Audience}-{YYYY-MM-DD}.md
#      Example: KF-LP-BusinessAnalytics-Beginner-2026-03-01.md
#   3. Run: python .kos/scripts/generate-id.py to get your KF-ID
#
# WHEN TO USE THIS TEMPLATE:
#   Use to create a curated, ordered sequence of Knowledge Frames
#   for a specific audience learning a specific subject or skill.
#   A Learning Path is a "map of the journey" — it references other frames,
#   it does not contain the content itself.
#
#   Think: MOC (Map of Content) + sequencing + audience context.
#
# IMMUTABILITY RULE:
#   Learning Paths are LIVING documents — they are updated as new frames
#   are added to the vault. Set kf-status to "active" rather than "published".
#   Use kf-version to track significant restructuring.

# ── IDENTITY (REQUIRED) ──────────────────────────────────
kf-id: "KF-XXXXXX-0000000000"
kf-slug: null                           # Human-readable stable identifier (e.g. "what-is-data")
kf-hash: null
kf-hash-algorithm: "sha256"             # Hash algorithm — swap for post-quantum (sha3-256, blake3, pq-sphincs)
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

# ── TEMPLATE ─────────────────────────────────────────────
kf-template: "learning-path"
kf-template-version: "1.0.0"

# ── CONTENT METADATA (REQUIRED) ──────────────────────────
kf-title: "Learning Path: [Subject] for [Audience]"
kf-created: null
kf-author: "your-username"
kf-author-id: null                      # Machine-readable author identity
kf-status: "active"                     # active | archived (Learning Paths don't use "published")

# ── VISIBILITY ───────────────────────────────────────────
kf-visibility: "public"                # private | shared | public | premium | institutional

# ── LEARNING METADATA ────────────────────────────────────
kf-level: 1                             # Level of the entry point of this path
kf-audience:
  - "learner"                           # Primary audience for this path
kf-branch: "concept"                   # concept | theory | python | r | sql | case-study | comparison | glossary | management | policy | culture
kf-prerequisites: []                    # KF-IDs the learner needs BEFORE starting this path

# ── CLASSIFICATION (REQUIRED: minimum 4 tags) ────────────
kf-domain: "knowledge"
kf-category: "learning-path"
kf-tags:
  - "#domain#learning-path#subject"
  - "#audience#learner"
  - "#branch#path"
  - "#status#active"

# ── RELATIONSHIPS ─────────────────────────────────────────
kf-links: []
kf-references: []                       # All KF-IDs referenced in this path (auto-populated or manual)

# ── INTERACTION ──────────────────────────────────────────
kf-rating: null
kf-summary: null

# ── CONTRIBUTION TRACKING (Optional — for multi-author/reviewed frames)
kf-contributors: []                     # [{author-id, role: primary|reviewer|editor|translator, contribution: 0.0-1.0}]

# ── EPISTEMIC LAYER (Auto-managed — do not set manually unless reviewing)
kf-epistemic-state: "hypothesis"       # hypothesis | peer-reviewed | validated | contested | superseded
kf-validation-history: []              # [{validator-id, date, previous-state, new-state, notes}]

# ── ECONOMIC LAYER (Dormant — auto-populated by platform in future phases)
kf-license: "cc-by-4.0"               # cc-by-4.0 (default) | kos-premium | mit | custom
kf-access:
  tier: "free"                          # free | premium | institutional | private
  price: null                           # null = free
  bundle: null                          # KF-ID of bundle (if part of a premium bundle)
kf-impact:
  evidence-score: null                 # E in V = αE + βU + γR + δO
  utility-score: null                  # U
  replication-score: null             # R
  originality-score: null             # O

# ── INSTITUTIONAL / CLUSTER (Optional — for programme-linked frames)
kf-institution: null                    # Institution or programme ID
kf-cluster: null                        # Cluster ID

# ── SOCIAL LAYER (Platform-managed — do not set manually; populated by platform in Phase 2+)
kf-social:
  likes: null                           # Count of upvotes / likes
  helpful-count: null                   # Count of "This helped me" signals
  follower-count: null                  # Followers of this frame's author at time of publish
  subscriber-count: null               # Learners subscribed to this frame's Learning Path
  share-count: null                     # Times this frame has been shared
  bookmark-count: null                 # Times this frame has been bookmarked (anonymised)

# ── AGENT LAYER (Optional — for AI agent consumption, Phase 3+)
kf-agent-context: null                  # Natural language guidance for AI agents consuming this frame
kf-tool-use: false                      # true if this frame can be executed programmatically (Phase 3+)

# ── TEMPLATE-SPECIFIC PROPERTIES ─────────────────────────
kf-properties:
  subject-domain: null                  # e.g. "Business Analytics"
  target-audience: null                 # Primary audience description
  estimated-duration: null             # e.g. "20 hours", "4 weeks part-time"
  entry-level: null                    # What level knowledge the learner needs to start
  exit-level: null                     # What level the learner reaches by completing the path
  path-type: null                      # linear | branching | modular
  total-frames: null                   # Count of frames in this path (update as you add)
  last-updated: null                   # ISO date of last structural update

# ── STATUS WORKFLOW ───────────────────────────────────────
# active → archived
# Note: Learning Paths are updated regularly as new frames are created.
# Increment kf-version when making significant structural changes.
---

## About This Learning Path

<!--
  Who is this path for? What will they be able to do after completing it?
  What does it assume they already know?
  Write 2-4 sentences.
-->

[Who this is for and what they'll gain]

**Estimated time:** [Duration]
**Starting level:** [What you need to know to begin]
**Ending level:** [Where you'll be when you finish]

## Prerequisites

<!--
  What should the learner know or have done before starting this path?
  List conceptual knowledge, not specific frames (unless critical).
-->

Before starting this path, you should be comfortable with:
- [Prerequisite 1]
- [Prerequisite 2]

If you're not, start here: [[KF-ID — prerequisite frame]]

---

## The Path

<!--
  List all frames in learning order.
  Group by phase/stage (use headers).
  For each frame: number, title, link, and a one-line "you will learn..." note.
  Status column shows: ✅ Published | 🔄 In Progress | ⬜ Planned
-->

### Phase 1 — [Phase Name]

*[Brief description of what this phase covers and why it comes first]*

| # | Frame | Status | You Will Learn |
|---|-------|--------|---------------|
| 1 | [[KF-ID — Frame Title]] | ⬜ | [One-line learning outcome] |
| 2 | [[KF-ID — Frame Title]] | ⬜ | [One-line learning outcome] |
| 3 | [[KF-ID — Frame Title]] | ⬜ | [One-line learning outcome] |

### Phase 2 — [Phase Name]

*[Brief description]*

| # | Frame | Status | You Will Learn |
|---|-------|--------|---------------|
| 4 | [[KF-ID — Frame Title]] | ⬜ | [One-line learning outcome] |
| 5 | [[KF-ID — Frame Title]] | ⬜ | [One-line learning outcome] |

### Phase 3 — [Phase Name]

*[Brief description]*

| # | Frame | Status | You Will Learn |
|---|-------|--------|---------------|
| 6 | [[KF-ID — Frame Title]] | ⬜ | [One-line learning outcome] |

---

## Branching Paths

<!--
  Are there optional specialisation tracks after the core path?
  e.g. Python track vs R track, or Theory track vs Applied track.
  List each branch and when to take it.
-->

After completing the core path, choose your specialisation:

- **[Branch A]** — For learners who want to [goal]. Start with [[KF-ID]]
- **[Branch B]** — For learners who want to [goal]. Start with [[KF-ID]]

## What Comes Next

<!--
  What learning paths does this one lead into?
  Where does this subject connect to other domains?
-->

After completing this path, you may want to explore:
- [[KF-ID — Next Learning Path]]
- [[KF-ID — Related Domain Path]]

## Changelog

<!--
  Track structural changes to this path.
  Format: Date | Version | What changed
-->

| Date | Version | Change |
|------|---------|--------|
| [YYYY-MM-DD] | 1.0.0 | Initial path created |

---
*Learning Path — [kf-title] — KOS v1.0 | [kf-domain]*
