---
kf-id: "KF-MOCk0s-0000000001"
kf-hash: null
kf-version: "2.0.0"
kf-parent-id: null
kf-chain: []
kf-template: "map-of-content"
kf-template-version: "1.0.0"
kf-title: "KOS Pilot Project — Master Map of Content"
kf-created: "2026-03-27T00:00:00Z"
kf-published: null
kf-author: "sudhanshu"
kf-status: "draft"
kf-visibility: "public"
kf-domain: "meta"
kf-category: "navigation"
kf-tags:
  - "#moc#navigation#kos"
  - "#pilot#project#map"
  - "#obsidian#graph#connections"
kf-links: []
kf-references: []
kf-rating: null
kf-summary: "Master Map of Content for the KOS Pilot Project. Navigation hub for all 22 sample Knowledge Frames across 7 domains. Start here."
---

> [!info] 🗺️ START HERE — You are at the centre of the KOS Knowledge Graph
> This is the **Master Map of Content** — your navigation hub for all 22 sample Knowledge Frames.
> **New to KOS?** → [[S31-ResearchNote-BlockchainProvenance|🔬 How KOS Works]] or [[S01-ResearchNote-BlockchainKnowledge|🔬 The Original Concept]]
> **Business insights?** → [[S28-ResearchNote-CompetitiveLandscape|📊 Competitive Landscape]] or [[S24-ResearchNote-KnowledgeManagementROI|💰 KM ROI]]
> **Ready to build?** → [[S14-Task-GitHubRelease|✅ GitHub Release Task]]

---

## Knowledge Graph

```mermaid
graph TD
    MOC["🗺️ S00<br/>Master Map"]

    %% Technology
    S01["🔬 S01<br/>Blockchain + Knowledge"]
    S03["⚖️ S03<br/>Obsidian Frontend"]
    S09["📚 S09<br/>Nakamoto 2008"]
    S19["🔬 S19<br/>AI + Knowledge"]
    S31["🔬 S31<br/>Blockchain Provenance"]

    %% Business
    S10["🔬 S10<br/>Open Source Ecosystems"]
    S11["⚖️ S11<br/>Schema Design"]
    S13["📖 S13<br/>Network Effects"]
    S24["🔬 S24<br/>KM ROI"]
    S28["🔬 S28<br/>Competitive Landscape"]

    %% Product & Ops
    S04["📋 S04<br/>Architecture Review"]
    S14["✅ S14<br/>GitHub Release"]
    S06["✅ S06<br/>Vault Backup"]

    %% Domain Pilots
    S02["📋 S02<br/>Healthcare Pilot"]
    S20["📋 S20<br/>Education KOS"]

    %% Methodology
    S07["📖 S07<br/>Second Brain"]
    S18["📖 S18<br/>Zettelkasten"]
    S22["📖 S22<br/>OKR Framework"]
    S30["📖 S30<br/>Jobs-to-Be-Done"]

    %% People & Personal
    S05["📊 S05<br/>Wellbeing Survey"]
    S08["📔 S08<br/>Daily Journal"]

    %% Connections
    MOC --> S01
    MOC --> S10
    MOC --> S02
    MOC --> S14
    MOC --> S31

    S01 --> S09
    S01 --> S31
    S31 --> S09
    S19 --> S18

    S10 --> S11
    S11 --> S13
    S28 --> S10
    S24 --> S02
    S24 --> S20
    S30 --> S28

    S14 --> S06
    S04 --> S03
    S02 --> S04
    S02 --> S05
    S02 --> S03

    S20 --> S18
    S22 --> S02
    S22 --> S14
    S07 --> S18

    S08 --> S06
    S08 --> S07

    %% Colours
    style MOC fill:#2563eb,color:#fff,stroke:#1e40af
    style S01 fill:#7c3aed,color:#fff
    style S31 fill:#7c3aed,color:#fff
    style S09 fill:#92400e,color:#fff
    style S19 fill:#7c3aed,color:#fff
    style S03 fill:#b45309,color:#fff
    style S10 fill:#7c3aed,color:#fff
    style S11 fill:#b45309,color:#fff
    style S13 fill:#0e7490,color:#fff
    style S24 fill:#7c3aed,color:#fff
    style S28 fill:#7c3aed,color:#fff
    style S04 fill:#0f766e,color:#fff
    style S14 fill:#166534,color:#fff
    style S06 fill:#166534,color:#fff
    style S02 fill:#166534,color:#fff
    style S20 fill:#166534,color:#fff
    style S07 fill:#0e7490,color:#fff
    style S18 fill:#0e7490,color:#fff
    style S22 fill:#0e7490,color:#fff
    style S30 fill:#0e7490,color:#fff
    style S05 fill:#be185d,color:#fff
    style S08 fill:#1d4ed8,color:#fff
```

