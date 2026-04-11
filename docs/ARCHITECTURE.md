# KOS Architecture Overview

## Core Concept

**Knowledge Frames** are the atomic unit:
```
Frame = YAML Metadata + Markdown Content + Git Versioning
```

## Structure

```
kf-id:         Unique identifier (KF-TYPE-NUMBER-DATE)
kf-template:   Type (learning-note, decision-log, etc)
kf-status:     active/draft/archived
kf-tags:       Topics for discovery
[custom fields]: Your metadata needs
```

## Linking

**Wikilinks** connect frames:
```markdown
See [[related-frame]] for context
```

Creates a **knowledge network** - ideas compound when connected.

## Storage

- **Local**: Files on your computer (100% private)
- **Version Control**: Git tracks all changes
- **Sharing**: Push to GitHub or share individual files
- **Format**: Markdown (future-proof, works anywhere)

## Federation

Multiple KOS repos can reference shared knowledge:
```
Your Repo          Friend's Repo
├─ frames          ├─ frames
└─ federation/     └─ federation/
   └─ awesome-x       └─ awesome-x
```

Both have same external knowledge, can cite and build on it.

## Key Design Principles

✅ **Atomic** - Each frame is independent, shareable, remixable
✅ **Linked** - Connections create knowledge networks
✅ **Versioned** - Git tracks evolution
✅ **Open** - Markdown works everywhere
✅ **Attributed** - Always credit sources
✅ **AI-Native** - Markdown is machine-readable; perfect for AI context

## AI-First Architecture

KOS works as a **personal knowledge operating system for AI**:

1. **Full Context** - AI reads your entire vault, eliminating "amnesia"
2. **Grounded Reasoning** - AI answers based on YOUR knowledge, not hallucinations
3. **Three-Layer System**:
   - **Sources** (raw inputs: articles, transcripts, data)
   - **Wiki** (processed knowledge: AI-generated summaries)
   - **Instructions** (AI agent rules: claude.md or agents.md)

See [AI-CONTEXT-MANAGEMENT.md](../guides/AI-CONTEXT-MANAGEMENT.md) for details.

---

See [METADATA-SCHEMA.md](METADATA-SCHEMA.md) for field details.
