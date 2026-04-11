# 🧠 Knowledge Operating System (KOS)

**A universal, blockchain-inspired, local-first knowledge management framework.**

Applicable across every domain. Deployable in under 10 minutes. Built to last decades.

---

## What is KOS?

KOS is an open framework for structuring, storing, searching, and sharing knowledge as **Knowledge Frames** — atomic, immutable units of knowledge that work like blocks in a blockchain.

Every Knowledge Frame has:
- A **unique hash-based ID** (cryptographically generated, not random)
- **4–50 hashtags** for multi-dimensional classification
- **Typed properties** defined by a domain template
- An **immutable publish state** — once published, it never changes
- A **parent-child chain** for version history and comments
- A **rating** (1–10) that surfaces quality knowledge over time

KOS works **immediately** in [Obsidian](https://obsidian.md) with zero configuration. Later phases will add a web interface, mobile app, and AI layer.

---

## Quick Start (10 minutes)

### Prerequisites
- [Obsidian](https://obsidian.md) (free)
- Python 3.9+ (for the vault engine scripts)
- Git (for version control of your vault)

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/your-username/knowledge-operating-system.git
cd knowledge-operating-system

# 2. Run the init script
python .kos/scripts/init-vault.py

# 3. Open in Obsidian
# File → Open Vault → Select this folder
```

### Create Your First Knowledge Frame

1. Open Obsidian
2. Press `Ctrl+P` (or `Cmd+P` on Mac)
3. Type "Templates" and select "Insert Template"
4. Choose a template from `/templates/core/`
5. Fill in the YAML frontmatter fields
6. Write your knowledge in the body
7. Run: `python .kos/scripts/publish-frame.py filename.md` to publish

---

## GitHub Integration

Any file stored on GitHub can become a Knowledge Frame in your vault — with clickable links back to the source. Files are **never downloaded**: your frame is a text-based knowledge wrapper with direct links, and the GitHub commit SHA acts as the cryptographic anchor (consistent with KOS's blockchain-inspired architecture).

```bash
# Import a single file from GitHub
python .kos/scripts/github-import.py https://github.com/user/repo/blob/main/report.pdf

# Import an entire knowledge folder
python .kos/scripts/github-import.py https://github.com/user/repo/tree/main/knowledgebase/

# Preview without creating files
python .kos/scripts/github-import.py --dry-run https://github.com/user/repo/tree/main/docs/
```

Each imported frame contains:
- Clickable links to the file, parent folder, and repository on GitHub
- All KOS metadata (domain, tags, KF-ID anchored to GitHub SHA)
- Empty text sections (Summary, Key Points, Analysis) for you to fill in

Works for **any public GitHub repo** — no account or token required. For private repos, set a `GITHUB_TOKEN` environment variable.

→ See [GITHUB-INTEGRATION.md](GITHUB-INTEGRATION.md) for the full guide.

---

## Universal Links

Knowledge Frames can link to content from **any platform** — not just GitHub. Any URL from any source can be stored in the `kf-links` field with a typed relationship:

```yaml
kf-links:
  - url: "https://doi.org/10.xxxx"         # Academic paper
    type: "doi"
  - url: "https://drive.google.com/..."    # Google Drive
    type: "source"
  - url: "https://www.youtube.com/..."     # Video / podcast
    type: "media"
  - url: "https://company.notion.so/..."  # Notion
    type: "reference"
  - url: "file:///path/to/local.pdf"       # Local file
    type: "source"
```

Supported: GitHub · Google Drive · OneDrive · SharePoint · Notion · Confluence · YouTube · Podcasts · ArXiv · DOI · S3 · Dropbox · Box · Slack · Jira · Local files · any URL.

→ See [LINK-TYPES.md](LINK-TYPES.md) for the full registry and tagging conventions.

---

## Sharing Knowledge Frames

Published frames can be exported as `.kfp` packages and shared with anyone. Recipients import the package into their own KOS vault — frames integrate automatically, hashes are verified, and duplicates are handled gracefully.

```bash
# Package and share
python .kos/scripts/package-frames.py \
  --folder frames/healthcare/ \
  --title "Healthcare Pack" --output healthcare.kfp

# Recipient imports
python .kos/scripts/import-package.py healthcare.kfp
```

→ See [SHARING.md](SHARING.md) for the full guide.

---

## Vault Structure

```
knowledge-operating-system/
├── README.md                       ← You are here
├── INSTALL.md                      ← Detailed installation guide
├── ARCHITECTURE.md                 ← Deep technical specification
├── GITHUB-INTEGRATION.md          ← GitHub import guide (all users)
├── LINK-TYPES.md                  ← Universal link type registry
├── SHARING.md                     ← Frame sharing and .kfp packages
├── CONTRIBUTING.md                 ← How to contribute templates
│
├── templates/
│   ├── core/                       ← 8 core templates (all tiers)
│   │   ├── KF-ResearchNote.md
│   │   ├── KF-ProjectBrief.md
│   │   ├── KF-DecisionLog.md
│   │   ├── KF-MeetingMinutes.md
│   │   ├── KF-Survey.md
│   │   ├── KF-Task.md
│   │   ├── KF-LearningNote.md
│   │   └── KF-DailyJournal.md
│   └── domain/                     ← Domain-specific extensions
│       ├── healthcare/
│       ├── finance/
│       ├── education/
│       ├── legal/
│       ├── hr/
│       ├── product/
│       ├── operations/
│       └── crm/
│
├── frames/                         ← Your Knowledge Frames live here
│   ├── _drafts/                    ← Max 3 drafts at once
│   ├── technology/
│   ├── business/
│   ├── personal/
│   ├── education/
│   └── healthcare/
│
├── attachments/                    ← Files attached to frames
├── exports/                        ← Generated exports (PDF, PPTX, CSV)
│
└── .kos/                           ← Vault engine (do not edit manually)
    ├── config.yaml                 ← Vault configuration
    ├── index.json                  ← Auto-generated frame index
    ├── dictionary.json             ← Tag dictionary
    ├── audit.log                   ← Append-only audit trail
    └── scripts/
        ├── init-vault.py           ← One-time vault setup
        ├── generate-id.py          ← Generate a KF-ID for a new frame
        ├── publish-frame.py        ← Publish a frame (compute hash, lock)
        ├── validate-frame.py       ← Validate YAML against spec
        ├── build-index.py          ← Rebuild the search index
        ├── search.py               ← Command-line search
        ├── export.py               ← Export frames to PDF/PPTX/CSV
        ├── github-import.py        ← Import GitHub files as Knowledge Frames
        ├── package-frames.py       ← Export frames as shareable .kfp packages
        └── import-package.py       ← Import received .kfp packages
```

---

## Core Concepts

### Knowledge Frame
The atomic unit of knowledge. One Markdown file = one Knowledge Frame.

### Immutability
Once published (`kf-status: published`), a frame cannot be edited. To update knowledge, create a new version with `kf-parent-id` pointing to the original. This creates a verifiable chain of knowledge evolution.

### Tags
Tags are hierarchical: `#domain#category#specific`. Every frame requires at minimum 4 tags. Tags form the primary navigation and discovery layer.

### Templates
Templates define what properties a Knowledge Frame has. Different domains use different templates — but all follow the same five-layer architecture (Identity, Content, Classification, Relationship, Audit).

### Rating
Readers rate frames 1–10. High-rated frames rise in search results. Over time, the highest quality knowledge becomes the most discoverable.

---

## Template Library

| Template | Use For |
|----------|---------|
| Research Note | Capturing and synthesising knowledge from research |
| Project Brief | Project initiation, scope, and planning |
| Decision Log | Recording decisions with full rationale (immutable) |
| Meeting Minutes | Structured meeting records with action items |
| Survey / Form | Reusable survey and form designs |
| Task / Action | Individual tasks and action items |
| Learning Note | Capturing learnings from books, courses, experiences |
| Daily Journal | Private daily reflection and intention-setting |

---

## License

KOS Core is MIT licensed. Use it freely, modify it, build on it.

Commercial use: permitted.
Consulting and implementation: see [BUSINESS.md](BUSINESS.md).

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) to add templates, report issues, or propose spec improvements.

---

*Knowledge Operating System — v0.1.0 — March 2026*
*Conceived 2018 · Rebuilt 2026 · Built to last decades*

---

## Legal Notice

All sample frames in the `samples/` folder use fictional names and generic organisational contexts for demonstration purposes only. Any resemblance to real individuals or organisations is coincidental. The KOS schema, templates, and tooling are original works. Third-party tool names (Obsidian, Zotero, GitHub, Paddle, etc.) are referenced for integration guidance only and imply no endorsement by or affiliation with those companies.
