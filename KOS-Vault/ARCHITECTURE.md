# Knowledge Operating System — Architecture & Ecosystem Design

*Version 1.0.0 | March 2026*

---

## The Core Insight: Quality-In, Quality-Out — At Scale

KOS is designed around a simple but powerful feedback loop:

```
Better inputs → Better frames
Better frames → Higher ratings
Higher ratings → More visibility
More visibility → More contributions
More contributions → Better tag dictionary
Better dictionary → Better tagging
Better tagging → Better search
Better search → More users
More users → Better inputs
```

This is the same flywheel that made Wikipedia, Stack Overflow, and GitHub great. KOS applies it to structured knowledge management with blockchain-inspired immutability to ensure quality is never degraded by edits.

---

## 1. The Self-Contained Ecosystem

KOS is **self-contained by design** and **ecosystem-connected by choice**.

Every vault works perfectly in isolation:
- No internet required
- No account required
- No dependency on external services
- All data in open, portable Markdown files

But vaults can optionally connect to form an ecosystem:
- Shared public vaults (read-only subscriptions)
- Forking frames from other vaults (with provenance tracking)
- Federated tag dictionary (community-curated vocabulary)
- Anonymous rating aggregation across vaults

**The more users who join, the better the system gets — but no single user NEEDS other users.**

---

## 2. Search Architecture

### 2.1 Four Layers of Search

KOS search operates in four progressive layers. Each layer is independent and can be used alone or together.

```
Layer 1: Exact Match
    ↓ (more powerful)
Layer 2: Tag/Filter Search
    ↓ (more powerful)
Layer 3: Full-Text Search
    ↓ (most powerful)
Layer 4: Semantic Search (AI Layer — Phase 3)
```

**Layer 1: Exact Match**
- Search by KF-ID: `KF-ABC3X2-4567890123`
- Retrieve any published frame instantly
- Used for sharing, referencing, citing knowledge
- Works without any index

**Layer 2: Tag and Filter Search**
- The primary discovery mechanism in KOS
- Tags are hierarchical: `#domain#category#specific`
- Filters: domain, template, author, rating, date, status, visibility
- Results ranked by: rating (30%) + tag relevance (30%) + recency (20%) + keyword (20%)
- Works with only the `.kos/index.json` file (~100KB for 10,000 frames)

**Layer 3: Full-Text Search**
- Searches the content body of frames (not just metadata)
- Uses the built-in `search.py` script or Obsidian's native search
- Can search across all frames or filtered subsets
- Ranked by frequency of query terms in title, tags, and body

**Layer 4: Semantic Search (Phase 3)**
- Natural language queries: "Find me research about knowledge management and technology"
- Uses vector embeddings to find conceptually similar frames
- Works even when exact keywords don't match
- Supports local LLMs (Ollama) for 100% private semantic search
- Falls back to Layer 3 if AI layer is not enabled

### 2.2 Search Ranking Model

Every search result receives a relevance score:

| Factor | Weight | How It's Computed |
|--------|--------|------------------|
| Rating | 30% | Frame's average rating / 10. Unrated frames score 0. |
| Tag Match | 30% | Fraction of query tags that match frame's tags |
| Recency | 20% | Decays linearly over 365 days from publication date |
| Keyword | 20% | Fraction of query words found in title + tags + body |

**Why 30% for rating?** This is the quality signal. As more users rate frames, this weight ensures the community's collective judgment surfaces the best knowledge. It's the KOS equivalent of PageRank — but transparent and not gameable.

### 2.3 Search Filters Reference

All filters can be combined:

```bash
# Examples of valid searches:
python .kos/scripts/search.py "machine learning"
python .kos/scripts/search.py --tag "#technology#AI" --rating-min 7
python .kos/scripts/search.py --domain technology --template research-note --sort rating
python .kos/scripts/search.py --author "sudhanshu" --date-from 2026-01-01
python .kos/scripts/search.py --top-tags          # Show most-used tags
```