**Colour key:** 🔵 Blue = Map/Journal | 🟣 Purple = Research | 🟢 Green = Projects/Tasks | 🟠 Orange = Decisions | 🩵 Teal = Meetings/Learning | 🌸 Pink = Surveys | 🟤 Brown = References

---

## Frame Directory

### 🔬 Technology Cluster

| # | Frame | Type | Summary |
|---|-------|------|---------|
| S01 | [[S01-ResearchNote-BlockchainKnowledge\|🔬 Blockchain + Knowledge]] | Research Note | Why content addressing and hash-linked provenance belong in knowledge management |
| S03 | [[S03-DecisionLog-ObsidianFrontend\|⚖️ Obsidian Frontend]] | Decision Log | Architecture decision with 4 options on 6 criteria |
| S09 | [[S09-AcademicReference-Nakamoto2008\|📚 Nakamoto 2008]] | Academic Reference | Bitcoin whitepaper — content-addressing inspiration |
| S19 | [[S19-ResearchNote-AIandKnowledgeManagement\|🔬 AI + Knowledge]] | Research Note | RAG architecture; structured data for LLM retrieval |
| S31 | [[S31-ResearchNote-BlockchainProvenance\|🔬 Blockchain Provenance]] | Research Note | Deep dive: kf-hash, kf-parent-id, kf-chain |

### 💼 Business & Strategy Cluster

| # | Frame | Type | Summary |
|---|-------|------|---------|
| S10 | [[S10-ResearchNote-OpenSourceBusinessModels\|🔬 Open Source Knowledge Ecosystems]] | Research Note | How communities build and share knowledge together |
| S11 | [[S11-DecisionLog-KnowledgeFrameSchema\|⚖️ Schema Design]] | Decision Log | Frame schema, linking, and portability |
| S13 | [[S13-LearningNote-PlatformEconomics\|📖 Network Effects in Knowledge]] | Learning Note | Why connected knowledge wins, 4 network effect types |
| S24 | [[S24-ResearchNote-KnowledgeManagementROI\|🔬 KM ROI]] | Research Note | Healthcare 930%, Education 1,712%, Legal 1,375% ROI |
| S28 | [[S28-ResearchNote-CompetitiveLandscape\|🔬 Competitive Landscape]] | Research Note | KOS vs Notion, Roam, Obsidian, Logseq |

### 🚀 Product & Operations Cluster

| # | Frame | Type | Summary |
|---|-------|------|---------|
| S04 | [[S04-MeetingMinutes-ArchitectureReview\|📋 Architecture Review]] | Meeting Minutes | Schema design, hash mechanism, search strategy |
| S14 | [[S14-Task-GitHubRelease\|✅ GitHub Release]] | Task | 10-step launch checklist with sub-tasks |
| S06 | [[S06-Task-AutomatedVaultBackup\|✅ Vault Backup]] | Task | Git-based daily backup with cron scripts |
| S05 | [[S05-SurveyMaster-EmployeeWellbeing\|📊 Employee Wellbeing]] | Survey Master | 5-question survey with Q1–Q5 child frames |

### 🏥 Domain Pilots Cluster

| # | Frame | Type | Summary |
|---|-------|------|---------|
| S02 | [[S02-ProjectBrief-HealthcareKnowledgeBase\|📋 Healthcare Pilot]] | Project Brief | Clinical knowledge management for 12-nurse ward |
| S20 | [[S20-ProjectBrief-EducationKOS\|📋 Education KOS]] | Project Brief | University deployment: personal → cohort → institutional |

