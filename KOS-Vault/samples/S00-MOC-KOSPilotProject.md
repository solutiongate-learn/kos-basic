---
kf-id: "KF-MOCk0s-0000000001"
kf-hash: null
kf-version: "2.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "map-of-content"
kf-template-version: "1.0.0"

kf-title: "🗺️ KOS Pilot Project — Master Map of Content"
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
  - "#index#overview#hub"

kf-links:
  - url: "https://github.com/sudhanshu/kos"
    title: "KOS GitHub Repository"
    type: "repository"

kf-references:
  - "KF-RNbcp31-1003260023"
  - "KF-TSK14-1003260005"
  - "KF-PBr4Mw-7612038492"
  - "KF-RNos10-1003260001"
  - "KF-PBmkt-1003260003"
  - "KF-RNcl28-1003260020"

kf-rating: null
kf-summary: "Master Map of Content for the KOS Pilot Project. Contains the full Mermaid knowledge graph, directory of all 31 sample frames, and navigation guide for the KOS vault. Start here."

kf-properties:
  frame-count: 31
  domains-covered: ["technology", "business", "healthcare", "education", "personal", "product", "meta"]
  template-types-demonstrated: ["research-note", "project-brief", "decision-log", "meeting-minutes", "survey-master", "task", "learning-note", "daily-journal", "academic-reference", "map-of-content"]
---