| Filter | CLI Flag | Values |
|--------|----------|--------|
| Keywords | positional arg | Any words |
| Tags | `--tag` | `#domain#category` format |
| Domain | `--domain` | e.g. `technology` |
| Category | `--category` | e.g. `research` |
| Template | `--template` | e.g. `research-note` |
| Author | `--author` | Username |
| Min rating | `--rating-min` | 1–10 |
| Max rating | `--rating-max` | 1–10 |
| Date from | `--date-from` | YYYY-MM-DD |
| Date to | `--date-to` | YYYY-MM-DD |
| Sort | `--sort` | `relevance` / `rating` / `date` / `title` |
| Limit | `--limit` | Number (default 20) |

---

## 3. The Tag Ecosystem

Tags are the connective tissue of KOS. They are hierarchical, community-maintained, and self-improving.

### 3.1 Tag Hierarchy

Tags use the `#` separator for hierarchy:

```
#domain
#domain#category
#domain#category#specific
#domain#category#specific#detail
```

Examples:
```
#technology
#technology#AI
#technology#AI#knowledge-management
#technology#AI#knowledge-management#retrieval

#healthcare
#healthcare#cardiology
#healthcare#cardiology#diagnosis

#business
#business#strategy
#business#strategy#market-entry
```

### 3.2 Tag Dictionary

The `.kos/dictionary.json` is a local tag dictionary. It stores:
- Every tag ever used in the vault
- Usage count per tag
- Synonyms and related tags
- Hierarchy structure

