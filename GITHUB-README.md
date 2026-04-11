# Knowledge Operating System (KOS)

**Free, open-source, tool-agnostic knowledge management for individuals, teams, researchers, and communities.**

[![License: CC-BY-SA 4.0](https://img.shields.io/badge/License-CC--BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![Open Source](https://img.shields.io/badge/Open%20Source-Yes-brightgreen)](https://github.com)

## What is KOS?

**Knowledge Frames**: Atomic units of knowledge with structured metadata (YAML + Markdown)
**Federated**: Share across tools, people, and institutions without central authority
**Tool-Agnostic**: Works with Obsidian, Claude, ChatGPT, Gemini, VS Code, or any tool
**Future-Proof**: Pure Markdown format (will work in 20 years)
**Built for Collaboration**: GitHub-native, versioned, attributed knowledge
**Designed for Science**: Full temporal tracking, reproducibility, data lineage (v2.2+)

## Get Started (Choose Your Path)

👤 **Individual Learner?** → [5-Minute Quick Start](#5-minute-quick-start)  
👥 **Team/Organization?** → [Team Setup Guide](#team-setup)  
🔬 **Researcher?** → [Scientific Workflows Guide](#scientific-workflows)  
💻 **Developer?** → [Contributing & Building](#contributing)  
🎓 **Educator?** → [Educational Guide](#educational-use)  
🌐 **Community?** → [Community Knowledge Networks](#community-networks)

---

## What Can You Do With KOS?

| Use Case | Time | Get Started |
|----------|------|-------------|
| **Capture learning** from books, articles, courses | 5 min | [Learning Note Template](templates/v2.0-core/KF-LearningNote.md) |
| **Document ideas** with testing & impact | 5 min | [Idea Capture Template](templates/v2.0-core/KF-IdeaCapture.md) |
| **Record decisions** with reasoning & trade-offs | 5 min | [Decision Log Template](templates/v2.0-core/KF-DecisionLog.md) |
| **Build research notes** with citations | 5 min | [Research Note Template](templates/v2.0-core/KF-ResearchNote.md) |
| **Plan projects** with clarity & alignment | 5 min | [Project Brief Template](templates/v2.0-core/KF-ProjectBrief.md) |
| **Track meetings** with decisions & actions | 5 min | [Meeting Minutes Template](templates/v2.0-core/KF-MeetingMinutes.md) |
| **Document processes** for consistency | 5 min | [Process Documentation Template](templates/v2.0-core/KF-ProcessDocumentation.md) |
| **Track progress** toward goals | 5 min | [Goal Tracking Template](templates/v2.0-core/KF-GoalTracking.md) |
| **Reflect daily** on learning & growth | 5 min | [Daily Journal Template](templates/v2.0-core/KF-DailyJournal.md) |
| **Import GitHub knowledge** (awesome lists, papers) | 15 min | [GitHub Integration Guide](guides/GITHUB-FEATURES.md) |
| **Clip web articles** with citations | 10 min | [Web Clipping Guide](guides/WEB-CLIPPING-GUIDE.md) |
| **Share frames** to multiple channels | 5 min | [Sharing Guide](guides/SHARING-GUIDE.md) |

---

## 5-Minute Quick Start

### Step 1: Clone This Repository
```bash
git clone https://github.com/[you]/kos.git
cd kos
```

### Step 2: Pick a Tool
- **Obsidian** (Recommended for beginners) — Visual, beautiful, works offline
- **VS Code** — Minimal, developer-friendly, powerful
- **Any Markdown Editor** — Works everywhere, no lock-in

### Step 3: Copy a Template
1. Open `templates/v2.0-core/` folder
2. Pick a template that matches what you want to do
3. Copy it to your workspace
4. Fill in your knowledge

### Step 4: Create Your First Frame
Example - Learning Note about this README:

```yaml
---
kf-id: KF-LEARN-001-20260411
kf-template: learning-note
kf-status: active
kf-source-type: "README"
kf-source-title: "Knowledge Operating System (KOS)"
kf-tags: #knowledge-management#tools#open-source
---

# What I Learned About KOS

## Core Insight
KOS is a knowledge management system that treats knowledge as versioned, attributed, shareable units called "frames"

## What Makes It Special
- Tool-agnostic (works with any tool)
- Federated (no lock-in)
- Markdown-native (future-proof)
- Built for collaboration (GitHub integration)

## Immediate Application
I'll start using KFS Learning Notes to capture insights from articles and books
```

### Step 5: Share It
```bash
git add your-frame.md
git commit -m "Add learning about KOS"
git push
```

**That's it! You just created your first knowledge frame.** 🎉

---

## 15-Minute Quick Start

Follow the 5-minute start above, then:

1. **Create 3 frames** on related topics
2. **Link them together** using `[[wikilinks]]`
3. **Organize your thinking** by connecting ideas
4. **Push to GitHub** so others can learn from your knowledge

---

## 30-Minute Setup

1. **Complete 15-minute start**
2. **Set up in Obsidian** → [Obsidian Setup Guide](guides/OBSIDIAN-SETUP.md)
3. **Learn GitHub federation** → [GitHub Features Guide](guides/GITHUB-FEATURES.md)
4. **Clone a public knowledge source** (awesome list or papers repo)
5. **Create index frame** linking your knowledge network
6. **Share to multiple channels** → [Sharing Guide](guides/SHARING-GUIDE.md)

---

## Guides for Every User Type

### 👤 Individual Learners

| Goal | Time | Guide |
|------|------|-------|
| Start in 5 minutes | 5 min | [5-Minute Quick Start](#5-minute-quick-start) |
| Set up in Obsidian | 15 min | [Obsidian Setup Guide](guides/OBSIDIAN-SETUP.md) |
| Learn best practices | 10 min | [Best Practices](docs/BEST-PRACTICES.md) |
| Use with Claude/ChatGPT | 10 min | [Claude Integration](guides/CLAUDE-INTEGRATION.md) |
| Troubleshoot issues | 10 min | [Troubleshooting](docs/TROUBLESHOOTING.md) |

**Example workflow**: Read article → Create learning note → Link to related knowledge → Share to Twitter

---

### 👥 Teams & Organizations

| Goal | Time | Guide |
|------|------|-------|
| Team setup | 30 min | [Team Setup Guide](guides/TEAM-SETUP.md) |
| Create shared protocols | 20 min | [Process Documentation Template](templates/v2.0-core/KF-ProcessDocumentation.md) |
| Decision documentation | 15 min | [Decision Log Template](templates/v2.0-core/KF-DecisionLog.md) |
| Meeting management | 15 min | [Meeting Minutes Template](templates/v2.0-core/KF-MeetingMinutes.md) |
| Collaboration workflows | 20 min | [Collaboration Guide](docs/COLLABORATION.md) |

**Example workflow**: Team creates shared protocol → Everyone documents decisions → Knowledge base compounds → New hires onboard faster

---

### 🔬 Researchers

| Goal | Time | Guide |
|------|------|-------|
| Understand v2.2 (Science Extension) | 20 min | [Science Extension Overview](science/SCIENTIFIC-EXTENSION-SUMMARY.md) |
| Design experiment | 15 min | [v2.2 Experiment Template](science/experiment-log-preview.md) |
| Track data analysis | 15 min | [v2.2 Analysis Template](science/data-analysis-preview.md) |
| Plan your research | 20 min | [Research Planning with KOS](guides/RESEARCH-PLANNING.md) |
| Preview reproducible science | 20 min | [Full v2.2 Design](science/KOS-v2.2-SCIENTIFIC-EXTENSION.md) |

**v2.2 vision** (coming Q2 2026): Full temporal tracking, event logs, data lineage, multi-lab collaboration, auto-generated reports

**Example workflow**: Experiment → Auto-convert event log to frame → Link to analysis → Share findings → Others reproduce and improve

---

### 💻 Developers & Contributors

| Goal | Time | Guide |
|------|------|-------|
| Understand the architecture | 15 min | [Architecture Guide](docs/ARCHITECTURE.md) |
| Metadata schema | 10 min | [Metadata Schema](docs/METADATA-SCHEMA.md) |
| How versioning works | 10 min | [Versioning System](docs/VERSIONING.md) |
| Federation model | 15 min | [Federation Design](docs/FEDERATION.md) |
| Contribute improvements | 20 min | [Contributing Guide](CONTRIBUTING.md) |

**Contribution ideas**:
- Create domain-specific templates (chemistry, law, design)
- Build conversion tools (CSV → frames, logs → frames)
- Develop plugins (Obsidian, VS Code)
- Create automation scripts
- Improve documentation

---

### 🎓 Educational Institutions

| Goal | Time | Guide |
|------|------|-------|
| Teach knowledge management | 30 min | [Educational Guide](guides/EDUCATIONAL-USE.md) |
| Create course materials | 20 min | [Course Template Kit](templates/educational-templates/) |
| Student collaboration | 15 min | [Group Learning](guides/GROUP-LEARNING.md) |
| Track learning journeys | 15 min | [Learning Tracking](guides/LEARNING-TRACKING.md) |
| Build institutional knowledge | 30 min | [Institution Setup](guides/INSTITUTIONAL-SETUP.md) |

**Example**: Professor gives KOS template kit → Students document learning → Build collective knowledge base → Alumni stay connected

---

### 🌐 Communities & Networks

| Goal | Time | Guide |
|------|------|-------|
| Start community knowledge network | 30 min | [Community Setup](guides/COMMUNITY-NETWORKS.md) |
| Create shared awesome lists | 20 min | [Awesome Lists as Frames](guides/AWESOME-LISTS.md) |
| Federated knowledge sharing | 20 min | [Federation Model](docs/FEDERATION.md) |
| Cross-community collaboration | 30 min | [Inter-Community Guide](guides/INTER-COMMUNITY.md) |
| Open science practices | 30 min | [Open Science Guide](guides/OPEN-SCIENCE.md) |

**Example**: Open source community documents architecture → Knowledge frames reference each other → New contributors learn faster → Community grows

---

## 13 Production-Ready Templates

All included and ready to use:

**Core Knowledge Templates** (9):
- [Learning Note](templates/v2.0-core/KF-LearningNote.md) — Capture learning with immediate application
- [Idea Capture](templates/v2.0-core/KF-IdeaCapture.md) — Document innovations with testing plan
- [Decision Log](templates/v2.0-core/KF-DecisionLog.md) — Record decisions with reasoning
- [Research Note](templates/v2.0-core/KF-ResearchNote.md) — Deep knowledge with citations
- [Project Brief](templates/v2.0-core/KF-ProjectBrief.md) — Clear project planning
- [Meeting Minutes](templates/v2.0-core/KF-MeetingMinutes.md) — Actionable meeting records
- [Process Documentation](templates/v2.0-core/KF-ProcessDocumentation.md) — Standard procedures
- [Goal Tracking](templates/v2.0-core/KF-GoalTracking.md) — Progress visibility with OKRs
- [Daily Journal](templates/v2.0-core/KF-DailyJournal.md) — Reflective learning practice

**Federation Templates** (4):
- [GitHub Knowledge Network](templates/v2.1-federation/KF-GitHub-Knowledge-Network.md) — Index public knowledge
- [Web Clip](templates/v2.1-federation/KF-Web-Clip-Attention-Mechanism.md) — Save articles with citations
- [Frame Sharing](templates/v2.1-federation/KF-Frame-Sharing-Distribution.md) — Share to 5+ channels
- [Synthesis Frame](templates/v2.1-federation/) — Combine related knowledge

---

## Real-World Examples

See `/examples/` folder:

### Example 1: Learning Journey (One Week)
[Complete example](examples/example-learning-journey/) showing:
- Day 1: Learning Note from article
- Day 3: Research Note with deeper dive
- Day 7: Idea Capture with testing plan
- Day 14: Decision Log (what you'll build)

**Shows**: How knowledge compounds over time

### Example 2: Knowledge Network
[Complete example](examples/example-knowledge-network/) showing:
- Index frame connecting all resources
- Web-clipped articles (with citations)
- GitHub-imported awesome lists
- Synthesized insights

**Shows**: How to build a knowledge network

### Example 3: Scientific Workflow (Preview)
[v2.2 preview](examples/example-scientific-workflow/) showing:
- Experiment log with timestamps
- Data analysis linking to raw data
- Research finding with evidence trail

**Shows**: Future of reproducible science (coming Q2 2026)

---

## Features

### ✅ Available Now (v2.1)
- **13 production-ready templates**
- **Markdown-native format** (future-proof)
- **GitHub integration** (clone awesome lists, papers)
- **Web clipping** (save articles with citations)
- **Multi-channel sharing** (GitHub, email, Twitter, LinkedIn, blogs)
- **Version control** (track knowledge evolution)
- **Full documentation** (15+ guides)
- **Real examples** (3 complete workflows)

### 🚀 Coming Soon (v2.2 - Q2 2026)
- **Temporal tracking** (timestamps, event logs)
- **Scientific templates** (experiments, analysis, findings)
- **Auto-conversion** (sensor logs → knowledge frames)
- **Data lineage** (trace findings → data → experiment)
- **Federated research networks** (multi-lab collaboration)
- **Reproducible science** (full audit trail)

---

## Roadmap

| Version | Timeline | Features |
|---------|----------|----------|
| **v2.1** | Now | Templates, GitHub federation, web clipping, sharing |
| **v2.2** | Q2 2026 | Scientific research tools, temporal tracking |
| **v2.3** | Q3 2026 | Federated research networks, DOI assignment |
| **v2.4** | Q4 2026 | LIMS/instrument integration, API servers |
| **v2.5+** | 2027+ | Domain templates, AI assistance, automation |

---

## Philosophy

Your knowledge should be:

✅ **Yours** — Not locked in anyone's proprietary system
✅ **Shareable** — Give to anyone, use anywhere
✅ **Linked** — Knowledge compounds when connected
✅ **Versioned** — Track how your understanding evolves
✅ **Attributed** — Always credit your sources
✅ **Permanent** — Markdown will work in 20 years

---

## FAQ

**Q: Do I need to know how to code?**
A: No. All templates are plain Markdown. Copy, fill in, share.

**Q: Which tool should I use?**
A: Start with Obsidian (easiest), move to VS Code (more powerful), or use any Markdown editor.

**Q: Can I use KOS with ChatGPT/Claude/Gemini?**
A: Yes! See [Multi-AI Guide](guides/MULTIPLE-AIS.md)

**Q: Is my data private?**
A: Completely. All stored locally in your vault. Share only what you want.

**Q: Can I collaborate with others?**
A: Yes. Push to GitHub, invite collaborators, create shared protocols.

**Q: What about the v2.2 scientific features?**
A: [Read the design](science/KOS-v2.2-SCIENTIFIC-EXTENSION.md). Feedback welcome!

See [Full FAQ](docs/FAQ.md)

---

## Community

- 🐛 **Found a bug?** [Open an issue](../../issues)
- 💡 **Have an idea?** [Start a discussion](../../discussions)
- 🤝 **Want to contribute?** [See Contributing Guide](CONTRIBUTING.md)
- 📚 **Want to learn?** [Read the guides](guides/)
- 🔬 **Interested in v2.2 science?** [Discuss in issues](../../issues)

---

## License

**CC-BY-SA 4.0** — Use freely, improve, share improvements

This means:
✅ Use for any purpose (personal, commercial, research)
✅ Share with others
✅ Modify and improve
✅ Share your improvements
✅ Must credit original work

See [LICENSE](LICENSE) file for full details.

---

## Next Steps

1. **Clone this repo** → Start using templates
2. **Pick a quick start guide** → Get set up in your tool
3. **Create your first frame** → Learn by doing
4. **Share it** → Build your network
5. **Join the community** → Help shape KOS

---

## Made With

- 🤝 [Obsidian](https://obsidian.md/) — Beautiful note-taking
- 📝 [Markdown](https://www.markdownguide.org/) — Future-proof format
- 🐙 [GitHub](https://github.com/) — Version control & collaboration
- 🤖 [Claude](https://claude.ai/) — AI thinking partner
- 💬 [Community](../../discussions) — All of you

---

**Your knowledge. Your rules. Your network.** 🚀

---

*Last updated: April 11, 2026*  
*Current version: 2.1.0*  
*[See version history](docs/VERSION-HISTORY.md)*
