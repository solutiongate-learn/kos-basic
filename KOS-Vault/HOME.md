# Knowledge Operating System — Vault Home

> **KOS v1.0** | Local-first · Blockchain-inspired · Open architecture

---

## Quick Actions

| Action | Where to go |
|--------|-------------|
| **Explore the sample knowledge graph** | [[samples/S00-MOC-KOSPilotProject\|🗺️ S00 · Project Map — start here!]] |
| Create a new Knowledge Frame | `20_Frames/` → duplicate a template |
| Browse templates | [[templates/core/KF-ResearchNote\|Templates → Core]] |
| See example frames | [[samples/S01-ResearchNote-BlockchainKnowledge\|Samples]] |
| Read the architecture | [[ARCHITECTURE]] |
| Understand the ecosystem | [[ECOSYSTEM]] |
| Review privacy design | [[PRIVACY-FRAMEWORK]] |

---

## Templates — Core Library

### Knowledge & Research
- [[templates/core/KF-ResearchNote|T01 · Research Note]] — Capture and structure research findings
- [[templates/core/KF-LearningNote|T08 · Learning Note]] — Distil insights from books, courses, talks
- [[templates/core/T10-AcademicReference|T10 · Academic Reference]] — Cite and annotate scholarly sources

### Projects & Decisions
- [[templates/core/KF-ProjectBrief|T02 · Project Brief]] — Define scope, goals, resources, risks
- [[templates/core/KF-DecisionLog|T03 · Decision Log]] — Record options evaluated and rationale
- [[templates/core/KF-Task|T07 · Task]] — Track actions, sub-tasks, and completion

### Collaboration
- [[templates/core/KF-MeetingMinutes|T04 · Meeting Minutes]] — Agenda, decisions, action items
- [[templates/core/KF-Survey|T05 · Survey Master]] — Define and manage a survey
- [[templates/core/T06-SurveyQuestion|T06 · Survey Question]] — Individual question frame linked to master

### Personal
- [[templates/core/KF-DailyJournal|T09 · Daily Journal]] — Reflection, wins, priorities

### Media
- [[templates/core/T12-MediaVideo|T12 · Video Frame]] — Index and annotate video knowledge assets
- [[templates/core/T13-MediaAudio|T13 · Audio Frame]] — Podcasts, interviews, recordings
- [[templates/core/T14-MediaImage|T14 · Image Frame]] — Diagrams, photos, visual references
- [[templates/core/T15-MediaDocument|T15 · Document Frame]] — PDFs, spreadsheets, reports
- [[templates/core/T16-MediaTranscript|T16 · Transcript Frame]] — Verbatim text from audio/video

### Marketplace
- [[templates/core/T11-TemplateManifest|T11 · Template Manifest]] — Seller submission form for the KOS Marketplace

---

## Sample Frames — Learn by Example

> [!tip] 🗺️ The samples are connected! Open [[samples/S00-MOC-KOSPilotProject|S00 · Project Map]] to see the full connection diagram and navigate between all 15 frames with one click.

| Sample | Template type | Status |
|--------|--------------|--------|
| [[samples/S00-MOC-KOSPilotProject\|S00 · KOS Pilot Project Map]] | Map of Content | Active |
| [[samples/S01-ResearchNote-BlockchainKnowledge\|S01 · Blockchain in KM]] | Research Note | Published |
| [[samples/S02-ProjectBrief-HealthcareKnowledgeBase\|S02 · Healthcare Pilot]] | Project Brief | Approved |
| [[samples/S03-DecisionLog-ObsidianFrontend\|S03 · Obsidian Decision]] | Decision Log | Implemented |
| [[samples/S04-MeetingMinutes-ArchitectureReview\|S04 · Architecture Review]] | Meeting Minutes | Circulated |
| [[samples/S05-SurveyMaster-EmployeeWellbeing\|S05 · Wellbeing Survey]] | Survey Master | Active |
| [[samples/S05-Q1-Workload\|S05-Q1 · Workload Rating]] | Survey Question | Active |
| [[samples/S05-Q2-TeamSupport\|S05-Q2 · Team Support]] | Survey Question | Active |
| [[samples/S05-Q3-PurposeConnection\|S05-Q3 · Mission Connection]] | Survey Question | Active |
| [[samples/S05-Q4-RemoteSetup\|S05-Q4 · Remote Work]] | Survey Question | Active |
| [[samples/S05-Q5-ImprovementSuggestion\|S05-Q5 · Improvement]] | Survey Question | Active |
| [[samples/S06-Task-AutomatedVaultBackup\|S06 · Backup Task]] | Task | In Progress |
| [[samples/S07-LearningNote-BuildingSecondBrain\|S07 · Building a Second Brain]] | Learning Note | Draft |
| [[samples/S08-DailyJournal-20260327\|S08 · Journal 2026-03-27]] | Daily Journal | Draft |
| [[samples/S09-AcademicReference-Nakamoto2008\|S09 · Nakamoto 2008]] | Academic Reference | Published |

---

## Your Knowledge Frames

→ All frames you create go in **`20_Frames/`**

The folder is currently empty — ready for your first frame. Duplicate any template from the list above, move the copy to `20_Frames/`, rename it with a KF-ID prefix, and start writing.

**Generating a KF-ID:**
```bash
python .kos/scripts/generate-id.py
```

**Publishing a completed frame:**
```bash
python .kos/scripts/publish-frame.py 20_Frames/your-frame.md
```

---

## Vault Structure

```
KOS-Vault/
├── HOME.md                  ← You are here
├── 20_Frames/               ← Your knowledge frames (create here)
├── 99_Attachments/          ← Media files (auto-linked from frames)
│   ├── media/
│   ├── surveys/
│   └── exports/
├── templates/
│   └── core/               ← 16 templates (T01–T16)
├── samples/                 ← 14 example frames with real data
├── .kos/                    ← System scripts and config
│   ├── config.yaml
│   └── scripts/
├── ARCHITECTURE.md          ← Technical specification
├── ECOSYSTEM.md             ← Marketplace and business model
└── PRIVACY-FRAMEWORK.md     ← Data privacy design
```

---

## Documentation

- [[ARCHITECTURE]] — Full technical specification: KF schema, blockchain-inspired design, search architecture, quality flywheel
- [[ECOSYSTEM]] — Marketplace design: two-sided market, seller anonymity, commission structure, Knowledge Commons
- [[PRIVACY-FRAMEWORK]] — Five privacy levels, anonymisation pipeline, data retention policy
- [[README]] — GitHub landing page and quick start guide

---

## KOS Core Concepts — At a Glance

**Knowledge Frame (KF):** The atomic unit. One Markdown file = one piece of knowledge. Five layers: Identity · Content · Classification · Relationship · Audit.

**KF-ID:** `KF-[6ALPHA]-[10DIGIT]` — content-addressed, cryptographically generated. No two frames share an ID.

**Immutability:** Once published, a frame's SHA-256 hash is stored in `kf-hash`. The file is read-only. Updates create a new version frame with `kf-parent-id` pointing to the original.

**Tag hierarchy:** `#domain#category#specific` — minimum 4 tags per frame, maximum 50.

**Provenance chain:** Every frame knows its parent (`kf-parent-id`) and full ancestry (`kf-chain`). Derived templates carry their lineage. Knowledge is never orphaned.

---

*KOS v1.0 · Knowledge Operating System · Local-first · Plain Markdown · Open architecture*