> [!info] 🗺️ START HERE — You are at the centre of the KOS Knowledge Graph
> This is the **Master Map of Content** — your navigation hub for all 31 sample Knowledge Frames.
> **New to KOS?** Start with [[S31-ResearchNote-BlockchainKnowledgeProvenance|🔬 S31 — How KOS Works]] or [[S01-ResearchNote-BlockchainKnowledge|🔬 S01 — The Original Concept]]
> **Looking for business insights?** See the [[#Business & Strategy Cluster|Business Cluster]] below.
> **Ready to build?** See [[S14-Task-GitHubRelease|✅ S14 — GitHub Release Task]]

---

## Knowledge Graph — Full Connection Map

```mermaid
graph TD
    MOC["🗺️ S00<br/>Master Map of Content"]

    %% === TECHNOLOGY CLUSTER ===
    S01["🔬 S01<br/>Blockchain + Knowledge"]
    S31["🔬 S31<br/>Blockchain Provenance"]
    S09["📚 S09<br/>Nakamoto 2008"]
    S16["📚 S16<br/>Kleppmann 2019"]
    S15["🔬 S15<br/>Local-First Software"]
    S17["⚖️ S17<br/>Vector Search"]
    S19["🔬 S19<br/>AI + Knowledge"]
    S29["⚖️ S29<br/>Web Portal Tech Stack"]

    %% === BUSINESS & STRATEGY CLUSTER ===
    S10["🔬 S10<br/>Open Source Business"]
    S11["⚖️ S11<br/>Freemium Pricing"]
    S12["📋 S12<br/>KOS Marketplace"]
    S13["📖 S13<br/>Platform Economics"]
    S24["🔬 S24<br/>KM ROI"]
    S28["🔬 S28<br/>Competitive Landscape"]

    %% === PRODUCT & OPERATIONS CLUSTER ===
    S14["✅ S14<br/>GitHub Release Task"]
    S25["📊 S25<br/>Community Pulse Survey"]
    S26["✅ S26<br/>Community Building"]
    S27["📋 S27<br/>Marketplace Design Mtg"]

    %% === DOMAIN PILOTS CLUSTER ===
    S02["📋 S02<br/>Healthcare Pilot"]
    S20["📋 S20<br/>Education KOS"]
    S21["✅ S21<br/>Education Templates Task"]

    %% === KNOWLEDGE METHODOLOGY CLUSTER ===
    S03["⚖️ S03<br/>Obsidian Frontend"]
    S04["📋 S04<br/>Architecture Review"]
    S07["📖 S07<br/>Building Second Brain"]
    S18["📖 S18<br/>Zettelkasten Method"]
    S22["📖 S22<br/>OKR Framework"]
    S30["📖 S30<br/>Jobs-to-Be-Done"]

    %% === PEOPLE & WELLBEING CLUSTER ===
    S05["📊 S05<br/>Employee Wellbeing Survey"]
    S05Q1["Q1 Workload"]
    S05Q2["Q2 Satisfaction"]
    S05Q3["Q3 Purpose"]
    S05Q4["Q4 Remote Setup"]
    S05Q5["Q5 Suggestions"]

    %% === PERSONAL / JOURNAL CLUSTER ===
    S06["✅ S06<br/>Vault Backup Task"]
    S08["📔 S08<br/>Daily Journal 3/27"]
    S23["📔 S23<br/>Daily Journal 3/28"]

    %% === CONNECTIONS ===
    MOC --> S01
    MOC --> S09
    MOC --> S10
    MOC --> S02
    MOC --> S14
    MOC --> S31

    S01 --> S09
    S01 --> S31
    S31 --> S09
    S31 --> S15
    S31 --> S16
    S15 --> S16
    S17 --> S15
    S19 --> S17
    S19 --> S18
    S29 --> S17

    S10 --> S11
    S11 --> S12
    S12 --> S13
    S12 --> S27
    S28 --> S10
    S24 --> S02
    S24 --> S20
    S30 --> S28

    S14 --> S26
    S14 --> S25
    S26 --> S25
    S26 --> S12

    S02 --> S04
    S02 --> S05
    S02 --> S03
    S20 --> S21
    S20 --> S18
    S21 --> S12

    S04 --> S03
    S07 --> S18
    S22 --> S02
    S22 --> S14

    S05 --> S05Q1
    S05 --> S05Q2
    S05 --> S05Q3
    S05 --> S05Q4
    S05 --> S05Q5

    S08 --> S06
    S08 --> S07
    S23 --> S08
    S23 --> S14

    %% === COLOURS ===
    style MOC fill:#2563eb,color:#fff,stroke:#1e40af
    style S01 fill:#7c3aed,color:#fff
    style S31 fill:#7c3aed,color:#fff
    style S09 fill:#92400e,color:#fff
    style S16 fill:#92400e,color:#fff
    style S15 fill:#7c3aed,color:#fff
    style S17 fill:#b45309,color:#fff
    style S19 fill:#7c3aed,color:#fff
    style S29 fill:#b45309,color:#fff
    style S10 fill:#7c3aed,color:#fff
    style S11 fill:#b45309,color:#fff
    style S12 fill:#166534,color:#fff
    style S13 fill:#0e7490,color:#fff
    style S24 fill:#7c3aed,color:#fff
    style S28 fill:#7c3aed,color:#fff
    style S14 fill:#166534,color:#fff
    style S25 fill:#be185d,color:#fff
    style S26 fill:#166534,color:#fff
    style S27 fill:#0f766e,color:#fff
    style S02 fill:#166534,color:#fff
    style S20 fill:#166534,color:#fff
    style S21 fill:#166534,color:#fff
    style S03 fill:#b45309,color:#fff
    style S04 fill:#0f766e,color:#fff
    style S07 fill:#0e7490,color:#fff
    style S18 fill:#0e7490,color:#fff
    style S22 fill:#0e7490,color:#fff
    style S30 fill:#0e7490,color:#fff
    style S05 fill:#be185d,color:#fff
    style S05Q1 fill:#f9a8d4
    style S05Q2 fill:#f9a8d4
    style S05Q3 fill:#f9a8d4
    style S05Q4 fill:#f9a8d4
    style S05Q5 fill:#f9a8d4
    style S06 fill:#166534,color:#fff
    style S08 fill:#1d4ed8,color:#fff
    style S23 fill:#1d4ed8,color:#fff
```

**Colour key:**
🔵 Blue = Map of Content / Journal | 🟣 Purple = Research Notes | 🟢 Green = Projects / Tasks | 🟠 Orange = Decisions | 🩵 Teal = Meetings / Learning | 🌸 Pink = Surveys | 🟤 Brown = Academic References

---

## Frame Directory — All 31 Knowledge Frames

### 🔬 Technology Cluster

| # | Frame | Type | Summary |
|---|-------|------|---------|
| S01 | [[S01-ResearchNote-BlockchainKnowledge\|🔬 Blockchain + Knowledge Systems]] | Research Note | The original concept: why blockchain provenance belongs in knowledge architecture |
| S09 | [[S09-AcademicReference-Nakamoto2008\|📚 Nakamoto 2008]] | Academic Reference | Bitcoin whitepaper — the content-addressing inspiration |
| S15 | [[S15-ResearchNote-LocalFirstSoftware\|🔬 Local-First Software]] | Research Note | Ink & Switch's 7 ideals; KOS scores 5/7 fully |
| S16 | [[S16-AcademicRef-Kleppmann2019\|📚 Kleppmann et al. 2019]] | Academic Reference | "Local-First Software" — the academic foundation |
| S17 | [[S17-DecisionLog-VectorSearchKOS\|⚖️ Vector Search Architecture]] | Decision Log | Meilisearch + Qdrant hybrid for Knowledge Commons |
| S19 | [[S19-ResearchNote-AIandKnowledgeManagement\|🔬 AI + Knowledge Management]] | Research Note | RAG architecture; why KOS frames are AI-ready |
| S29 | [[S29-DecisionLog-TechStackWebPortal\|⚖️ Web Portal Tech Stack]] | Decision Log | Next.js + Supabase + Vercel stack decision for Phase 3 |
| S31 | [[S31-ResearchNote-BlockchainKnowledgeProvenance\|🔬 Blockchain Knowledge Provenance]] | Research Note | Deep dive: kf-hash, kf-parent-id, kf-chain — the Integrity Layer |

### 💼 Business & Strategy Cluster

| # | Frame | Type | Summary |
|---|-------|------|---------|
| S10 | [[S10-ResearchNote-OpenSourceBusinessModel\|🔬 Open Source Business Models]] | Research Note | Red Hat, HashiCorp, Grafana, MongoDB — 4 revenue patterns mapped to KOS |
| S11 | [[S11-DecisionLog-FreemiumPricing\|⚖️ Freemium Pricing Decision]] | Decision Log | 4-tier pricing: Free → Marketplace → SaaS → Consulting |
| S13 | [[S13-LearningNote-PlatformEconomics\|📖 Platform Economics]] | Learning Note | Parker/Van Alstyne: pipeline vs platform, network effects |
| S24 | [[S24-ResearchNote-KnowledgeManagementROI\|🔬 KM ROI Business Case]] | Research Note | 930% ROI (healthcare), 1,712% (education), 1,375% (legal) |
| S28 | [[S28-ResearchNote-CompetitiveLandscape\|🔬 Competitive Landscape]] | Research Note | KOS vs Notion, Roam, Obsidian, Logseq — the 3 moats |
| S30 | [[S30-LearningNote-JobsToBeDone\|📖 Jobs-to-Be-Done]] | Learning Note | Christensen's JTBD: 5 jobs KOS gets hired for |

### 🚀 Product & Operations Cluster

| # | Frame | Type | Summary |
|---|-------|------|---------|
| S12 | [[S12-ProjectBrief-KOSMarketplace\|📋 KOS Marketplace]] | Project Brief | Two-sided platform for domain knowledge templates |
| S14 | [[S14-Task-GitHubRelease\|✅ GitHub v0.1 Release]] | Task | 10 sub-tasks to launch KOS on GitHub — due 2026-04-15 |
| S25 | [[S25-SurveyMaster-GitHubCommunityPulse\|📊 Community Pulse Survey]] | Survey Master | 5-question survey for first 30 days post-launch |
| S26 | [[S26-Task-CommunityBuildingPlan\|✅ Community Building Plan]] | Task | 90-day community roadmap: seed → grow → scale |
| S27 | [[S27-MeetingMinutes-MarketplaceDesign\|📋 Marketplace Design Meeting]] | Meeting Minutes | 5 architectural decisions for the marketplace |

### 🏥 Domain Pilots Cluster

| # | Frame | Type | Summary |
|---|-------|------|---------|
| S02 | [[S02-ProjectBrief-HealthcareKnowledgeBase\|📋 Healthcare Knowledge Base]] | Project Brief | First KOS pilot: clinical knowledge management for nurses |
| S20 | [[S20-ProjectBrief-EducationKOS\|📋 KOS for Education]] | Project Brief | University deployment concept — 3-level knowledge sharing |
| S21 | [[S21-Task-EducationTemplatePack\|✅ Education Template Pack]] | Task | 7 education templates (E01–E07) for the marketplace |

### 📚 Knowledge Methodology Cluster

| # | Frame | Type | Summary |
|---|-------|------|---------|
| S03 | [[S03-DecisionLog-ObsidianFrontend\|⚖️ Obsidian as Frontend]] | Decision Log | Why Obsidian was chosen as the KOS host application |
| S04 | [[S04-MeetingMinutes-ArchitectureReview\|📋 Architecture Review Meeting]] | Meeting Minutes | Core KOS architecture decisions |
| S07 | [[S07-LearningNote-BuildingSecondBrain\|📖 Building a Second Brain]] | Learning Note | Forte's PARA method mapped to KOS templates |
| S18 | [[S18-LearningNote-ZettelkastenMethod\|📖 Zettelkasten Method]] | Learning Note | Luhmann/Ahrens: 4 note types mapped to KOS |
| S22 | [[S22-LearningNote-OKRFramework\|📖 OKR Framework]] | Learning Note | Doerr's OKRs: ProjectBrief=Objective, Task=Key Result |

### 👥 People & Wellbeing Cluster

| # | Frame | Type | Summary |
|---|-------|------|---------|
| S05 | [[S05-SurveyMaster-EmployeeWellbeing\|📊 Employee Wellbeing Survey]] | Survey Master | 5-question wellbeing survey with question navigation |
| S05-Q1 | [[S05-Q1-Workload\|Q1 Workload]] | Survey Question | Perceived workload — Likert 1–5 |
| S05-Q2 | [[S05-Q2-TeamSupport\|Q2 Team Support]] | Survey Question | Team support and collaboration rating |
| S05-Q3 | [[S05-Q3-PurposeConnection\|Q3 Purpose Connection]] | Survey Question | Alignment between role and personal values |
| S05-Q4 | [[S05-Q4-RemoteSetup\|Q4 Remote Setup]] | Survey Question | Home office adequacy assessment |
| S05-Q5 | [[S05-Q5-ImprovementSuggestion\|Q5 Improvement Suggestions]] | Survey Question | Open-ended improvement input |

### 📔 Personal / Journal Cluster

| # | Frame | Type | Summary |
|---|-------|------|---------|
| S06 | [[S06-Task-AutomatedVaultBackup\|✅ Automated Vault Backup]] | Task | Git-based daily backup automation |
| S08 | [[S08-DailyJournal-20260327\|📔 Daily Journal 2026-03-27]] | Daily Journal | Friday working session — architecture design day |
| S23 | [[S23-DailyJournal-20260328\|📔 Daily Journal 2026-03-28]] | Daily Journal | Saturday weekly review — 30+ frames milestone |

---

## How This Knowledge Graph Works

### The 5-Layer YAML Architecture

Every Knowledge Frame has the same 5-layer YAML frontmatter:

```yaml
# Layer 1: Identity
kf-id: "KF-[TYPE]-[TIMESTAMP]"     # Unique, permanent content address
kf-hash: "sha256..."               # Set on publish — tamper-evident fingerprint
kf-version: "1.0.0"

# Layer 2: Content
kf-template: "research-note"       # Which template pattern to use
kf-title: "Human-readable title"
kf-status: "draft | published"

# Layer 3: Classification
kf-domain: "technology"
kf-tags: ["#topic#subtopic"]

# Layer 4: Relationships
kf-references: ["KF-ID-1", "KF-ID-2"]   # Other frames this connects to
kf-parent-id: "KF-ID-PREV"              # Previous version (for updates)
kf-chain: ["KF-ID-1", "KF-ID-2"]        # Full ancestry path

# Layer 5: Audit
kf-created: "2026-03-27T00:00:00Z"
kf-author: "sudhanshu"
```

### The Integrity Layer (Blockchain-Inspired)

When a frame is published, a SHA-256 hash of its content is computed and stored in `kf-hash`. This creates:
- **Tamper evidence** — any change to the frame changes the hash
- **Decentralised verification** — anyone can verify integrity without a central server
- **Version chains** — `kf-parent-id` links to the previous version, creating a provable update history

See [[S31-ResearchNote-BlockchainKnowledgeProvenance|🔬 S31]] for the full technical deep-dive.

### The 10 Template Types (This Vault)

| Template | Frames in Vault | Use For |
|----------|----------------|---------|
| `research-note` | S01, S10, S15, S19, S24, S28, S31 | Synthesised research findings |
| `project-brief` | S02, S12, S20 | Project definition and planning |
| `decision-log` | S03, S11, S17, S29 | Architectural and strategic decisions |
| `meeting-minutes` | S04, S27 | Meeting records with action items |
| `survey-master` | S05, S25 | Multi-question survey frameworks |
| `task` | S06, S14, S21, S26 | Actionable work with sub-tasks |
| `learning-note` | S07, S13, S18, S22, S30 | Book/course synthesis |
| `daily-journal` | S08, S23 | Daily and weekly reflections |
| `academic-reference` | S09, S16 | Citable academic sources |
| `map-of-content` | S00 (this frame) | Navigation and overview |

---

## Start Your Own Knowledge Frame

> [!tip] ➕ Add a Frame to This Vault
> 1. Choose a template from `templates/core/` that fits your knowledge type
> 2. Duplicate it and rename: `S32-[TemplateName]-[Subject].md`
> 3. Fill in the YAML frontmatter — at minimum: `kf-id`, `kf-title`, `kf-domain`, `kf-tags`
> 4. Add a reference to this frame: `kf-references: ["KF-MOCk0s-0000000001"]`
> 5. Add a link back in this MOC's Frame Directory
> 6. Your frame is now part of the knowledge graph!

---
*KOS Master Map of Content — v2.0.0 — Updated 2026-03-27 — 31 Sample Frames*
