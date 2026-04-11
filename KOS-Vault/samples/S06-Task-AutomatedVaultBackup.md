---
kf-id: "KF-TSKp3n-6701284935"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "task"
kf-template-version: "1.0.0"

kf-title: "Task: Set Up Automated Vault Backup — Weekly USB + Cloud"
kf-created: "2026-03-22T08:30:00Z"
kf-published: null
kf-author: "sudhanshu"
kf-status: "in-progress"
kf-visibility: "private"

kf-domain: "technology"
kf-category: "tasks"
kf-tags:
  - "#task#technology#backup"
  - "#priority#high"
  - "#status#in-progress"
  - "#domain#technology#devops"
  - "#kos#infrastructure#resilience"

kf-links:
  - url: "https://rclone.org/docs/"
    title: "rclone documentation — cloud sync tool"
    type: "reference"

kf-references:
  - "KF-DLg9Pq-1290384756"
  - "KF-PBr4Mw-7612038492"
  - "KF-MMt2Qr-9234018763"

kf-rating: null
kf-summary: "Set up a two-tier backup system for the KOS vault: weekly automated USB copy via a scheduled Python script, plus optional rclone sync to Backblaze B2 for off-site redundancy. Zero-cost local tier; optional low-cost cloud tier."

kf-properties:
  task-type: "technical"
  priority: "high"
  urgency: "medium"
  effort-estimate-hours: 3
  due-date: "2026-04-01"
  assigned-to: "Sudhanshu Singh"
  blockers: []
  dependencies: []
  sub-tasks:
    - id: "ST-01"
      title: "Write backup.py script using shutil.copytree()"
      status: "done"
    - id: "ST-02"
      title: "Test script on Windows 10 and macOS 14"
      status: "in-progress"
    - id: "ST-03"
      title: "Add backup.py to Task Scheduler (Windows) / launchd (macOS)"
      status: "pending"
    - id: "ST-04"
      title: "Test rclone Backblaze B2 sync with 5 GB test vault"
      status: "pending"
    - id: "ST-05"
      title: "Document backup procedure in ARCHITECTURE.md"
      status: "pending"
  completion-percentage: 30
  completed-date: null
  outcome: null
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Task — Automated Vault Backup (USB + Cloud)
> **Project hub:** [[S02-ProjectBrief-HealthcareKnowledgeBase|← Healthcare Pilot Project]]
> **Action item from:** [[S04-MeetingMinutes-ArchitectureReview|📝 Architecture Review Meeting]] (Action #5)
> **Triggered by decision:** [[S03-DecisionLog-ObsidianFrontend|⚖️ Obsidian Decision]] (local-only = needs backup)
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Task Description

Set up a reliable two-tier backup strategy for the KOS vault that works with zero server infrastructure and zero ongoing cost for the local tier.

**Tier 1 (mandatory):** Weekly USB backup via a Python script using `shutil.copytree()`. The script checks for a connected USB drive, copies the vault directory with a timestamped folder name, and logs the operation to `99_Attachments/backup-log.txt`.

**Tier 2 (optional):** Off-site sync via `rclone` to Backblaze B2 cloud storage (~$0.006/GB/month). Configured as a weekly scheduled task running after the USB backup. Provides protection against physical loss of both laptop and USB drive.

## Why High Priority

The KOS vault is the only copy of project knowledge. At this stage there is no git repository for the vault content (templates and frames are data, not code). A single hard drive failure would mean permanent loss of all Knowledge Frames created to date. This task is P0 for any serious deployment of KOS.

## Approach

```
KOS Vault → backup.py → USB Drive (Tier 1, weekly)
                      → rclone → Backblaze B2 (Tier 2, weekly)
```

The backup script is included in `.kos/scripts/backup.py` (to be created in ST-01).

## Progress Log

| Date | Update |
|------|--------|
| 2026-03-22 | Task created; backup.py skeleton written |
| 2026-03-24 | USB copy working on macOS. Windows path handling in progress. |

## Definition of Done

- [ ] USB backup runs without errors on Windows 10 and macOS 14
- [ ] Scheduled to run every Sunday at 23:00 local time
- [ ] rclone tested with real Backblaze B2 bucket
- [ ] Procedure documented in ARCHITECTURE.md Section 8
- [ ] One successful restore test performed (copy backup → new folder, open in Obsidian)

## Connected Frames

| Frame | Type | Relationship |
|-------|------|--------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S02-ProjectBrief-HealthcareKnowledgeBase\|📋 Healthcare KB Project Brief]] | Project Brief | Parent project |
| [[S03-DecisionLog-ObsidianFrontend\|⚖️ Obsidian Decision]] | Decision Log | This task exists because Obsidian is local-only |
| [[S04-MeetingMinutes-ArchitectureReview\|📝 Architecture Review]] | Meeting Minutes | Action item #5 from this meeting created this task |
| [[S08-DailyJournal-20260327\|📔 Daily Journal 2026-03-27]] | Daily Journal | References this task's in-progress status |

> [!tip] ➕ Add a Sub-Task or Related Task
> 1. Duplicate **KF-Task.md** from `templates/core/`
> 2. Set `kf-parent-id: "KF-TSKp3n-6701284935"` in the YAML front-matter
> 3. Add `[[S06-Task-AutomatedVaultBackup|← Back to: Vault Backup Task]]` at the top of your frame
> 4. Add your task's link in **Connected Frames** above
> 5. Also add its ID to the `sub-tasks` list in this frame's YAML `kf-properties`

---
*KOS Sample 06 — Task — Automated Vault Backup*
