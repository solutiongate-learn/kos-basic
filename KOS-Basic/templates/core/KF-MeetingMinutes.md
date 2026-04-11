---
# ═══════════════════════════════════════════════════════
# KNOWLEDGE OPERATING SYSTEM — Meeting Minutes Template
# Version: 1.0.0 | Domain: Organisational / Any
# ═══════════════════════════════════════════════════════

# ── IDENTITY (REQUIRED) ──────────────────────────────────
kf-id: "KF-XXXXXX-0000000000"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

# ── TEMPLATE ─────────────────────────────────────────────
kf-template: "meeting-minutes"
kf-template-version: "1.0.0"

# ── CONTENT METADATA (REQUIRED) ──────────────────────────
kf-title: "Meeting: [Meeting Name] — YYYY-MM-DD"
kf-created: null
kf-author: "your-username"              # Minutes author / note-taker
kf-status: "draft"                      # draft | circulated | approved | archived

# ── VISIBILITY ───────────────────────────────────────────
kf-visibility: "shared"                 # Minutes are typically shared

# ── CLASSIFICATION (REQUIRED: minimum 4 tags) ────────────
kf-domain: "organisational"
kf-category: "meetings"
kf-tags:
  - "#meeting#type#topic"               # e.g. #meeting#standup#engineering
  - "#date#YYYY#MM"                     # e.g. #date#2026#03
  - "#team#department"                  # e.g. #team#product
  - "#status#draft"
  # Add more tags up to 50

# ── RELATIONSHIPS ─────────────────────────────────────────
kf-links: []
kf-references: []                       # Link to previous meeting minutes, project briefs, decisions

# ── INTERACTION ──────────────────────────────────────────
kf-rating: null
kf-summary: null

# ── TEMPLATE-SPECIFIC PROPERTIES ─────────────────────────
kf-properties:
  meeting-date: null                    # YYYY-MM-DD
  meeting-time-start: null              # HH:MM (local time with timezone, e.g. 10:00 IST)
  meeting-time-end: null                # HH:MM
  meeting-duration-mins: null           # Actual duration in minutes
  location: null                        # Physical location or platform (Zoom/Teams/Google Meet)
  meeting-type: null                    # standup | planning | review | retrospective | board | 1-on-1 | workshop | all-hands
  recurring: null                       # true | false
  recurrence: null                      # daily | weekly | bi-weekly | monthly (if recurring: true)
  organiser: null                       # Name of meeting organiser
  note-taker: null                      # Name of person taking minutes
  attendees: []                         # List of attendee names/roles
  absent-with-apology: []               # People who sent apologies
  agenda-items: []                      # Pre-meeting agenda items
  decisions-made: []                    # KF-IDs of Decision Log frames created from this meeting
  action-items-count: null              # Number of action items (filled after the meeting)
  next-meeting-date: null               # YYYY-MM-DD if follow-up is scheduled

# ── STATUS WORKFLOW ───────────────────────────────────────
# draft → circulated → approved → archived
---

## Meeting Details

**Date:** YYYY-MM-DD
**Time:** HH:MM – HH:MM [Timezone]
**Location / Platform:** [Room name or video link]
**Organiser:** [Name]
**Note-taker:** [Name]

**Attendees:**
- [Name] — [Role]
- [Name] — [Role]
- [Name] — [Role]

**Apologies:** [Name] — [Role]

---

## Agenda

1. [Agenda item 1]
2. [Agenda item 2]
3. [Agenda item 3]
4. Any Other Business (AOB)

---

## Discussion Notes

### 1. [Agenda Item 1]

**Discussion:** [Summary of what was discussed]

**Decision(s):**
- [Decision made — create a Decision Log frame if significant]

**Parking lot (deferred):**
- [Item deferred to another meeting]

---

### 2. [Agenda Item 2]

**Discussion:** [Summary]

**Decision(s):**
- [Decision made]

---

### 3. [Agenda Item 3]

**Discussion:** [Summary]

---

### AOB

[Any other business items raised]

---

## Action Items

| # | Action | Owner | Due Date | Priority |
|---|--------|-------|----------|----------|
| 1 | [What needs to be done] | [Name] | YYYY-MM-DD | High/Med/Low |
| 2 | [Action] | [Name] | YYYY-MM-DD | High/Med/Low |
| 3 | [Action] | [Name] | YYYY-MM-DD | High/Med/Low |

*Tip: Create a KF-Task frame for each action item and link it via kf-references.*

---

## Decisions Made

<!-- List significant decisions. Create Decision Log frames for strategic/irreversible decisions. -->

| Decision | Impact | Frame ID |
|----------|--------|----------|
| [Decision 1] | High/Med/Low | [KF-ID or TBD] |

---

## Next Meeting

**Date:** YYYY-MM-DD
**Time:** HH:MM [Timezone]
**Agenda preview:** [What will be covered]

---
*Knowledge Frame — [kf-title] — KOS v1.0*
