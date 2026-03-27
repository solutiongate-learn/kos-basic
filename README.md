# KOS Basic — Knowledge Operating System

> **Build a knowledge graph that compounds like interest. Blockchain-inspired. Local-first. Free forever.**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Obsidian](https://img.shields.io/badge/Obsidian-Compatible-7c3aed)](https://obsidian.md)
[![Version](https://img.shields.io/badge/Version-0.1.0-blue)](CHANGELOG.md)
[![Frames](https://img.shields.io/badge/Sample%20Frames-22-orange)](samples/)

---

## The Problem

Knowledge workers spend **19% of their time** searching for information that already exists somewhere (McKinsey). When a senior employee leaves, **42% of institutional knowledge** walks out permanently (IDC).

Existing tools answer the wrong question. They ask: *"How do I store my notes?"*

KOS asks: **"How do I ensure my knowledge is structured, verifiable, portable, and useful for the next 20 years?"**

---

## What KOS Does

KOS is an **open-source knowledge architecture** — not another note-taking app. It turns your notes into a structured, interconnected knowledge graph with three properties no other tool provides:

### 1. Structured Knowledge Frames
Every piece of knowledge becomes an atomic **Knowledge Frame** — a Markdown file with a standardised 5-layer YAML schema. Frames link to each other, forming a navigable knowledge graph.

### 2. Blockchain-Inspired Integrity
When you publish a frame, KOS computes a **SHA-256 hash** of its content. The frame becomes tamper-evident — provably unchanged since publication. Updates create new versions linked via `kf-parent-id`, forming a verifiable history chain.

### 3. Local-First, Forever Portable
Your vault lives on your device. Plain Markdown files. No account required. No cloud dependency. Opens in any text editor — today and in 30 years.

---

## Quick Start (3 Steps)

### Prerequisites
- [Obsidian](https://obsidian.md) (free download)
- Git (optional — for version control)

### Step 1 — Download

```bash
git clone https://github.com/YOUR-USERNAME/kos-basic.git
```

Or download the ZIP from the [Releases](../../releases) page.

### Step 2 — Open in Obsidian

1. Open Obsidian
2. Click **"Open folder as vault"**
3. Select the `KOS-Basic/` folder
4. Obsidian will index the vault in ~5 seconds

### Step 3 — Explore

Open `HOME.md` or navigate to `samples/S00-MOC-KOSPilotProject.md` — the **Master Map of Content** that shows all 22 sample frames as an interactive knowledge graph.

Press `Ctrl/Cmd + G` to open the **Graph View** and see the full connection map.

---

## What's Included

### 16 Core Templates

Structured blueprints for different types of knowledge work:

| Category | Templates |
|----------|-----------|
| **Knowledge & Research** | Research Note, Learning Note, Academic Reference |
| **Projects & Decisions** | Project Brief, Decision Log, Task |
| **Collaboration** | Meeting Minutes, Survey Master, Survey Question |
| **Personal** | Daily Journal |
| **Media** | Video, Audio, Image, Document, Transcript |
| **Sharing** | Template Manifest (for packaging and sharing templates) |

### 22 Sample Knowledge Frames

Fully populated examples demonstrating KOS across 7 domains. Every frame is immediately usable and shows how to customise the system for your context.

#### Technology (6 frames)
- **S01 — Blockchain + Knowledge** — Why content addressing and hash-linked provenance belong in knowledge management
- **S03 — Obsidian Frontend Decision** — Architecture decision record with 4 options evaluated on 6 criteria
- **S09 — Nakamoto 2008** — Academic reference with APA/BibTeX citation and relevance analysis
- **S19 — AI + Knowledge Management** — RAG architecture, structured vs unstructured data for LLMs, local AI setup
- **S31 — Blockchain Provenance** — Deep dive into kf-hash, kf-parent-id, kf-chain — the KOS Integrity Layer

#### Knowledge & Strategy (5 frames)
- **S10 — Open Source Knowledge Ecosystems** — How communities (Wikipedia, GitHub, Obsidian) build and share knowledge
- **S11 — Knowledge Frame Schema Design** — Architecture decision: why KOS uses a 5-layer YAML schema over alternatives
- **S13 — Network Effects in Knowledge Sharing** — Why connected knowledge wins — 4 types of knowledge network effects
- **S24 — Knowledge Management ROI** — Sector-specific ROI: Healthcare 930%, Education 1,712%, Legal 1,375%
- **S28 — Competitive Landscape** — KOS vs Notion/Roam/Obsidian/Logseq feature matrix and differentiation

#### Healthcare & Education (2 frames)
- **S02 — Healthcare Knowledge Base** — Clinical knowledge management pilot for a 12-nurse ward
- **S20 — Education KOS** — University deployment: personal → cohort → institutional knowledge

#### Product & Operations (4 frames)
- **S04 — Architecture Review Meeting** — Meeting minutes with decisions, action items, and follow-ups
- **S14 — GitHub Release Task** — 10-step release checklist with sub-tasks and pre-launch checklist
- **S06 — Vault Backup Task** — Automated git-based backup with cron scripts
- **S05 — Employee Wellbeing Survey** — Complete 5-question survey system with Q1–Q5 child frames

#### Knowledge Methodology (4 frames)
- **S07 — Building a Second Brain** — Forte's PARA + CODE methods mapped to KOS templates
- **S18 — Zettelkasten Method** — Luhmann's system: 4 note types → KOS template mapping
- **S22 — OKR Framework** — Doerr's OKRs: ProjectBrief = Objective, Task = Key Result
- **S30 — Jobs-to-Be-Done** — Christensen's JTBD: 5 jobs KOS gets hired for

#### Personal (1 frame)
- **S08 — Daily Journal** — Reflective journaling with mood/energy tracking and knowledge connections

---

## The Knowledge Frame Schema

Every frame uses the same 5-layer YAML frontmatter:

```yaml
---
# LAYER 1: IDENTITY — unique, immutable identifiers
kf-id: "KF-RNex01-2603270001"    # Content address (set once)
kf-hash: null                     # SHA-256 (set on publish)
kf-version: "1.0.0"
kf-parent-id: null               # Previous version pointer
kf-chain: []                     # Full ancestry path

# LAYER 2: CONTENT — what this frame is
kf-template: "research-note"
kf-title: "Your title here"
kf-status: "draft"               # draft | review | published | archived
kf-author: "your-name"

# LAYER 3: CLASSIFICATION — how to find it
kf-domain: "technology"
kf-tags: ["#topic#subtopic"]

# LAYER 4: RELATIONSHIPS — how it connects
kf-references: ["KF-ID-1"]      # Linked frames
kf-links:
  - url: "https://..."
    title: "External source"

# LAYER 5: AUDIT — provenance and metadata
kf-created: "2026-03-27T00:00:00Z"
kf-summary: "One-paragraph description"
kf-properties: {}                # Template-specific fields
---
```

---

## Use Cases

### For Individuals
- **Personal knowledge vault** — Capture learnings, book notes, and ideas in a system that compounds
- **Career portfolio** — Published frames with SHA-256 hashes prove what you know and when you documented it
- **AI-ready knowledge** — Pair with Ollama for a private AI assistant that knows your entire vault

### For Teams
- **Decision records** — Never lose the "why" behind a decision. Immutable once published.
- **Meeting minutes** — Action items tracked, decisions preserved, institutional memory maintained
- **Onboarding** — New team members navigate the knowledge graph instead of reading dead wikis

### By Domain
- **Healthcare** — Clinical guidelines with audit trails, shift handover knowledge, HIPAA-compliant local storage
- **Education** — Student knowledge portfolios (200-400 frames over 4 years), research note management
- **Legal & Consulting** — Client matter knowledge, advice provenance, methodology documentation
- **Technology** — Architecture Decision Records (ADRs), post-mortems with root cause chains, sprint retrospectives

---

## Vault Structure

```
KOS-Basic/
├── README.md                        ← You are here
├── HOME.md                          ← Obsidian home screen
├── samples/                         ← 27 ready-to-use Knowledge Frames
│   ├── S00-MOC-KOSPilotProject.md   ← START HERE — Master map
│   ├── S01–S31 ...                  ← 22 main sample frames
│   └── S05-Q1–Q5 ...               ← 5 survey question frames
├── templates/
│   └── core/                        ← 16 base Knowledge Frame templates
├── docs/                            ← Additional documentation
└── .obsidian/                       ← Pre-configured vault settings
```

---

## Obsidian Setup (Recommended Plugins)

KOS works with vanilla Obsidian. These free community plugins enhance the experience:

| Plugin | Purpose | Priority |
|--------|---------|----------|
| **Dataview** | Query frames dynamically — create dashboards and filtered lists | Recommended |
| **Templater** | Auto-fill YAML fields when creating new frames | Recommended |
| **Calendar** | Navigate Daily Journal frames by date | Optional |
| **Graph Analysis** | Enhanced knowledge graph exploration | Optional |

---

## Roadmap

| Phase | Timeline | Focus |
|-------|----------|-------|
| **v0.1 — Basic** (current) | Q2 2026 | 16 templates + 22 sample frames + GitHub launch |
| **v0.2 — Domain Packs** | Q3 2026 | Community-contributed Education, Healthcare, Legal template packs |
| **v0.3 — Knowledge Commons** | Q4 2026 | Public registry for published frame hashes |
| **v1.0 — Collaboration** | Q1 2027 | Multi-user knowledge sharing and community features |

---

## Contributing

We welcome contributions — especially **domain template packs** for fields we haven't covered.

### How to contribute a template
1. Fork this repository
2. Create your template following the KOS schema
3. Add 3+ sample frames demonstrating use
4. Submit a Pull Request

### Community
- **GitHub Discussions** — Q&A, ideas, show your vault
- **Issues** — Bug reports and feature requests

---

## Why "Blockchain-Inspired"?

KOS borrows two architectural concepts from Bitcoin — not cryptocurrency:

1. **Content addressing** — Each frame has a unique ID and a SHA-256 content hash. Anyone can verify a frame's integrity without a central server.
2. **Hash-linked chains** — Updates create new versions linked via `kf-parent-id`, forming an immutable history. Like Git commits for knowledge.

This means a Knowledge Frame, once published, is provably yours, timestamped, and verifiable. For healthcare, legal, and research professionals, this is the difference between evidence and assertion.

Read the full technical deep-dive: `samples/S31-ResearchNote-BlockchainProvenance.md`

---

## FAQ

**Do I need Obsidian?**
No. KOS frames are plain Markdown. They work in VS Code, Typora, iA Writer, or any text editor. Obsidian is recommended because it renders the knowledge graph, callout blocks, and Mermaid diagrams.

**Is this really free?**
Yes. KOS Basic is MIT-licensed. Always free, always open source.

**How do I migrate existing notes?**
Add the YAML frontmatter to your existing Markdown files progressively. KOS frames and plain notes coexist in the same vault.

**Can teams use this?**
Yes. Share the vault via Git. Published frames (with `kf-hash`) are immutable — no merge conflicts on published knowledge.

---

## License

MIT License — use it, fork it, build on it.

---

## Acknowledgements

KOS builds on the work of: [Obsidian](https://obsidian.md), Satoshi Nakamoto's [Bitcoin whitepaper](https://bitcoin.org/bitcoin.pdf), Kleppmann et al.'s [Local-First Software](https://www.inkandswitch.com/local-first/), Sönke Ahrens' [How to Take Smart Notes](https://takesmartnotes.com/), Tiago Forte's [Building a Second Brain](https://www.buildingasecondbrain.com/).

---

*KOS Basic v0.1.0 — Open Source Knowledge Infrastructure*
*Start here: `samples/S00-MOC-KOSPilotProject.md`*
