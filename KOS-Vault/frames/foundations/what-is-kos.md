---
kf-id: "KF-00001-20260331"
kf-slug: "what-is-kos"
kf-title: "What is KOS?"
kf-author: "sudhanshu-singh"
kf-created: "2026-03-31"
kf-version: "1.0.0"
kf-status: "published"
kf-level: 1
kf-domain: "foundation"
kf-template: "concept"
kf-tags: ["#concept", "#foundation", "#kos-core"]
kf-visibility: "public"
kf-license: "cc-by-4.0"
kf-prerequisites: []
---

# What is KOS?

## Overview

The **Knowledge Operating System** (KOS) is a free, open-source platform for building, organizing, and monetizing knowledge. Unlike traditional personal knowledge management tools (Obsidian, Notion, Roam), KOS is designed for **portability, economy, and AI compatibility**.

Think of KOS as the operating system for human knowledge — just as an OS manages files and programs on a computer, KOS manages knowledge frames and their relationships.

## Why It Exists

For centuries, knowledge has been trapped in three places:

1. **Books** — Locked in print, hard to update
2. **Universities** — Gatekept by institutions
3. **Private notes** — Scattered across devices, lost when devices fail

KOS solves this by making knowledge:
- **Portable** — Download your vault, leave anytime
- **Economic** — Creators earn 70% of revenue
- **AI-compatible** — Structured so machines understand it
- **Decentralized** — No single company controls it

## Five Layers

KOS is built in five layers:

```
Layer 5: Intelligence
├─ AI agents, RAG, process mining
├─
Layer 4: Interface
├─ Obsidian, Web, App, Private Cloud
├─
Layer 3: Graph
├─ Prerequisite DAG, knowledge network
├─
Layer 2: Identity
├─ kf-id, kf-hash, author credentials
├─
Layer 1: Content
└─ YAML + Markdown Knowledge Frames
```

**Content is atoms.** Frames are the irreducible units of knowledge.

## Core Concepts

### Knowledge Frame (KF)
A single unit of knowledge: concept, technique, implementation, or learning path. Every frame is YAML + Markdown.

```yaml
---
kf-id: "KF-00001-20260331"
kf-slug: "what-is-kos"
kf-title: "What is KOS?"
---
# Markdown content below
```

### Three Identifiers
- **kf-slug** — Human-readable ("what-is-kos")
- **kf-id** — Permanent, hash-based (never changes)
- **kf-hash** — Content hash (proves you read exact version)

### Prerequisites & DAG
Frames form a Directed Acyclic Graph (DAG):
- Foundation frames have no prerequisites
- Intermediate frames depend on foundation
- Advanced frames depend on intermediate

No circular dependencies = clean learning paths.

### Portability
Your knowledge is yours. Download the vault, you own it. Migrate anywhere.

### Economy
- **Buy** — One-time frame purchase
- **Sell** — Earn 70% of sales
- **Share** — Free to build audience

## Who It's For

**Learners**
- Structured learning paths
- Offline-first (download & read anywhere)
- Hash-anchored credentials

**Creators**
- Build knowledge bases
- Monetize your expertise
- Own your audience

**Organizations**
- Employee onboarding
- Private clouds
- Air-gapped R&D labs

**AI Agents**
- Structured frames = consumable by machines
- MCP server for autonomous access
- RAG-ready metadata

## Compared to Alternatives

| Feature | Obsidian | Notion | Roam | KOS |
|---------|----------|--------|------|-----|
| Offline-first | ✅ | ❌ | ❌ | ✅ |
| Portable | ⚠️ | ❌ | ❌ | ✅ |
| Monetizable | ❌ | ❌ | ❌ | ✅ |
| AI-ready | ❌ | ⚠️ | ❌ | ✅ |
| Free | ✅ | ⚠️ | ⚠️ | ✅ |
| Open-source | ⚠️ | ❌ | ❌ | ✅ |

KOS **uses** Obsidian as a front-end. Your KOS vault works perfectly in Obsidian, with graph view, backlinks, and local search.

## Getting Started

1. **Download:** Clone from GitHub
2. **Open:** Extract into Obsidian
3. **Read:** Start with [[moc-foundation-0]]
4. **Create:** Follow [[how-to-create-frames]]
5. **Contribute:** Submit via GitHub PR

## Why Now?

Knowledge creation has exploded (blogs, YouTube, Medium, Twitter) but:
- No unified structure
- Creators don't earn
- Content is siloed
- Machines can't understand it

**KOS solves these by design.**

## Next Steps

- [[why-kos-matters]] — Practical applications
- [[yaml-schema-basics]] — How frames are structured
- [[three-identifier-system]] — IDs explained

---

**Status:** Published
**Level:** Beginner (assumes no prior knowledge)
**Time to Read:** 8 minutes
**License:** CC-BY-4.0
