---
kf-id: "KF-MMt2Qr-9234018763"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "meeting-minutes"
kf-template-version: "1.0.0"

kf-title: "Meeting: KOS Architecture Review — 2026-03-15"
kf-created: "2026-03-15T17:30:00Z"
kf-published: null
kf-author: "sudhanshu"
kf-status: "circulated"
kf-visibility: "shared"

kf-domain: "business"
kf-category: "meetings"
kf-tags:
  - "#meeting#architecture#review"
  - "#kos#design#templates"
  - "#date#2026#03"
  - "#team#product"

kf-links: []
kf-references:
  - "KF-DLg9Pq-1290384756"
  - "KF-RNx7Km-4823901765"
  - "KF-PBr4Mw-7612038492"
  - "KF-TSKp3n-6701284935"

kf-rating: null
kf-summary: "Architecture review covering template design, query engine selection, security approach, and roadmap priorities for KOS v0.1."

kf-properties:
  meeting-date: "2026-03-15"
  meeting-time-start: "15:00 IST"
  meeting-time-end: "16:30 IST"
  meeting-duration-mins: 90
  location: "Google Meet"
  meeting-type: "review"
  recurring: false
  organiser: "Sudhanshu Singh"
  note-taker: "Sudhanshu Singh"
  attendees:
    - "Sudhanshu Singh — Founder / Architect"
    - "Ananya Sharma — Product Advisor"
    - "Vikram Das — Developer Consultant"
  absent-with-apology:
    - "Maya Krishnan — UX Designer (conflict)"
  agenda-items:
    - "Template library: final list of 10 templates"
    - "Query engine: Dataview vs Datacore decision"
    - "Security: portable mode approach"
    - "Roadmap: v0.1 scope and timeline"
  decisions-made: []
  action-items-count: 6
  next-meeting-date: "2026-03-29"
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Meeting Minutes — KOS Architecture Review, 2026-03-15
> **Project hub:** [[S02-ProjectBrief-HealthcareKnowledgeBase|← Healthcare Pilot Project]]
> **Related decisions:** [[S03-DecisionLog-ObsidianFrontend|⚖️ Obsidian Decision]] (confirmed at this meeting)
> **Action item created:** [[S06-Task-AutomatedVaultBackup|✅ Task: Vault Backup]] (action item #5 below)
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Meeting Details

**Date:** 2026-03-15
**Time:** 15:00 – 16:30 IST (90 minutes)
**Platform:** Google Meet
**Organiser:** Sudhanshu Singh
**Note-taker:** Sudhanshu Singh

**Attendees:**
- Sudhanshu Singh — Founder / Architect
- Ananya Sharma — Product Advisor
- Vikram Das — Developer Consultant

**Apologies:** Maya Krishnan (UX Designer, scheduling conflict — will review async)

---

## Agenda

1. Template library: confirm final list of 10 templates
2. Query engine: Dataview vs Datacore
3. Security: portable mode approach
4. Roadmap: v0.1 scope and timeline
5. AOB

---

## Discussion Notes

### 1. Template Library

**Discussion:** Sudhanshu presented the proposed 10-template list. Richa noted that the survey design needed more thought — specifically, the connection between the Survey Master frame and individual question frames needed to be more explicit in the template.

Rahul suggested adding a 10th template for Academic References, citing the need for Zotero-compatible fields. This would address the PhD researcher use case that appeared in early user feedback.

**Decisions:**
- Survey template to be split into Survey Master (T05) and Survey Question (T06) — two separate templates.
- Academic Reference added as T10, replacing the original "Comment" template concept.
- All 10 templates to include a pre-filled sample in /samples/ folder.

**Action:** Sudhanshu to create T06-SurveyQuestion template and T10-AcademicReference template by 2026-03-22.

---

### 2. Query Engine: Dataview vs Datacore

**Discussion:** Rahul raised concerns about Dataview's performance. He shared findings that Dataview degrades severely beyond 10,000 files due to full in-memory parsing on startup, with potential memory usage exceeding 4GB on complex queries.

Rahul recommended migrating to Datacore immediately and not documenting Dataview as the recommended solution. Datacore handles 50,000+ files and supports real-time filtering — it is the architectural replacement, not an extension.

Sudhanshu confirmed awareness of this distinction. The KOS documentation will recommend Datacore only.

**Decision:** KOS documentation and Quick Start guide will recommend Datacore as the sole query engine. No mention of Dataview as an option. Rationale to be documented in the Architecture file.

---

### 3. Security: Portable Mode

**Discussion:** Richa raised the concern that users dealing with sensitive data (healthcare, legal) might not understand that Obsidian's IndexedDB cache on the host OS remains unencrypted even if the vault is on an encrypted drive.

Sudhanshu explained the Portable Mode solution: a launch script that redirects %APPDATA%, %LOCALAPPDATA%, and all IndexedDB operations into the encrypted volume directory, leaving zero trace on the host OS.

Agreed to document this as a clearly labelled security tier, not the default setup. The default is standard local files.

**Decision:** Security documentation to explicitly warn about AppData cache leak when using Obsidian normally. Portable Mode instructions to be included as the "High" and "Maximum" security tier options.

---

### 4. Roadmap: v0.1 Scope

**Discussion:** Reviewed the proposed v0.1 milestone scope. Rahul flagged that the init script (python init.py) needs to handle the case where Python is not installed — the vault should still be fully functional via Obsidian without any scripts.

Agreed: scripts are optional enhancements. The vault must work with zero command-line steps.

**v0.1 scope confirmed:**
- KOS vault folder structure (ready to clone from GitHub)
- 10 core templates with sample data files
- .obsidian/ pre-configured settings folder
- README.md and ARCHITECTURE.md
- Python scripts: generate-id.py, publish-frame.py, search.py (optional, not required)
- System design document (plain B&W Word doc)

**Target:** v0.1 GitHub release by 2026-04-15.

---

### AOB

Sudhanshu mentioned that a potential pilot client in the healthcare sector (district hospital) has expressed interest. Agreed to prioritise the Healthcare domain template set after v0.1.

---

## Action Items

| # | Action | Owner | Due Date | Priority |
|---|--------|-------|----------|----------|
| 1 | Create T06-SurveyQuestion template with sample | Sudhanshu | 2026-03-22 | High |
| 2 | Create T10-AcademicReference template with sample | Sudhanshu | 2026-03-22 | High |
| 3 | Update ARCHITECTURE.md to document Datacore recommendation and Dataview deprecation | Sudhanshu | 2026-03-25 | High |
| 4 | Add Portable Mode security section to system document | Sudhanshu | 2026-03-25 | Medium |
| 5 | Confirm v0.1 GitHub repo structure and create initial commit | Rahul | 2026-04-01 | High |
| 6 | Send minutes to Maya Krishnan for async review | Sudhanshu | 2026-03-16 | Low |

## Decisions Made

| Decision | Impact |
|----------|--------|
| Survey template split into Master (T05) and Question (T06) frames | Medium |
| Academic Reference added as T10 | Low |
| Datacore replaces Dataview as sole recommended query engine | High |
| Portable Mode documented as explicit security tier option | Medium |
| v0.1 scope confirmed — Python scripts optional | High |

## Next Meeting

**Date:** 2026-03-29
**Time:** 15:00 IST
**Agenda preview:** v0.1 progress review, GitHub repo structure, sample data quality review

## Connected Frames

| Frame | Type | Relationship |
|-------|------|--------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S02-ProjectBrief-HealthcareKnowledgeBase\|📋 Healthcare KB Project Brief]] | Project Brief | The project these minutes are for |
| [[S03-DecisionLog-ObsidianFrontend\|⚖️ Decision: Obsidian as Frontend]] | Decision Log | Confirmed and extended at this meeting (Datacore choice) |
| [[S01-ResearchNote-BlockchainKnowledge\|🔬 Blockchain Research Note]] | Research Note | Referenced during architecture discussion |
| [[S06-Task-AutomatedVaultBackup\|✅ Task: Vault Backup Setup]] | Task | Generated from Action Item #5 in these minutes |

> [!tip] ➕ Add a Frame as a Follow-Up to This Meeting
> 1. For a follow-on meeting: duplicate **KF-MeetingMinutes.md** from `templates/core/`
> 2. For an action item: duplicate **KF-Task.md**
> 3. Set `kf-parent-id: "KF-MMt2Qr-9234018763"` in the YAML front-matter
> 4. Add `[[S04-MeetingMinutes-ArchitectureReview|← Architecture Review Meeting]]` at the top of your frame
> 5. Add your frame's link in **Connected Frames** above

---
*KOS Sample 04 — Meeting Minutes — 2026-03-15*
