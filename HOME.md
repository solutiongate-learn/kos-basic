# KOS — Knowledge Operating System

> **Structured knowledge that compounds. Blockchain-inspired provenance. Local-first, forever portable.**

Welcome to **KOS Basic** — the free, open-source foundation for structured knowledge management. KOS transforms scattered notes into a verifiable, interconnected knowledge graph that gets more valuable over time.

---

## Quick Actions

- **[[S00-MOC-KOSPilotProject|🗺️ Explore the sample knowledge graph]]** — Start here. See all 22 frames connected.
- **[[S31-ResearchNote-BlockchainProvenance|🔬 Understand how KOS works]]** — The blockchain-inspired Integrity Layer explained.
- **[[S28-ResearchNote-CompetitiveLandscape|📊 See how KOS compares]]** — Feature matrix vs Notion, Roam, Obsidian, Logseq.
- **[[S24-ResearchNote-KnowledgeManagementROI|💰 The business case for KOS]]** — ROI calculations by sector.

---

## Templates — Core Library

KOS ships with **16 core templates** — structured blueprints for different types of knowledge work.

### Knowledge & Research
| Template | File | Use For |
|----------|------|---------|
| Research Note | [[KF-ResearchNote]] | Synthesised research findings with evidence tracking |
| Learning Note | [[KF-LearningNote]] | Book/course synthesis with spaced repetition |
| Academic Reference | [[T10-AcademicReference]] | Citable sources with APA/BibTeX citations |

### Projects & Decisions
| Template | File | Use For |
|----------|------|---------|
| Project Brief | [[KF-ProjectBrief]] | Project definition with scope, timeline, and risks |
| Decision Log | [[KF-DecisionLog]] | Architectural and strategic decisions with rationale |
| Task | [[KF-Task]] | Actionable work with sub-tasks and dependencies |

### Collaboration
| Template | File | Use For |
|----------|------|---------|
| Meeting Minutes | [[KF-MeetingMinutes]] | Meeting records with decisions and action items |
| Survey Master | [[KF-Survey]] | Multi-question survey design and analysis |
| Survey Question | [[T06-SurveyQuestion]] | Individual question with response format |

### Personal
| Template | File | Use For |
|----------|------|---------|
| Daily Journal | [[KF-DailyJournal]] | Daily reflections with mood/energy tracking |

### Media
| Template | File | Use For |
|----------|------|---------|
| Video | [[T12-MediaVideo]] | Video notes with chapter index and insights |
| Audio | [[T13-MediaAudio]] | Podcast/recording notes with timestamps |
| Image | [[T14-MediaImage]] | Image documentation with metadata and analysis |
| Document | [[T15-MediaDocument]] | External document summaries and key extracts |
| Transcript | [[T16-MediaTranscript]] | Speaker-labelled transcriptions with timestamps |

### Sharing
| Template | File | Use For |
|----------|------|---------|
| Template Manifest | [[T11-TemplateManifest]] | Packaging and sharing template packs with the community |

---

## Sample Frames — Learn by Example

> [!tip] Start at [[S00-MOC-KOSPilotProject|🗺️ S00 — Master Map of Content]]
> The MOC is the central hub — it shows how all 22 sample frames connect to each other in a live knowledge graph.

