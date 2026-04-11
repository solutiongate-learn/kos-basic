---
kf-id: "KF-00003-20260331"
kf-slug: "yaml-schema-basics"
kf-title: "YAML Schema Basics"
kf-author: "sudhanshu-singh"
kf-created: "2026-03-31"
kf-version: "1.0.0"
kf-status: "published"
kf-level: 1
kf-domain: "foundation"
kf-template: "concept"
kf-tags: ["#concept", "#yaml", "#technical"]
kf-visibility: "public"
kf-license: "cc-by-4.0"
kf-prerequisites: ["KF-00001-20260331"]
---

# YAML Schema Basics

## What is YAML?

YAML (YAML Ain't Markup Language) is a human-friendly data format. Think JSON, but readable.

### YAML vs JSON

**JSON:**
```json
{
  "name": "what-is-kos",
  "author": "sudhanshu",
  "tags": ["concept", "foundation"]
}
```

**YAML:**
```yaml
name: "what-is-kos"
author: "sudhanshu"
tags:
  - "concept"
  - "foundation"
```

YAML is easier to write and read (no braces, no commas).

## KOS YAML Structure

Every Knowledge Frame starts with YAML metadata:

```yaml
---
kf-id: "KF-00003-20260331"           # Unique identifier
kf-slug: "yaml-schema-basics"        # Human-readable name
kf-title: "YAML Schema Basics"       # Display title
kf-author: "sudhanshu-singh"         # GitHub username
kf-created: "2026-03-31"             # ISO date (YYYY-MM-DD)
kf-version: "1.0.0"                  # Semantic version
kf-status: "published"               # draft|review|published
kf-level: 1                          # 1=intro, 2=intermediate, 3=advanced
kf-domain: "foundation"              # Knowledge domain
kf-template: "concept"               # Frame template type
kf-tags:                             # Searchable tags (min 4)
  - "#concept"
  - "#yaml"
  - "#technical"
kf-visibility: "public"              # public|private|premium
kf-license: "cc-by-4.0"              # Content license
kf-prerequisites:                    # Depends on these frames
  - "KF-00001-20260331"
---
```

## Required Fields

| Field | Purpose | Example |
|-------|---------|---------|
| `kf-id` | Permanent unique ID | `KF-00003-20260331` |
| `kf-slug` | URL-safe name | `yaml-schema-basics` |
| `kf-title` | Display title | `YAML Schema Basics` |
| `kf-author` | Creator (GitHub handle) | `sudhanshu-singh` |
| `kf-created` | Creation date | `2026-03-31` |
| `kf-status` | Workflow state | `published` |
| `kf-template` | Template type | `concept` |
| `kf-domain` | Knowledge area | `foundation` |
| `kf-tags` | Searchable tags | `["#concept"]` |

## Optional Fields

```yaml
kf-version: "1.0.0"                  # Update when content changes
kf-level: 1                          # 1-3 for learner progression
kf-visibility: "public"              # public|private|premium
kf-license: "cc-by-4.0"              # License choice
kf-prerequisites: []                 # Dependency list
kf-hash: null                        # Auto-computed on publish
kf-hash-algorithm: "sha256"          # Can upgrade to sha3, blake3, etc
kf-social:                           # Social signals
  likes: 0
  helpful-count: 0
kf-agent-context: "..."              # AI agent guidance
---
```

## Status Workflow

```
draft ──review──> published
       ↓              ↓
       └─→ archived ←─┘
```

- **draft** — In progress, not ready
- **review** — Submitted for validation
- **published** — Community-approved
- **archived** — Replaced or deprecated

## Tag Format

Tags help discovery. Use this format:

```yaml
kf-tags:
  - "#domain#foundation"     # Domain category
  - "#topic#yaml"            # Topic area
  - "#level#beginner"        # Difficulty level
  - "#status#published"      # Current status
```

## Examples in the Wild

### Concept Frame
```yaml
kf-template: "concept"
kf-level: 1
kf-tags: ["#concept", "#foundation"]
```

### Implementation Frame
```yaml
kf-template: "implementation"
kf-level: 2
kf-tags: ["#implementation", "#python", "#data-science"]
```

### Learning Path
```yaml
kf-template: "learning-path"
kf-level: 1
kf-tags: ["#path", "#beginner", "#statistics"]
kf-prerequisites: []  # Paths don't depend on frames
```

## Key Principles

1. **Keep it clean** — Only essential fields at top
2. **Use hyphens** — Never spaces in slugs or IDs
3. **Lowercase** — kf-slug should be lowercase
4. **ISO dates** — Always YYYY-MM-DD format
5. **Semantic versioning** — MAJOR.MINOR.PATCH

## Next Steps

- [[three-identifier-system]] — Why we use three IDs
- [[how-to-create-frames]] — Write your first frame
- [[frame-templates]] — Copy-paste starters

---

**Status:** Published
**Level:** Beginner
**Time to Read:** 7 minutes
**License:** CC-BY-4.0
