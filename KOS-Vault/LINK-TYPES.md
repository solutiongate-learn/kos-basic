# KOS Link Types Registry

**Any URL from any source can be stored in a Knowledge Frame.**

The `kf-links` field in every Knowledge Frame accepts any hyperlink. The `type` value classifies the relationship, and the `#source#` tag convention makes the origin discoverable across your vault.

---

## How Links Work in a Knowledge Frame

```yaml
kf-links:
  - url: "https://example.com/paper.pdf"
    title: "Original research paper"
    type: "source"
    description: "Optional note about why this link matters"

  - url: "https://github.com/org/repo/blob/main/doc.md"
    title: "Implementation reference"
    type: "reference"

  - url: "https://www.youtube.com/watch?v=xxxxx"
    title: "Companion video explanation"
    type: "media"
```

Each link has three required fields and one optional:
- `url` — any valid hyperlink (https, http, or local file path)
- `title` — human-readable label (shown as clickable text in Obsidian)
- `type` — relationship type (from the registry below)
- `description` *(optional)* — your note about this link

---

## Link Type Registry

### Relationship Types (`type` field)

| Type | Meaning | Use When |
|------|---------|----------|
| `source` | The primary origin of this knowledge | This is where the content came from |
| `reference` | A supporting or cited source | Backs up a claim in your frame |
| `related` | Conceptually connected but not a direct source | Same topic, different angle |
| `original` | The canonical/authoritative version | Linking to the definitive source |
| `download` | Direct file download link | Raw file, direct access |
| `media` | Video, audio, podcast | Non-text media content |
| `tool` | A software tool or application | Referenced software, service |
| `dataset` | A data source or dataset | Numbers, statistics, raw data |
| `forum` | Discussion thread, Q&A, community | Stack Overflow, Reddit, Discord |
| `repository` | Code or document repository | GitHub, GitLab, Bitbucket |
| `folder` | Parent folder or collection | Folder on GitHub, Drive, etc. |
| `raw` | Raw/unformatted content view | Direct text access |
| `archive` | Archived or cached version | Wayback Machine, archive link |
| `doi` | Academic DOI or journal link | Peer-reviewed publications |
| `commentary` | Someone else's analysis of the source | Review, critique, annotation |

---

## Source Types by Platform

Use these in both your `type` field and your `#source#` tags.

### GitHub
```yaml
kf-links:
  - url: "https://github.com/user/repo/blob/main/file.pdf"
    title: "View file on GitHub"
    type: "source"
kf-tags:
  - "#source#github"
```

### Web / Any Website
```yaml
kf-links:
  - url: "https://www.who.int/publications/i/item/9789241547581"
    title: "WHO Publication Page"
    type: "source"
kf-tags:
  - "#source#web"
```

### Academic / DOI / Journal
```yaml
kf-links:
  - url: "https://doi.org/10.1145/3386823"
    title: "Paper DOI"
    type: "doi"
  - url: "https://arxiv.org/abs/2301.07041"
    title: "ArXiv preprint"
    type: "source"
kf-tags:
  - "#source#journal"
  - "#source#peer-reviewed"
```

### Google Drive / Docs / Sheets
```yaml
kf-links:
  - url: "https://drive.google.com/file/d/FILEID/view"
    title: "Document on Google Drive"
    type: "source"
  - url: "https://docs.google.com/document/d/DOCID/edit"
    title: "Google Doc"
    type: "source"
kf-tags:
  - "#source#gdrive"
```

### Microsoft OneDrive / SharePoint
```yaml
kf-links:
  - url: "https://onedrive.live.com/...sharing-url..."
    title: "Document on OneDrive"
    type: "source"
  - url: "https://yourorg.sharepoint.com/sites/..."
    title: "SharePoint document"
    type: "source"
kf-tags:
  - "#source#onedrive"
  - "#source#sharepoint"
```

### Notion
```yaml
kf-links:
  - url: "https://www.notion.so/workspace/PAGE-ID"
    title: "Notion page"
    type: "source"
kf-tags:
  - "#source#notion"
```

### Confluence / Wiki
```yaml
kf-links:
  - url: "https://company.atlassian.net/wiki/spaces/SPACE/pages/ID"
    title: "Confluence page"
    type: "source"
kf-tags:
  - "#source#confluence"
  - "#source#wiki"
```

### YouTube / Video
```yaml
kf-links:
  - url: "https://www.youtube.com/watch?v=VIDEOID"
    title: "Talk title — Speaker Name"
    type: "media"
  - url: "https://vimeo.com/VIDEO-ID"
    title: "Vimeo recording"
    type: "media"
kf-tags:
  - "#source#youtube"
  - "#media#video"
```

### Podcast / Audio
```yaml
kf-links:
  - url: "https://open.spotify.com/episode/EPISODE-ID"
    title: "Podcast episode"
    type: "media"
  - url: "https://podcasts.apple.com/..."
    title: "Apple Podcasts"
    type: "media"
kf-tags:
  - "#source#podcast"
  - "#media#audio"
```