| # | Frame | Template | Domain |
|---|-------|----------|--------|
| S00 | [[S00-MOC-KOSPilotProject\|🗺️ Master Map of Content]] | Map of Content | Navigation |
| S01 | [[S01-ResearchNote-BlockchainKnowledge\|🔬 Blockchain + Knowledge]] | Research Note | Technology |
| S02 | [[S02-ProjectBrief-HealthcareKnowledgeBase\|📋 Healthcare Pilot]] | Project Brief | Healthcare |
| S03 | [[S03-DecisionLog-ObsidianFrontend\|⚖️ Obsidian Frontend]] | Decision Log | Technology |
| S04 | [[S04-MeetingMinutes-ArchitectureReview\|📋 Architecture Review]] | Meeting Minutes | Technology |
| S05 | [[S05-SurveyMaster-EmployeeWellbeing\|📊 Employee Wellbeing]] | Survey Master | HR |
| S06 | [[S06-Task-AutomatedVaultBackup\|✅ Vault Backup]] | Task | Operations |
| S07 | [[S07-LearningNote-BuildingSecondBrain\|📖 Building a Second Brain]] | Learning Note | Methodology |
| S08 | [[S08-DailyJournal-20260327\|📔 Daily Journal]] | Daily Journal | Personal |
| S09 | [[S09-AcademicReference-Nakamoto2008\|📚 Nakamoto 2008]] | Academic Reference | Research |
| S10 | [[S10-ResearchNote-OpenSourceBusinessModels\|🔬 Open Source Ecosystems]] | Research Note | Community |
| S11 | [[S11-DecisionLog-KnowledgeFrameSchema\|⚖️ Schema Design]] | Decision Log | Technology |
| S13 | [[S13-LearningNote-PlatformEconomics\|📖 Network Effects]] | Learning Note | Knowledge |
| S14 | [[S14-Task-GitHubRelease\|✅ GitHub Release]] | Task | Operations |
| S18 | [[S18-LearningNote-ZettelkastenMethod\|📖 Zettelkasten Method]] | Learning Note | Methodology |
| S19 | [[S19-ResearchNote-AIandKnowledgeManagement\|🔬 AI + Knowledge]] | Research Note | Technology |
| S20 | [[S20-ProjectBrief-EducationKOS\|📋 Education KOS]] | Project Brief | Education |
| S22 | [[S22-LearningNote-OKRFramework\|📖 OKR Framework]] | Learning Note | Strategy |
| S24 | [[S24-ResearchNote-KnowledgeManagementROI\|🔬 KM ROI Business Case]] | Research Note | Business |
| S28 | [[S28-ResearchNote-CompetitiveLandscape\|🔬 Competitive Landscape]] | Research Note | Strategy |
| S30 | [[S30-LearningNote-JobsToBeDone\|📖 Jobs-to-Be-Done]] | Learning Note | Product |
| S31 | [[S31-ResearchNote-BlockchainProvenance\|🔬 Blockchain Provenance]] | Research Note | Technology |

---

## Your Knowledge Frames

Ready to create your own frames? Here's how:

1. **Choose a template** from `templates/core/` that fits your knowledge type
2. **Duplicate it** (right-click → "Make a copy" in Obsidian)
3. **Move it** to a new folder called `20_Frames/`
4. **Rename it** using the KOS naming convention: `KF-[Type]-[Subject].md`
5. **Fill in the YAML frontmatter** — the inline comments guide you through each field
6. **Write your content** in the Markdown body below the frontmatter
7. **Add connections** — link to other frames using `[[wikilinks]]` and `kf-references`

---

## Vault Structure

```
KOS-Basic/
├── HOME.md                  ← You are here
├── samples/                 ← 27 ready-to-use Knowledge Frames
│   ├── S00-MOC-...          ← Master Map of Content (START HERE)
│   ├── S01–S31 ...          ← Sample frames across 7 domains
│   └── S05-Q1–Q5 ...       ← Survey question frames
├── templates/
│   └── core/                ← 16 base Knowledge Frame templates
├── docs/                    ← Additional documentation
└── .obsidian/               ← Pre-configured Obsidian settings
```

---

## Core Concepts

**Knowledge Frame (KF):** The atomic unit of KOS. One Markdown file = one piece of structured knowledge, with a 5-layer YAML schema: Identity, Content, Classification, Relationships, and Audit.

**KF-ID:** Every frame gets a unique identifier in the format `KF-[6CHAR]-[10DIGIT]`. Once assigned, it never changes — even when the frame is updated.

**Immutability:** When you publish a frame (`kf-status: "published"`), its SHA-256 hash is computed and stored in `kf-hash`. From that point, the content is tamper-evident. Updates create a new frame version linked via `kf-parent-id`.

**Provenance chain:** `kf-parent-id` + `kf-chain[]` create a verifiable update history — like Git commits for knowledge. You can always trace how a piece of knowledge evolved.

**Local-first:** Your data lives on your device. No accounts, no cloud dependency, no vendor lock-in. Plain Markdown files that work in any editor for decades.

---

*KOS Basic v0.1.0 — Open Source Knowledge Infrastructure — MIT License*
