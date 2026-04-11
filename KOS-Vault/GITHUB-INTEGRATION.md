# KOS GitHub Integration Guide

**Connect any GitHub repository to your KOS vault — knowledge frames with clickable links, no file downloads required.**

*For all KOS users · Works with any public GitHub repo · Optional token for private repos*

---

## The Core Principle

Files stay on GitHub. Your Knowledge Frame is the text wrapper around them.

```
Obsidian (your vault)                    GitHub (your files)
─────────────────────────────────────    ─────────────────────────────────────
Knowledge Frame (.md)                    Your uploaded file
  │                                           (PDF, DOCX, MD, etc.)
  ├─ kf-id: "KF-ABCDEF-1234567890"           │
  ├─ Title, tags, domain                      │
  ├─ 🔗 [View file on GitHub] ───────────────►  blob/main/path/report.pdf
  ├─ 📁 [View parent folder] ───────────────►  tree/main/knowledgebase/
  ├─ 📋 [View raw content]   ───────────────►  raw.githubusercontent.com/...
  ├─ github-sha: "a3f5c8..."  ← immutable anchor to exact version
  │
  └─ Summary, Analysis, Notes ← written by you, in plain text
```

Nothing is downloaded. The frame is your knowledge layer — your notes, your analysis, your connections — and the links take you directly to the source on GitHub when you need it.

---

## Quick Start

### Step 1: Import a file or folder

```bash
# Single file
python .kos/scripts/github-import.py \
  https://github.com/username/my-knowledge/blob/main/reports/annual-review.pdf

# An entire folder
python .kos/scripts/github-import.py \
  https://github.com/username/my-knowledge/tree/main/knowledgebase/

# Preview first (no files created)
python .kos/scripts/github-import.py --dry-run \
  https://github.com/username/my-knowledge/tree/main/knowledgebase/
```

### Step 2: Open Obsidian

Your frames appear in `frames/{domain}/` with all metadata and links pre-filled. Open any frame and you will see a table like this at the top:

| Field | Value |
|-------|-------|
| **File** | [annual-review.pdf](https://github.com/...) |
| **Folder** | [📁 reports](https://github.com/.../tree/main/reports) |
| **Repository** | [username/my-knowledge](https://github.com/...) |
| **Branch** | `main` |
| **Format** | `PDF` |

Click any link to open the file directly on GitHub in your browser.

### Step 3: Add your knowledge

Fill in the text sections in plain English:
- **Summary** — what this file is about
- **Key Points** — the main ideas
- **My Analysis** — your assessment, relevance, and what action it suggests

### Step 4: Publish when ready

```bash
python .kos/scripts/publish-frame.py frames/healthcare/KF-ABCDEF-1234567890--my-report.md
```

This locks the frame as immutable, with the GitHub SHA preserved as the provenance anchor.

---

## Recommended GitHub Repository Structure

Organise your GitHub repository using domain-named folders. The importer reads the folder names to automatically assign the correct KOS domain and tags — no manual configuration needed.

```
your-knowledge-repo/
├── README.md
│
└── knowledgebase/
    ├── healthcare/          ← auto-tagged #healthcare
    │   ├── research/
    │   ├── policies/
    │   └── guidelines/
    │
    ├── finance/             ← auto-tagged #finance
    │   ├── reports/
    │   └── analysis/
    │
    ├── technology/          ← auto-tagged #technology
    │   ├── architecture/
    │   └── research/
    │
    ├── education/           ← auto-tagged #education
    │   ├── courses/
    │   └── notes/
    │
    ├── legal/               ← auto-tagged #legal
    ├── hr/                  ← auto-tagged #hr
    ├── business/            ← auto-tagged #business
    └── personal/            ← auto-tagged #personal
```

A file at `knowledgebase/healthcare/guidelines/who-diabetes-2024.pdf` will be automatically placed in `frames/healthcare/` and tagged `#healthcare` — no extra work required.

---

## What a Generated Frame Looks Like

```markdown
---
kf-id: "KF-ABCDEF-1234567890"
kf-template: "media-document"
kf-title: "WHO Diabetes Guidelines 2024"
kf-status: "draft"
kf-domain: "healthcare"

kf-tags:
  - "#source#github"
  - "#healthcare"
  - "#media#pdf"
  - "#github#who-org"
  - "#status#draft"

kf-links:
  - url: "https://github.com/who-org/guidelines/blob/main/..."
    title: "📄 View file on GitHub"
    type: "source"
  - url: "https://github.com/who-org/guidelines/tree/main/healthcare/guidelines"
    title: "📁 View parent folder"
    type: "folder"
  - url: "https://raw.githubusercontent.com/..."
    title: "📋 View raw content"
    type: "raw"
  - url: "https://github.com/who-org/guidelines"
    title: "🗄 View repository"
    type: "repository"

kf-properties:
  github-sha: "a3f5c8d9..."    ← immutable cryptographic anchor
  github-repo: "who-org/guidelines"
  github-path: "healthcare/guidelines/who-diabetes-2024.pdf"
  source-type: "github-link"   ← link only, file NOT downloaded
---

## 📄 WHO Diabetes Guidelines 2024

| Field    | Value                              |
|----------|------------------------------------|
| File     | [who-diabetes-2024.pdf](https://github.com/...) |
| Folder   | [📁 guidelines](https://github.com/.../tree/main/healthcare/guidelines) |
| ...      | ...                                |

> 🔗 **[Open file on GitHub →](https://github.com/...)**

## Summary
[You fill this in]

## Key Points
- [You fill this in]

## My Analysis
[You fill this in]
```

---

## Supported File Types

| Extension | Template Used | Notes |
|-----------|--------------|-------|
| `.pdf` | media-document | Research papers, reports, manuals |
| `.docx` `.doc` | media-document | Word documents |
| `.xlsx` `.xls` | media-document | Spreadsheets |
| `.pptx` `.ppt` | media-document | Presentations |
| `.csv` | media-document | Data files |
| `.txt` | media-document | Plain text |
| `.html` `.epub` | media-document | Web and e-book formats |
| `.md` `.mdx` | research-note | Markdown notes |
| `.jpg` `.png` `.gif` `.webp` | media-image | Images |
| `.mp4` `.mov` `.avi` | media-video | Videos |
| `.mp3` `.wav` `.m4a` | media-audio | Audio |
| `.srt` `.vtt` | media-transcript | Transcripts |

Files with unsupported extensions (`.py`, `.js`, `.zip`, etc.) are automatically skipped.

---

## Private Repositories

For private GitHub repos, you need a Personal Access Token. Your token is **never stored in the script** — it is read from the environment or a local config file you keep private.

### Option A: Environment variable (recommended)

```bash
export GITHUB_TOKEN=ghp_xxxxxxxxxxxx
python .kos/scripts/github-import.py https://github.com/you/private-repo/...
```

### Option B: CLI flag

```bash
python .kos/scripts/github-import.py --token ghp_xxxxxxxxxxxx <url>
```

### Option C: KOS vault config (persistent)

In `.kos/config.yaml`:
```yaml
vault_author: "your-name"
github_token: ghp_xxxxxxxxxxxx
```

**Important:** Add `.kos/config.yaml` to your `.gitignore` so your token is never committed:
```bash
echo ".kos/config.yaml" >> .gitignore
```

### Creating a token

1. Go to [github.com/settings/tokens](https://github.com/settings/tokens)
2. Click "Generate new token (classic)"
3. Select scopes: `repo` (private repos) or `public_repo` (public only)
4. Copy immediately — GitHub shows it only once

---

## Full Command Reference

```bash
# Basic import — single file
python .kos/scripts/github-import.py <github-file-url>

# Import an entire folder (recursive)
python .kos/scripts/github-import.py <github-folder-url>

# Dry run — preview without creating any files
python .kos/scripts/github-import.py --dry-run <url>

# Specify author name (defaults to config.yaml or "anonymous")
python .kos/scripts/github-import.py --author "yourname" <url>

# Import via repo + path instead of URL
python .kos/scripts/github-import.py \
  --repo owner/repo --path knowledgebase/ --branch main

# Skip certain file types
python .kos/scripts/github-import.py --skip-ext .png .svg <url>

# Override output folder (default: frames/{domain}/)
python .kos/scripts/github-import.py --output frames/imported/ <url>

# Private repo with token
python .kos/scripts/github-import.py --token ghp_xxx <url>
```

---

## For Users Who Download KOS

If you have downloaded the KOS starter vault from GitHub and want to connect your own knowledge repository:

**Step 1 — Set your name in `.kos/config.yaml`:**
```yaml
vault_author: "your-name"
```

**Step 2 — Run the importer:**
```bash
python .kos/scripts/github-import.py \
  https://github.com/your-username/your-knowledge-repo/tree/main/knowledgebase/
```

**Step 3 — Open Obsidian.** Your frames appear in `frames/` organised by domain. Each one has all GitHub links pre-filled. Click any link to go directly to the source.

**Step 4 — Write your notes.** Fill in Summary, Key Points, and Analysis in your own words.

**Step 5 — Publish when ready:**
```bash
python .kos/scripts/publish-frame.py frames/healthcare/KF-ABCDEF--my-doc.md
```

This works for any public GitHub repository — no account, no sign-up, no configuration beyond the `vault_author` field.

---

## Updating to a New File Version

When you update a file on GitHub (new commit), the SHA changes — it is genuinely a new version of the knowledge. To reflect this in KOS:

```bash
# Re-import the updated file — a new KF-ID will be generated
python .kos/scripts/github-import.py <updated-file-url>

# Then in the new frame, set kf-parent-id to the original KF-ID
# This creates the version chain: original → updated
```

The original frame is preserved and immutable. The new frame chains off it. The full evolution of your knowledge is tracked — consistent with KOS's blockchain-inspired architecture.

---

## Shared Knowledge Repositories

The same system supports community knowledge sharing. For example:

- A healthcare organisation uploads clinical guidelines to a public GitHub repo
- Any KOS user imports them: `python .kos/scripts/github-import.py https://github.com/org/guidelines/tree/main/`
- Each guideline becomes a local Knowledge Frame with a link back to the source
- When the organisation updates a guideline, users can re-import the new version — their old frames are preserved with full provenance

This is the federated knowledge model described in [ARCHITECTURE.md](ARCHITECTURE.md): decentralised, no central server, owned by nobody, usable by everybody.

---

## Troubleshooting

**"Not found on GitHub"** — Verify the URL is correct. For private repos, check your token has the `repo` scope.

**"Rate limit / 403 error"** — GitHub allows 60 unauthenticated requests per hour. Use `--token` for 5,000/hour.

**"PyYAML not installed"** — Run: `pip install pyyaml --break-system-packages`

**Frames land in `frames/general/`** — The importer couldn't detect a domain from the folder name. Reorganise your repo into domain-named folders, or use `--output frames/yourdomain/`.

**"Frame already exists"** — A frame with the same KF-ID (same file SHA) already exists. This prevents duplicates — it is expected behaviour. To force re-import, delete the existing frame first.

---

## Related Documentation

- [README.md](README.md) — KOS overview and quick start
- [ARCHITECTURE.md](ARCHITECTURE.md) — Full technical architecture, including the GitHub layer
- [CONTRIBUTING.md](CONTRIBUTING.md) — How to contribute templates and knowledge

---

*KOS GitHub Integration Guide — v1.0.0 — March 2026*
*Works with any public GitHub repository — no account required*
*Files stay on GitHub · Knowledge lives in your vault · Everything is linked*
