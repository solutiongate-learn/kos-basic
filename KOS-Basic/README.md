# Knowledge Operating System (KOS) v2.1.0

**Production-ready framework for capturing, organizing, and leveraging knowledge at scale—across individuals, teams, and organizations.**

KOS is a lightweight, open-source system that brings structure to knowledge work without rigid constraints. Built on atomic Knowledge Frames and blockchain-inspired architecture principles, it works with tools you already use: Obsidian, VS Code, Claude, ChatGPT, or any Markdown editor.

**Free to use. Free forever. Contributions appreciated.**

---

## What You Get

### 📚 Comprehensive Guides (7 total)
- **[QUICK-START-5MIN](./guides/QUICK-START-5MIN.md)** — Get running in 5 minutes
- **[QUICK-START-15MIN](./guides/QUICK-START-15MIN.md)** — Deep dive into core concepts
- **[QUICK-START-30MIN](./guides/QUICK-START-30MIN.md)** — Full workflow walkthrough
- **[OBSIDIAN-SETUP](./guides/OBSIDIAN-SETUP.md)** — Using KOS in Obsidian
- **[TEAM-SETUP](./guides/TEAM-SETUP.md)** — Collaborative knowledge management
- **[GITHUB-SETUP](./guides/GITHUB-SETUP.md)** — Federation and distributed repos
- **[AI-CONTEXT-MANAGEMENT](./guides/AI-CONTEXT-MANAGEMENT.md)** — Use KOS as AI's personal knowledge vault

### 📖 Reference Documentation (4 total)
- **[ARCHITECTURE](./docs/ARCHITECTURE.md)** — System design, data model, and principles
- **[METADATA-SCHEMA](./docs/METADATA-SCHEMA.md)** — Complete YAML front matter specification
- **[BEST-PRACTICES](./docs/BEST-PRACTICES.md)** — Patterns that work at scale
- **[FAQ](./docs/FAQ.md)** — 90+ questions answered

### 🎯 Ready-to-Use Templates (13 total)

**Core Knowledge Frames:**
- Research Note
- Meeting Note
- Project Log
- Decision Log
- Learning Note

**Domain-Specific:**
- Research Protocol
- Experiment Tracker
- Literature Review
- Team Retrospective
- Product Requirement
- User Research
- Incident Report
- AI Agent Instructions

All templates include metadata, examples, and best-practice patterns.

---

## Your Path Through KOS

### 👤 **Individual Learner**
Want to capture what you're learning and build a personal knowledge base?

**Start here:** [QUICK-START-5MIN](./guides/QUICK-START-5MIN.md) → [Learning Note template](./templates/core/learning-note.md) → Review [example learning journey](./examples/example-learning-journey/)

**Why KOS:** Structure without friction. Your notes compound over time into searchable, reusable knowledge.

---

### 🤝 **Team Lead**
Building shared knowledge systems for your team?

**Start here:** [TEAM-SETUP](./guides/TEAM-SETUP.md) → [Meeting Note template](./templates/core/meeting-note.md) → [BEST-PRACTICES](./docs/BEST-PRACTICES.md)

**Why KOS:** Decentralized but queryable. Teams keep their own repos; federation syncs across organizations without a central server.

---

### 🔬 **Researcher**
Running studies, collecting data, tracking experiments?

**Start here:** [QUICK-START-30MIN](./guides/QUICK-START-30MIN.md) → [Research Protocol](./templates/domain-specific/research-protocol.md) → [Experiment Tracker](./templates/domain-specific/experiment-tracker.md)

**Why KOS:** Temporal architecture with timestamps and event logs. Scientific reproducibility built in. Share datasets across repositories using GitHub Federation.

---

### 💻 **Developer**
Integrating KOS into your application or workflow?

**Start here:** [ARCHITECTURE](./docs/ARCHITECTURE.md) → [METADATA-SCHEMA](./docs/METADATA-SCHEMA.md) → [GitHub Federation](./guides/GITHUB-SETUP.md)