### 📚 Knowledge Methodology Cluster

| # | Frame | Type | Summary |
|---|-------|------|---------|
| S07 | [[S07-LearningNote-BuildingSecondBrain\|📖 Building a Second Brain]] | Learning Note | Forte's PARA + CODE methods mapped to KOS |
| S18 | [[S18-LearningNote-ZettelkastenMethod\|📖 Zettelkasten Method]] | Learning Note | 4 note types → KOS template mapping |
| S22 | [[S22-LearningNote-OKRFramework\|📖 OKR Framework]] | Learning Note | ProjectBrief = Objective, Task = Key Result |
| S30 | [[S30-LearningNote-JobsToBeDone\|📖 Jobs-to-Be-Done]] | Learning Note | 5 jobs KOS gets hired for |

### 👥 People & Personal Cluster

| # | Frame | Type | Summary |
|---|-------|------|---------|
| S05 | [[S05-SurveyMaster-EmployeeWellbeing\|📊 Wellbeing Survey]] | Survey Master | 5-question pulse survey |
| S08 | [[S08-DailyJournal-20260327\|📔 Daily Journal]] | Daily Journal | Architecture design session reflections |

### Survey Questions (S05 children)

| # | Frame | Type |
|---|-------|------|
| Q1 | [[S05-Q1-Workload\|Q1 Workload]] | Survey Question |
| Q2 | [[S05-Q2-TeamSupport\|Q2 Team Support]] | Survey Question |
| Q3 | [[S05-Q3-PurposeConnection\|Q3 Purpose Connection]] | Survey Question |
| Q4 | [[S05-Q4-RemoteSetup\|Q4 Remote Setup]] | Survey Question |
| Q5 | [[S05-Q5-ImprovementSuggestion\|Q5 Improvement Suggestions]] | Survey Question |

---

## How the Knowledge Graph Works

### The 5-Layer YAML Schema

Every Knowledge Frame has the same standardised frontmatter:

```yaml
# Layer 1: Identity — unique, immutable
kf-id: "KF-[6CHAR]-[10DIGIT]"
kf-hash: "sha256..."         # Set on publish
kf-version: "1.0.0"
kf-parent-id: null            # Points to previous version

# Layer 2: Content — what this frame is
kf-template: "research-note"
kf-title: "Human-readable title"
kf-status: "draft | published"

# Layer 3: Classification — how to find it
kf-domain: "technology"
kf-tags: ["#topic#subtopic"]

# Layer 4: Relationships — how it connects
kf-references: ["KF-ID-1"]
kf-links: [{url, title, type}]

# Layer 5: Audit — provenance
kf-created: "2026-03-27T00:00:00Z"
kf-author: "sudhanshu"
kf-summary: "One-paragraph description"
```

### The 10 Template Types

| Template | Frames | Use For |
|----------|--------|---------|
| `research-note` | S01, S10, S19, S24, S28, S31 | Synthesised research findings |
| `project-brief` | S02, S20 | Project definition and planning |
| `decision-log` | S03, S11 | Architecture and strategy decisions |
| `meeting-minutes` | S04 | Meeting records with action items |
| `survey-master` | S05 | Multi-question survey frameworks |
| `survey-question` | Q1–Q5 | Individual survey questions |
| `task` | S06, S14 | Actionable work with sub-tasks |
| `learning-note` | S07, S13, S18, S22, S30 | Book/course synthesis |
| `daily-journal` | S08 | Daily reflections |
| `academic-reference` | S09 | Citable academic sources |

---

> [!tip] ➕ Add Your Own Frame
> 1. Choose a template from `templates/core/`
> 2. Duplicate and rename: `S32-[Type]-[Subject].md`
> 3. Fill in the YAML frontmatter
> 4. Add `kf-references: ["KF-MOCk0s-0000000001"]` to connect back here
> 5. Your frame is now part of the knowledge graph!

---
*KOS Master Map of Content — v2.0.0 — 22 Sample Frames — Updated 2026-03-27*
