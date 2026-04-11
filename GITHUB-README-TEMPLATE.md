# KOS v2.0 - Knowledge Operating System

> **The Open Knowledge Standard for AI**
>
> Store, organize, and enhance your knowledge with ANY AI tool (Claude, ChatGPT, Gemini, Grok, Ollama)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Spec: CC-BY](https://img.shields.io/badge/Spec-CC--BY-blue.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9+-green)](https://python.org)
[![Obsidian Compatible](https://img.shields.io/badge/Obsidian-Compatible-purple)](https://obsidian.md)

---

## What is KOS?

KOS (Knowledge Operating System) is a **tool-agnostic, open-source standard** for organizing knowledge that works with any AI tool.

### Key Features:

✅ **Works with ANY AI**: Claude, ChatGPT, Gemini, Grok, or local LLMs (Ollama)  
✅ **Local & Private**: All data stays on your computer—no cloud required  
✅ **Blockchain-Inspired**: Cryptographic verification for knowledge integrity  
✅ **Knowledge Multiplication**: One input automatically strengthens 15+ related ideas  
✅ **Open Format**: Plain Markdown + YAML (no vendor lock-in)  
✅ **Free Forever**: MIT licensed, community-driven  

---

## Quick Start (5 Minutes)

### 1. Clone This Repository

```bash
git clone https://github.com/[YourUsername]/kos-basic.git
cd kos-basic
```

### 2. Open in Obsidian

- Download [Obsidian](https://obsidian.md) (free)
- Open Obsidian → "Open folder as vault" → select `kos-basic`
- Read `HOME.md` to start

### 3. Create Your First Frame

```bash
# Copy a template
cp templates/core/KF-ResearchNote.md 20_Frames/My-First-Frame.md

# Edit in Obsidian
# Replace [Brackets] with your content
# Save!
```

### 4. Use With Claude

1. Open your frame in Obsidian
2. Copy the content
3. Paste in [Claude.com](https://claude.com)
4. Ask: "Help me improve this KOS frame"
5. Copy improvements back

✅ **You now have KOS set up!**

---

## How It Works

### Knowledge Frames (KF)

Every piece of knowledge is a **Knowledge Frame**—a structured Markdown file with metadata:

```markdown
---
kf-id: "KF-LEARN03-202604110900"
kf-title: "Learning: AI Architectures"
kf-created: "2026-04-11"
kf-tags: ["#technology#AI#architecture"]
---

# Learning: AI Architectures

## Key Insight

Modern AI systems combine transformers, attention mechanisms, and fine-tuning...

## Applications

- Building custom AI solutions
- Understanding model behavior
- ...
```

**Every frame is:**
- 🔗 Linkable: `[[Other Frame]]`
- 🏷️ Taggable: `#domain#category#specific`
- 🔐 Verifiable: SHA-256 hash for integrity
- 📝 Versionable: Track changes over time

### The Compounding Effect

KOS's superpower: **Adding one idea strengthens many**

```
You add: "New Research Paper"
     ↓
KOS automatically updates:
- 15 related concept frames
- Link indices
- Tag hierarchies
- Contradiction checks
     ↓
Result: Your knowledge system is 15x stronger
```

---

## Choose Your AI Tool

### Claude (Recommended for beginners)

✅ **Best for**: Compounding effect, deep reasoning  
🚀 **Setup**: See `CLAUDE-INTEGRATION-GUIDE.md`

```bash
# Use Claude for enhancement
# See guide for step-by-step
```

### ChatGPT (Budget-friendly)

✅ **Best for**: Quick tagging, general use  
💰 **Cost**: Lower than Claude  
⚠️ **Note**: Compounding effect is expensive (optional)  
🚀 **Setup**: See `CHATGPT-INTEGRATION-GUIDE.md`

### Gemini (Multimodal)

✅ **Best for**: Video/image analysis, long documents  
📝 **Context**: 1M token window  
🚀 **Setup**: See `GEMINI-INTEGRATION-GUIDE.md`

### Grok (Real-time)

✅ **Best for**: Current events, real-time knowledge  
🚀 **Setup**: See `GROK-INTEGRATION-GUIDE.md`

### Local LLM / Ollama (Privacy-first)

✅ **Best for**: 100% private, no API costs  
⚠️ **Note**: Quality depends on model  
🚀 **Setup**: See `OLLAMA-INTEGRATION-GUIDE.md`

---

## Choose Your Interface

### Obsidian (Recommended)

✅ **Best for**: Knowledge visualization, graph view  
📊 Shows all your knowledge connections  
Download: https://obsidian.md

### Web Dashboard

✅ **Best for**: Mobile access, sharing knowledge  
🔄 Coming in v2.0

### VS Code

✅ **Best for**: Developers, scripting  
⚡ Lightweight, powerful  
🔄 Coming in v2.0

### Command Line (CLI)

✅ **Best for**: Automation, scripting  
📋 Perfect for pipelines  
🔄 Coming in v2.0

---

## Step-by-Step Guides

### Getting Started

1. **[OBSIDIAN-SETUP-GUIDE.md](OBSIDIAN-SETUP-GUIDE.md)** — Open KOS in 5 minutes
2. **[CLAUDE-INTEGRATION-GUIDE.md](CLAUDE-INTEGRATION-GUIDE.md)** — Use KOS with Claude
3. **[KOS-v2-TEMPLATES.md](KOS-v2-TEMPLATES.md)** — 10 templates to get started

### Understanding KOS

- **[KOS-v2-Architecture-and-Roadmap.md](KOS-v2-Architecture-and-Roadmap.md)** — Deep dive into architecture
- **[KOS-Tool-Agnostic-Strategy.md](KOS-Tool-Agnostic-Strategy.md)** — Why tool-agnosticism matters
- **[SPECIFICATION.md](SPECIFICATION.md)** — Technical specification (non-code)

### Building on KOS

- **[BUILDING-ON-CLAUDE.md](BUILDING-ON-CLAUDE.md)** — Extend for Claude
- **[BUILDING-ON-CHATGPT.md](BUILDING-ON-CHATGPT.md)** — Extend for ChatGPT
- **[EXTENDING-KOS.md](EXTENDING-KOS.md)** — Create new integrations

---

## Examples

### Example 1: Researcher

1. Clone KOS
2. Open in Obsidian
3. Use templates: Research Note, Learning Note, Academic Reference
4. Paste papers → Claude extracts insights → Frame created
5. Graph view shows research network

### Example 2: Developer

1. Clone KOS
2. Use CLI tools for automation
3. Build custom processor for your language/framework
4. Connect to ChatGPT for quick processing
5. Auto-publish to GitHub

### Example 3: Learner

1. Clone KOS
2. Create Learning Notes from courses
3. Use Idea Capture for insights
4. Ask Claude to link to related concepts
5. See knowledge grow in graph view

---

## Templates Included

### v1.0 Templates (16 existing)
- Research Note, Learning Note, Project Brief, Decision Log, Meeting Minutes
- Daily Journal, Task, Survey Master, Academic Reference, Template Manifest
- Media templates (Video, Audio, Image, Document, Transcript)

### v2.0 Templates (10 new)
- Idea Capture, Conversation Log, Person Profile, Tool Review
- Process Documentation, FAQ, Resource List, Goal Tracking, Lesson Learned
- ...and more coming!

**All templates are copyright-free and designed for modification.**

---

## Architecture

### The Standard (Tool-Agnostic)

```
KOS Specification v2.0
├── Knowledge Frame format (YAML + Markdown)
├── File structure conventions
├── KF-ID generation algorithm
├── Hashing & immutability rules
├── Tag hierarchy system
├── Relationship model
└── Ecosystem protocols
```

### Reference Implementations

```
claude-kos-v2/       ← Claude implementation
chatgpt-kos-v2/      ← ChatGPT implementation
gemini-kos-v2/       ← Gemini implementation
grok-kos-v2/         ← Grok implementation
ollama-kos-v2/       ← Local LLM implementation
```

### Interface Options

```
obsidian-plugin/     ← Obsidian plugin
web-dashboard/       ← Web UI
vscode-extension/    ← VS Code extension
cli-tool/            ← Command-line interface
```

---

## Key Concepts

### Knowledge Frame (KF)

The atomic unit of KOS. One file = one piece of knowledge.

```markdown
---
kf-id: "KF-[6 letters]-[10 digits]"
kf-title: "Title"
kf-tags: ["#domain#category#specific"]
---

Content here
```

### KF-ID

Unique identifier for each frame. Deterministic (same content = same ID).

### Tags

Hierarchical: `#domain#category#specific#detail`

Example: `#technology#AI#transformers#attention`

### Relationships

Link frames together: `[[Other Frame]]`

Builds a knowledge network where ideas strengthen each other.

### Compounding Effect

Adding one frame triggers updates to 15+ related frames.

---

## Data Format

All data is **plain Markdown + YAML** in a Git repository:

```
kos-basic/
├── HOME.md
├── 20_Frames/                ← Your knowledge (you add here)
├── templates/core/           ← Reusable templates
├── samples/                  ← Example frames
└── .kos/                     ← System files
```

**No database required. No cloud needed. Everything on your computer.**

---

## Privacy & Ownership

✅ **Your data is yours**
- No accounts required
- No cloud storage (unless you add it)
- All files on your machine
- Open format (can migrate anytime)

✅ **Open source**
- MIT licensed code
- CC-BY licensed specification
- Community-driven development
- No vendor lock-in

---

## Roadmap

### v2.0 (Current)
✅ Core templates and structure  
✅ Claude integration guide  
✅ Obsidian setup  
✅ Tool-agnostic specification  

### v2.1 (Next)
- [ ] ChatGPT reference implementation
- [ ] Gemini reference implementation
- [ ] Web dashboard MVP
- [ ] Obsidian plugin

### v2.2+
- [ ] Grok integration
- [ ] Local LLM (Ollama) support
- [ ] Advanced features (federation, advanced analytics)
- [ ] Enterprise support

---

## Contributing

KOS is community-driven. You can:

✅ **Share templates** you create  
✅ **Build integrations** for new AI tools  
✅ **Create interfaces** (web, mobile, etc.)  
✅ **Write documentation** and tutorials  
✅ **Report issues** and suggest improvements  

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

---

## Support

### Documentation

- 📖 Guides in this repository
- 📚 See `[GUIDES](GUIDES.md)`
- 💬 GitHub Discussions for questions

### Community

- 🤝 GitHub Issues for bugs
- 💡 GitHub Discussions for ideas
- 👥 Contributors welcome!

---

## License

- **Code**: [MIT License](LICENSE)
- **Specification**: [CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/)

**Translation**: Use it freely. Share improvements. No restrictions.

---

## Comparison

| Feature | KOS | Obsidian | Notion | Zotero |
|---------|-----|----------|--------|--------|
| **Price** | Free | Free | $5-10/mo | Free |
| **Private** | ✅ Local | ✅ Local | ⚠️ Cloud | ✅ Local |
| **AI Integration** | ✅ Any tool | ⚠️ Plugins only | ⚠️ Limited | ❌ No |
| **Open Source** | ✅ Yes | ✅ Yes | ❌ No | ✅ Yes |
| **Knowledge Graph** | ✅ Yes | ✅ Yes | ⚠️ Basic | ❌ No |
| **Multi-Tool** | ✅ Yes | ✅ (UI only) | ❌ No | ❌ No |

---

## Get Started Now

### 1️⃣ Clone
```bash
git clone https://github.com/[YourUsername]/kos-basic.git
cd kos-basic
```

### 2️⃣ Read
Open `HOME.md` in any text editor

### 3️⃣ Choose Tool
- Using Claude? → `CLAUDE-INTEGRATION-GUIDE.md`
- Using ChatGPT? → `CHATGPT-INTEGRATION-GUIDE.md`
- Using Obsidian? → `OBSIDIAN-SETUP-GUIDE.md`

### 4️⃣ Create
Add your first frame from templates

### 5️⃣ Connect
Link ideas together, strengthen knowledge

---

## Questions?

- 📖 Read the guides in this repo
- 💬 Open a GitHub Discussion
- 🐛 Report issues with GitHub Issues
- 🌟 Star if you find this useful!

---

## About

**KOS v2.0** is designed and maintained with support from the AI community.

Built with ❤️ for knowledge seekers who value:
- Privacy
- Ownership
- Flexibility
- Open source

---

**Ready to organize your knowledge?**

👉 **[Start with OBSIDIAN-SETUP-GUIDE.md](OBSIDIAN-SETUP-GUIDE.md)**

---

*Last Updated: April 11, 2026*  
*Version: 2.0*  
*Status: Production Ready*