**Why KOS:** Tool-agnostic format. Parse with any language. Extend with custom metadata. Build on solid architectural foundations.

---

### 👨‍🏫 **Educator**
Teaching with knowledge systems or creating learning materials?

**Start here:** [Learning Note template](./templates/core/learning-note.md) → [example learning journey](./examples/example-learning-journey/) → [OBSIDIAN-SETUP](./guides/OBSIDIAN-SETUP.md)

**Why KOS:** Students own their knowledge graphs. Transparent metadata. Builds critical thinking about how knowledge connects.

---

### 🤖 **AI Integrator**
Using Claude, ChatGPT, or other AI as part of your knowledge workflow?

**Start here:** [AI-CONTEXT-MANAGEMENT](./guides/AI-CONTEXT-MANAGEMENT.md) → [KF-AI-Agent-Instructions](./templates/v2.1-ai-agents/KF-AI-Agent-Instructions.md) → [ARCHITECTURE](./docs/ARCHITECTURE.md)

**Why KOS:** Three-layer context system prevents AI hallucination. Keep source material, curated wiki, and instructions separate. Feed AI your entire vault as grounding truth.

---

## Current Capabilities (v2.1.0)

✅ **Core System**
- Atomic Knowledge Frame structure (YAML + Markdown)
- Tool-agnostic: works with Obsidian, VS Code, Claude, ChatGPT, any editor
- Comprehensive metadata schema for machine readability
- Git-friendly: merge-friendly, diff-clear format

✅ **Guides & Documentation**
- 7 guides covering quick-start through advanced workflows
- 4 reference documents for architecture and schema
- 13 ready-to-use templates across domains
- 90+ FAQ questions answered

✅ **AI Integration**
- Three-layer context management (sources/wiki/instructions)
- AI Agent instruction templates
- Context management guide for Claude, ChatGPT, Gemini
- Anti-hallucination patterns

✅ **Collaboration**
- GitHub Federation for multi-repo knowledge sharing
- Decentralized workflows without central servers
- CC-BY-SA 4.0 licensing for sharing improvements

---

## Coming Soon (v2.2)

🔜 **Temporal Architecture**
- Event logs and timestamped knowledge
- Scientific research tracking
- Data collection and analysis workflows
- Temporal querying across repositories

🔜 **Enhanced Metadata**
- Richer relationship types (depends-on, conflicts-with, extends, etc.)
- Knowledge graph visualization
- Automated indexing and discovery

🔜 **Advanced Federation**
- Cross-repo search
- Automated sync patterns
- Conflict resolution strategies

---

## Example: 14-Day Learning Journey

See how a learner used KOS to build a focused learning trajectory:

**Day 1:** [Reading Deep Work](./examples/example-learning-journey/day1-learning-note.md) — Captured initial insights on focus and flow  
**Day 3:** [Research Neuroscience](./examples/example-learning-journey/day3-research-note.md) — Investigated science behind sustained attention  
**Day 7:** [Design Time-Blocking System](./examples/example-learning-journey/day7-idea-capture.md) — Synthesized learning into actionable system  
**Day 14:** [Commit to Implementation](./examples/example-learning-journey/day14-decision-log.md) — Decision to integrate into daily practice

**Result:** Compounding knowledge. Each frame built on previous ones. Searchable archive. Reusable patterns.

---

## How KOS Compares

| Feature | KOS | Obsidian | Notion | Roam |
|---------|-----|----------|--------|------|
| **Local-first files** | ✅ YAML + MD | ✅ YAML + MD | ❌ Proprietary | ❌ Proprietary |
| **Merge-friendly** | ✅ Git native | ✅ Git native | ❌ Real-time sync | ❌ Real-time sync |
| **Portable format** | ✅ Standard Markdown | ✅ Standard Markdown | ❌ Export only | ❌ Export only |
| **AI context ready** | ✅ Three-layer system | ⚠️ Requires setup | ⚠️ Requires setup | ⚠️ Requires setup |
| **Federation** | ✅ Built-in | ❌ Not supported | ❌ Not supported | ❌ Not supported |
| **Scientific tracking** | ✅ v2.2 roadmap | ❌ Not supported | ⚠️ Custom setup | ❌ Not supported |
| **Free forever** | ✅ CC-BY-SA 4.0 | ✅ Open source | ❌ Paid tiers | ❌ Paid tiers |

