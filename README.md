# Knowledge Operating System (KOS)

**A blockchain-inspired, portable, AI-ready knowledge economy**

---

## What is KOS?

Knowledge Operating System is a **free, open-source platform** for building, organizing, and monetizing knowledge. Unlike traditional PKM tools (Obsidian, Notion, Roam), KOS is:

✅ **Portable** — Your knowledge is yours. Download, backup, migrate, share—no lock-in.
✅ **Economically Sustainable** — Creators earn 70% of revenue. Free content builds audiences.
✅ **AI-Ready** — Structured YAML metadata makes frames directly consumable by AI agents.
✅ **Quantum-Safe** — Hash algorithms can be upgraded without schema changes.
✅ **Enterprise-Grade** — Private clouds, air-gapped deployments, GCC support (Phase 3+).

---

## Quick Start (5 minutes)

### 1. **Download & Extract**
```bash
git clone https://github.com/[your-repo]/knowledge-operating-system.git
cd knowledge-operating-system
```

### 2. **Open in Obsidian**
- Download [Obsidian](https://obsidian.md) (free)
- Open `KOS-Vault` folder as a vault
- Browse `MOC-Foundation-0.md` to get oriented

### 3. **Read Your First Frame**
- Start with `KOS-Vault/Foundation-0/what-is-kos.md` (concept frame)
- Explore prerequisite chains in the graph view

### 4. **Create a Frame**
- Copy a template from `KOS-Vault/templates/`
- Fill in YAML metadata (kf-id, kf-title, kf-author, etc.)
- Submit a pull request to `frames/` directory

### 5. **Learn & Grow**
- Follow learning paths (KF-LearningPath frames)
- Earn hash-anchored credentials as you progress
- Join the creator economy (Phase 2+)

---

## Five-Layer Architecture

```
┌─────────────────────────────────────────────────────┐
│ Layer 5: Intelligence                               │
│ AI agents, RAG, process mining                      │
├─────────────────────────────────────────────────────┤
│ Layer 4: Interface                                  │
│ Obsidian, Web, App, Private Cloud                  │
├─────────────────────────────────────────────────────┤
│ Layer 3: Graph                                      │
│ Prerequisite DAG, network bridges                  │
├─────────────────────────────────────────────────────┤
│ Layer 2: Identity                                   │
│ kf-id, kf-hash, author credentials                │
├─────────────────────────────────────────────────────┤
│ Layer 1: Content                                    │
│ YAML + Markdown Knowledge Frames                   │
└─────────────────────────────────────────────────────┘
```

---

## For Different Users

### 📚 **Learners**
- Structured learning paths from foundations to expert level
- Hash-anchored credentials proving frame versions you learned
- AI tutor (Phase 3) personalized by prerequisite graph
- Offline-first — download vault, learn anywhere

👉 **Start:** `MOC-Foundation-0.md` → pick a domain → begin learning

---

### ✍️ **Creators**
- Build knowledge bases in your domain
- Monetize via buy/sell/share commerce model
- Earn 70% revenue from your frames
- Own your audience — creator subscriptions = recurring income

👉 **Start:** See `CONTRIBUTING.md` → create first frame → submit PR

---

### 🎬 **Social Creators** (YouTube, Twitter, LinkedIn, Instagram, TikTok, Podcasts)
- Companion frames for your content
- Drive traffic to KOS vault
- Convert free followers to paying subscribers
- Monetize via creator economy (Phase 2+)

👉 **Start:** Create a frame version of one of your posts → link in bio/description

---

### 🏢 **Organizations**
- Employee onboarding with structured knowledge paths
- Private vaults on your own cloud
- Air-gapped deployments for R&D labs and IP protection
- Global Capability Centers with multi-geography sync

👉 **Start:** Phase 2+ for enterprise features. Pilot with community for now.

---

## Network Effects: 5 Flywheels

1. **📚 Content Depth Loop** — More frames → richer DAG → more engagement → more creators
2. **✅ Validation Trust Loop** — More validators → higher quality → institutional confidence
3. **🤖 Agent Utility Loop** — AI adoption → better answers → more adoption
4. **🌉 Cross-Domain Bridges** — n domains → n(n-1)/2 bridge points = combinatorial value
5. **🔗 Portability Flywheel** — Frictionless exit = network growth (no lock-in)

---

## Phase Roadmap

| Phase | Timeline | Focus | Status |
|-------|----------|-------|--------|
| **1** | Now | Schema + GitHub + Obsidian | 🟡 In Progress |
| **2** | 6-18 mo | Author Economy + Web | ⏳ Planned |
| **3** | 18-36 mo | Enterprise + App | ⏳ Planned |
| **4** | 36+ mo | Intelligence + Protocol | ⏳ Planned |
| **5** | Quantum-Era | Post-Quantum Crypto + QML | ⏳ Future |

---

## Directory Structure

```
knowledge-operating-system/
├── README.md                      (this file)
├── QUICK-START.md                (Obsidian setup)
├── CONTRIBUTING.md               (Frame submission)
├── ROADMAP.md                    (Phase 1 checklist)
├── KOS-Pitch-Deck.pptx           (Promo slides)
├── KOS-Vault/                    (Your knowledge base)
│   ├── MOC-Foundation-0.md
│   ├── Foundation-0/
│   ├── templates/
│   │   ├── KF-ConceptExplainer.md
│   │   ├── KF-TechniqueGuide.md
│   │   ├── KF-Implementation.md
│   │   ├── KF-Comparison.md
│   │   ├── KF-LearningPath.md
│   │   └── KF-GlossaryTerm.md
│   └── KOS-VAULT-INDEX.json
├── .kos/
│   ├── scripts/
│   │   ├── validate-graph.py
│   │   ├── build-index.py
│   │   ├── generate-id.py
│   │   └── export-process-log.py
│   └── SCHEMA-v1.0.yaml
└── docs/                         (GitHub Pages)
    ├── index.html
    └── architecture.md
```

---

## Frame Format

Every frame is a YAML + Markdown file:

```yaml
---
kf-id: "KF-XXXXX-1234567890"
kf-slug: "what-is-kos"
kf-title: "What is KOS?"
kf-author: "your-username"
kf-status: "draft|review|published"
kf-created: "2026-03-31"
kf-version: "1.0.0"
kf-level: 1
kf-domain: "foundation"
kf-template: "concept"
kf-visibility: "public"
kf-license: "cc-by-4.0"
kf-prerequisites: []
---

## Content starts here

Your markdown content...
```

**See templates in `KOS-Vault/templates/` for complete examples.**

---

## Contribute

Three ways to contribute:

### 1. **Create Frames** (Most valuable)
- Copy template from `templates/`
- Write & submit via PR
- See `CONTRIBUTING.md` for details

### 2. **Validate Frames** (Help quality)
- Review PRs
- Check prerequisites & tags
- Test code implementations

### 3. **Build Domains** (Shape roadmap)
- Design new knowledge domain
- Write MOC frame
- Create 5-10 foundational frames

---

## Resources

- **📋 Quick Start:** [QUICK-START.md](QUICK-START.md)
- **✍️ Contributing:** [CONTRIBUTING.md](CONTRIBUTING.md)
- **🗺️ Roadmap:** [ROADMAP.md](ROADMAP.md)
- **🎬 Pitch Deck:** [KOS-Pitch-Deck.pptx](KOS-Pitch-Deck.pptx)
- **🏗️ Architecture:** See `KOS-Vault/KOS-ARCHITECTURE-OVERVIEW.html`

---

**Knowledge Frames outlive any platform. Build with us.**

Made with 💙 by Sudhanshu Singh and contributors.