### AWS S3 / Cloud Storage
```yaml
kf-links:
  - url: "https://bucket-name.s3.amazonaws.com/path/to/file.pdf"
    title: "File on S3"
    type: "source"
  - url: "https://storage.googleapis.com/bucket/file.pdf"
    title: "File on Google Cloud Storage"
    type: "source"
kf-tags:
  - "#source#s3"
  - "#source#cloud-storage"
```

### Dropbox / Box
```yaml
kf-links:
  - url: "https://www.dropbox.com/s/SHAREID/file.pdf?dl=0"
    title: "Dropbox shared file"
    type: "source"
  - url: "https://app.box.com/s/SHAREID"
    title: "Box shared file"
    type: "source"
kf-tags:
  - "#source#dropbox"
  - "#source#box"
```

### Local Files (on your own computer)
```yaml
kf-links:
  - url: "file:///Users/yourname/Documents/reports/annual-review.pdf"
    title: "Local PDF — Annual Review 2024"
    type: "source"
    description: "Stored at ~/Documents/reports/"
kf-tags:
  - "#source#local"
```
> Note: Local `file://` links work in Obsidian on your own machine but will not work for others if you share this frame. For shared frames, use a cloud-hosted link instead.

### Slack / Teams Message
```yaml
kf-links:
  - url: "https://yourworkspace.slack.com/archives/CHANNEL/pMESSAGE-ID"
    title: "Slack thread — Architecture decision discussion"
    type: "forum"
kf-tags:
  - "#source#slack"
  - "#source#internal"
```

### Jira / Linear / Project Tool
```yaml
kf-links:
  - url: "https://yourorg.atlassian.net/browse/PROJ-123"
    title: "Jira ticket PROJ-123"
    type: "reference"
  - url: "https://linear.app/yourteam/issue/ISSUE-ID"
    title: "Linear issue"
    type: "reference"
kf-tags:
  - "#source#jira"
  - "#source#project-management"
```

### Internal KOS Frame (cross-vault reference)
```yaml
kf-links:
  - url: "kos://KF-ABCDEF-1234567890"
    title: "Related frame in another vault"
    type: "related"
kf-tags:
  - "#source#kos"
  - "#cross-vault"
```

---

## Source Tag Conventions

Using consistent `#source#` tags makes your knowledge origin discoverable across the vault.

| Platform / Origin | Recommended Tag |
|-------------------|----------------|
| GitHub | `#source#github` |
| Any public website | `#source#web` |
| Academic journal | `#source#journal` |
| Peer-reviewed paper | `#source#peer-reviewed` |
| ArXiv preprint | `#source#arxiv` |
| Book | `#source#book` |
| Google Drive | `#source#gdrive` |
| OneDrive | `#source#onedrive` |
| SharePoint | `#source#sharepoint` |
| Notion | `#source#notion` |
| Confluence | `#source#confluence` |
| YouTube | `#source#youtube` |
| Podcast | `#source#podcast` |
| Dropbox | `#source#dropbox` |
| Box | `#source#box` |
| AWS S3 | `#source#s3` |
| Slack | `#source#slack` |
| Teams | `#source#teams` |
| Local file | `#source#local` |
| Email / attachment | `#source#email` |
| Internal (received KFP) | `#source#kos-package` |
| Primary research (your own) | `#source#primary` |
| Interview / conversation | `#source#interview` |
| Observation / fieldwork | `#source#observation` |

---

## Multiple Links in One Frame

A Knowledge Frame can carry up to 10 links. Use multiple links to build a complete picture of where knowledge comes from:

```yaml
kf-links:
  - url: "https://doi.org/10.1016/j.cell.2020.10.034"
    title: "Original journal article"
    type: "doi"
  - url: "https://www.youtube.com/watch?v=xxxxx"
    title: "Author's conference talk"
    type: "media"
  - url: "https://github.com/org/replication-code"
    title: "Replication code on GitHub"
    type: "repository"
  - url: "https://drive.google.com/file/d/xxxxx"
    title: "Supplementary data on Drive"
    type: "dataset"
  - url: "https://www.nature.com/articles/commentary"
    title: "Nature commentary"
    type: "commentary"
```

This gives any reader — including your future self — the full context of where this knowledge came from and how to go deeper.

---

## Frame Sharing

Knowledge Frames can be exported as `.kfp` packages (Knowledge Frame Packages) and shared with anyone. Recipients import the package into their own KOS vault. See [SHARING.md](SHARING.md) for the full guide.

```bash
# Export selected frames as a shareable package
python .kos/scripts/package-frames.py --frames KF-ABCDEF-1234567890 KF-GHIJKL-0987654321 \
  --title "Healthcare Guidelines Pack" --output my-package.kfp

# Import a received package into your vault
python .kos/scripts/import-package.py received-package.kfp
```

---

*KOS Link Types Registry — v1.0.0 — March 2026*
*Any URL, any platform, any source — all Knowledge Frames, all connected.*