---

## Getting Started: 3 Options

### Option 1: Try Right Now (5 minutes)
```bash
git clone https://github.com/solutiongate-learn/kos-basic.git
cd kos-basic
# Open README in any Markdown editor
# Read QUICK-START-5MIN guide
```

### Option 2: Integrate with Obsidian (15 minutes)
Follow [OBSIDIAN-SETUP](./guides/OBSIDIAN-SETUP.md) to configure KOS in your vault.

### Option 3: Set Up for Team Collaboration (30 minutes)
Follow [TEAM-SETUP](./guides/TEAM-SETUP.md) and [GITHUB-SETUP](./guides/GITHUB-SETUP.md) for distributed workflows.

---

## Frequently Asked Questions

**Q: How is KOS different from just using Markdown files?**  
A: KOS adds machine-readable metadata (YAML front matter), templates, and federation patterns. Your files remain pure Markdown, but they have consistent structure that tools can parse and AI can understand.

**Q: Can I use KOS without Obsidian?**  
A: Yes. KOS works with any Markdown editor: VS Code, iA Writer, Apple Notes (with conversion), or even plain text. Obsidian is recommended but not required.

**Q: How do I share knowledge across teams?**  
A: Use GitHub Federation. Each team/org maintains their own repo. KOS patterns make it easy to reference and sync knowledge across repos without a central authority.

**Q: Can AI use my KOS vault as context?**  
A: Yes. This is a core feature. Read [AI-CONTEXT-MANAGEMENT](./guides/AI-CONTEXT-MANAGEMENT.md) for how to feed your entire vault to Claude, ChatGPT, or Gemini as grounding truth.

**Q: Is this compatible with my existing knowledge base?**  
A: Mostly yes. If your notes are Markdown-based, you can adapt them to KOS structure. See [BEST-PRACTICES](./docs/BEST-PRACTICES.md) for migration patterns.

**See [FAQ](./docs/FAQ.md) for 90+ more questions.**

---

## Contributing

We welcome contributions. Submit pull requests, report issues, or create discussions. All improvements are shared back to the community under CC-BY-SA 4.0.

**Before you contribute:**
- Read [CONTRIBUTING](./CONTRIBUTING.md)
- Review [BEST-PRACTICES](./docs/BEST-PRACTICES.md)
- Check existing [issues](https://github.com/solutiongate-learn/kos-basic/issues)

---

## License

Knowledge Operating System is released under **CC-BY-SA 4.0**.

**You are free to:**
- Share and use KOS for any purpose (personal, commercial, educational)
- Modify and adapt it to your needs
- Distribute improvements back to the community

**You must:**
- Give credit to original creators
- License improvements under the same CC-BY-SA 4.0

See [LICENSE](./LICENSE) for full details.

---

## Roadmap

**v2.1.0** (Current) — Production-ready system with guides, templates, and AI integration  
**v2.2** — Temporal architecture, scientific research workflows, enhanced federation  
**v2.3** — Knowledge graph visualization, advanced querying, plugin ecosystem  

---

## Questions?

- Check [FAQ](./docs/FAQ.md) (90+ questions answered)
- Review [ARCHITECTURE](./docs/ARCHITECTURE.md) for deep dives
- Start with your path: [learner](#-individual-learner), [team](#-team-lead), [researcher](#-researcher), [developer](#-developer), [educator](#-educator), or [AI](#-ai-integrator)

**Last updated:** April 2026  
**Status:** Production ready for v2.1.0  
**License:** CC-BY-SA 4.0

---

*KOS: Where knowledge becomes compounding, shareable, and AI-ready.*