When connected to a community vault, the dictionary is federated:
- New tags from any connected vault are proposed to the shared dictionary
- Community can vote on synonyms (consolidating similar tags)
- High-usage tags rise to the top of suggestions
- Deprecated tags are soft-deleted (existing frames retain them; new frames can't add them)

### 3.3 Tag Intelligence (Phase 3)

The AI layer adds:
- **Auto-suggestion**: as you type content, KOS suggests tags based on vocabulary in the text
- **Synonym detection**: warns if you're creating a tag that's semantically similar to an existing one
- **Hierarchy validation**: suggests placing your tag in the correct position in the hierarchy
- **Co-occurrence analysis**: shows which tags frequently appear together

---

## 4. Knowledge Lifecycle: Create → Retrieve → Use → Reuse → Publish

### 4.1 Create

Every frame begins as a draft. The template enforces minimum structure:
- Title (required)
- At least 4 tags
- Domain and category
- Content body

The vault engine:
1. Generates a KF-ID (hash-based, not random)
2. Sets `kf-created` timestamp
3. Places file in `frames/_drafts/`
4. Updates the draft counter (max 3 active)

### 4.2 Retrieve

Retrieval in KOS means finding the right frame at the right time. There are five retrieval modes:

| Mode | How | When to Use |
|------|-----|-------------|
| **Direct** | KF-ID lookup | You have the exact ID (from a share or reference) |
| **Tag Browse** | Click tags in graph view | Exploring a domain you know |
| **Search** | `search.py` or Obsidian search | You know what you're looking for |
| **Graph Walk** | Obsidian graph view | Discovering related knowledge |
| **AI Query** | Natural language (Phase 3) | You know the concept but not the words |

### 4.3 Use

Using a Knowledge Frame means:
- **Reading**: opens the frame in Obsidian. View is logged in the audit trail.
- **Linking**: referencing the KF-ID in another frame via `kf-references[]`
- **Exporting**: generating a PDF, PPTX, or CSV export
- **Sharing**: generating a shareable link or exported package (KF-ID + excerpt + tags)

The share package always includes:
```
KF-{ID}                    ← Unique identifier
Tags: #tag1 #tag2 #tag3    ← Classification
Summary: [excerpt]         ← 600-char max
Source: [vault name]       ← Attribution
```

### 4.4 Reuse

Reuse is a first-class feature of KOS. There are three reuse modes:

**Mode 1: Reference Frame**
You save someone else's published frame to your vault as a pointer.
- Creates a new local frame with `kf-parent-id` = original frame's KF-ID
- Your frame is your personal annotation layer on top of their knowledge
- Original frame remains immutable; your comments are in your frame

**Mode 2: Fork**
You take someone else's frame as a starting point for new, related work.
- Creates a new frame in your vault
- `kf-parent-id` = original frame's ID (provenance is preserved)
- You develop it in a new direction; both exist and can diverge

**Mode 3: Template Reuse**
Survey, form, and project templates are designed to be reused.
- Set `kf-properties.reusable: true` on any frame
- Others can fork the template and create their own instance
- Reuse count is tracked in the analytics engine

### 4.5 Publish

Publishing is the moment a frame enters the immutable record. It's a deliberate, consequential act.

Pre-publish checklist (enforced by `publish-frame.py`):
- [ ] KF-ID is generated (not placeholder)
- [ ] Title is filled
- [ ] Minimum 4 tags present
- [ ] Required template properties filled
- [ ] Status is not already "published"

On publish:
1. Content hash computed and stored in `kf-hash`
2. Status set to `published`
3. Timestamp set in `kf-published`
4. Frame becomes immutable (vault engine blocks edits)
5. Frame indexed in `.kos/index.json`
6. Entry appended to audit log
7. Optional: push to connected vaults/repositories

After publish, to make changes:
```bash
python .kos/scripts/new-version.py frames/technology/KF-ABC3X2.md
# Creates KF-XYZ9K1.md with kf-parent-id: KF-ABC3X2-...
# Original frame is preserved and remains accessible
```

---

## 5. Network Effects and Quality Loop

### 5.1 How Quality Improves Over Time

KOS is designed so that **quality compounds**. Every user action improves the system for everyone:

| User Action | What It Improves |
|-------------|-----------------|
| Adds a tag | Tag dictionary grows; future auto-suggestions are better |
| Rates a frame | Rated frames rank higher in search for everyone |
| Creates a frame | Index grows; more results available |
| Forks a frame | Provenance chains grow; knowledge evolution is visible |
| Comments on a frame | Frame gets elaboration; community builds on it |
| Exports a frame | Usage metrics help identify high-value frames |
| Creates a template | Future users have richer structure options |

### 5.2 Peer Ratings as Quality Signal

The 1–10 rating system is the primary quality filter in KOS. Design principles:

- **Any user can rate any published frame** (once per user per frame)
- **Rating is visible to all** — no hidden scores
- **Aggregate metrics shown**: average, min, max, number of raters
- **Unrated frames score as 0** in search ranking — this incentivises quality and publication
- **High-rated frames appear in trending** — the community's best knowledge becomes most visible
- **Author cannot rate their own frames**
- **Rating changes create an audit entry** — no secret manipulation

### 5.3 Self-Contained vs. Ecosystem Mode

| Feature | Self-Contained (Local Only) | Ecosystem Mode (Connected) |
|---------|----------------------------|---------------------------|
| Create/edit frames | ✅ Full | ✅ Full |
| Publish (local) | ✅ Full | ✅ Full |
| Search | ✅ Local index | ✅ + Cross-vault search |
| Tags | ✅ Local dictionary | ✅ + Community dictionary |
| Rate frames | ✅ Self-rating | ✅ Community ratings |
| Follow users | ❌ | ✅ |
| Fork from others | ❌ | ✅ |
| Share with link | ❌ | ✅ |
| Analytics | ✅ Local | ✅ + Aggregated |

---

## 6. Knowledge Quality Standards

### 6.1 Input Quality Rules

These are enforced at the template level:

- **Minimum 4 tags**: prevents lazy, undiscoverable frames
- **Required fields**: every template specifies what MUST be present to publish
- **Title required**: no untitled frames in the published index
- **Summary recommended**: frames with summaries appear better in search results

### 6.2 The Quality Gradient

Over time, the vault develops a quality gradient driven by ratings:

```
Rating 9-10  →  "Landmark" knowledge (shown first in all searches)
Rating 7-8   →  "High quality" (standard search results)
Rating 5-6   →  "Useful" (shown in broader searches)
Rating 3-4   →  "Average" (shown only in specific queries)
Rating 1-2   →  "Poor" (hidden from default search, accessible by direct ID)
Unrated      →  Score treated as 0 in ranking (incentivises community engagement)
```

### 6.3 Content Quality Checklist

This is a guide for authors, not enforced by the system:

- [ ] The key insight can be stated in one sentence
- [ ] The source is cited or linked
- [ ] At least one "Application" section explains how to use this knowledge
- [ ] Tags are specific enough to find this frame without reading it
- [ ] The "Open Questions" section points to what this frame doesn't answer
- [ ] The summary (600 chars) would make sense to someone who hasn't read the frame

---

## 7. GitHub as the Distributed Source Layer

GitHub is the natural external knowledge store for KOS. It acts as the **distributed ledger** in the architecture — a public, hash-anchored, version-controlled repository that any user can read without an account.

### 7.1 The GitHub-KOS Connection Model

```
GitHub Repository (source)              KOS Vault (knowledge layer)
─────────────────────────────────────   ─────────────────────────────────────
your-knowledge-repo/                    frames/healthcare/
  knowledgebase/                          KF-ABCDEF-1234567890--report.md
    healthcare/                             ├─ kf-id: "KF-ABCDEF-1234567890"
      guidelines/                          ├─ github-sha: "a3f5c8..."  ← anchor
        who-diabetes-2024.pdf  ◄──────────  ├─ 🔗 View on GitHub (clickable)
                                            ├─ 📁 View folder (clickable)
                                            ├─ Summary (your text)
                                            ├─ Key Points (your text)
                                            └─ Analysis (your text)
```

Files are **never downloaded into the vault**. The Knowledge Frame is a text document with:
- Clickable hyperlinks to the file, folder, and repository on GitHub
- A GitHub SHA as the immutable cryptographic anchor
- Your knowledge layer: summary, analysis, connections — in plain text

### 7.2 GitHub SHA as Blockchain Anchor

The GitHub commit SHA plays the same role as a block hash in a blockchain. When a Knowledge Frame is created from a GitHub file:

```
KF-ID = hash(file_title + "|github|" + github_sha)
```

This means:
- The **same file at the same commit** always produces the **same KF-ID** — for every user worldwide
- If the file changes (new commit), the SHA changes, the KF-ID changes — it is a new version
- The original frame is preserved and the new one can chain off it via `kf-parent-id`
- The provenance is permanently verifiable: the SHA is stored in `kf-properties.github-sha`

### 7.3 GitHub Repository Structure Convention

For optimal domain detection and tag assignment, knowledge repositories on GitHub should follow this folder naming convention:

```
knowledgebase/
  healthcare/    → kf-domain: healthcare, tags: #healthcare
  finance/       → kf-domain: finance,    tags: #finance
  technology/    → kf-domain: technology, tags: #technology
  education/     → kf-domain: education,  tags: #education
  legal/         → kf-domain: legal,      tags: #legal
  hr/            → kf-domain: hr,         tags: #hr
  business/      → kf-domain: business,   tags: #business
  personal/      → kf-domain: personal,   tags: #personal
```

This convention is not enforced — any folder structure works — but domain-named folders enable automatic classification without manual tagging.

### 7.4 Multi-User Consistency

Because KF-IDs are deterministic (anchored to the GitHub SHA), two different users importing the same file from the same GitHub commit will produce frames with **identical KF-IDs**. This is intentional:

- If user A and user B both import `guidelines/diabetes.pdf` at SHA `a3f5c8`, both get `KF-ABCDEF-1234567890`
- When they connect vaults (federated mode), the system recognises these as the same frame
- Their personal annotations (summaries, analysis) are stored in their own local version
- The shared KF-ID creates a global namespace for community discussion and rating

This is the same principle that makes Git commits universally identifiable by SHA — decentralised but consistent.

### 7.5 Import Script

The `github-import.py` script (in `.kos/scripts/`) handles all GitHub imports. It:
1. Reads GitHub file/folder metadata via the public GitHub API (no auth needed for public repos)
2. Detects the file type from the extension and selects the correct KOS template
3. Infers the domain from the folder path convention
4. Generates the deterministic KF-ID using title + GitHub SHA
5. Creates a text-only Knowledge Frame with all links pre-filled
6. Appends an entry to the vault audit log (with SHA anchor)

For the full guide, see [GITHUB-INTEGRATION.md](GITHUB-INTEGRATION.md).

---

## 8. Universal Links — Any Source, Any Platform

Every Knowledge Frame can reference content from any URL-addressable source. The `kf-links` array stores clickable hyperlinks with a typed relationship, and `#source#` tags make the origin discoverable across the vault.

```yaml
kf-links:
  - url: "https://doi.org/10.1145/3386823"         # Academic paper
    title: "Original research — ACM"
    type: "doi"
  - url: "https://drive.google.com/file/d/xxx"      # Google Drive
    title: "Supplementary data"
    type: "dataset"
  - url: "https://www.youtube.com/watch?v=xxx"      # Video
    title: "Author's conference talk"
    type: "media"
  - url: "https://github.com/org/repo/blob/main/x"  # GitHub
    title: "Implementation reference"
    type: "repository"
  - url: "file:///Users/name/Documents/report.pdf"  # Local file
    title: "Local copy"
    type: "source"
```

Supported source platforms include: GitHub, Google Drive, OneDrive, SharePoint, Notion, Confluence, YouTube, Spotify/podcast platforms, AWS S3, Dropbox, Box, Slack, Jira, Linear, ArXiv, DOI/journals, and any public or private URL. See [LINK-TYPES.md](LINK-TYPES.md) for the full registry.

The frame is always the knowledge layer. The source stays where it lives. The link is the connection.

---

## 9. Frame Sharing — .kfp Packages

Individual frames or curated collections can be exported as `.kfp` (Knowledge Frame Package) files and shared with anyone. Recipients integrate them into their own vault — no server, no account, no shared infrastructure.

### 9.1 Package Format

A `.kfp` file is a standard ZIP archive:
```
my-package.kfp
├── manifest.json     ← package ID, title, author, frame list, hash registry
├── KF-AAAAAA-xxx.md  ← frame 1
├── KF-BBBBBB-yyy.md  ← frame 2
└── KF-CCCCCC-zzz.md  ← frame 3
```

### 9.2 Integrity Model

The manifest stores each frame's `kf-hash`. On import, the recipient's vault verifies every hash. If any frame was modified after packaging, import fails with a clear error. This is the blockchain guarantee applied to knowledge sharing: **what was published is exactly what is received**.

### 9.3 Sharing Workflow

```bash
# Sender: package selected frames
python .kos/scripts/package-frames.py \
  --folder frames/healthcare/ \
  --title "Healthcare Guidelines Pack" \
  --output healthcare.kfp

# Recipient: verify and import
python .kos/scripts/import-package.py --dry-run healthcare.kfp
python .kos/scripts/import-package.py healthcare.kfp
```

### 9.4 Duplicate Handling

KF-IDs are deterministic (hash-based). If a recipient already has a frame with the same KF-ID, the importer skips it — no duplicates, no conflicts. Version chains (`kf-parent-id`) are preserved, allowing knowledge evolution to be tracked across vaults.

For the full guide, see [SHARING.md](SHARING.md).

---

## 10. Future Architecture: Federated Knowledge Nodes

In Phase 4+, KOS vaults can form a federated network — like email (decentralised, no single owner) but for knowledge. GitHub repositories are already a natural entry point to this vision:

```
[GitHub Repo]  →  [Your KOS Vault]  ←→  [Team Vault]  ←→  [Community Vault]
  (source)         (local + linked)       (shared)          (federated)
```

The full federated model:

```
[Your Private Vault] ←→ [Team Vault] ←→ [Community Vault] ←→ [Public Knowledge Base]
     (local only)          (shared)       (federated)            (read-only subscribe)
```

Each node:
- Maintains its own identity and data
- Can publish frames to connected nodes
- Can subscribe to read-only feeds from other nodes
- Controls its own privacy and access
- Is not dependent on any central server

This mirrors how the internet itself works — decentralised, resilient, and owned by no one.

---

*KOS Architecture v1.0 | Sudhanshu Singh | March 2026*
*Designed to last decades. Built on open standards. Never proprietary.*
