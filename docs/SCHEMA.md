# KOS Knowledge Frame Schema v2.1.0

Formal specification for Knowledge Frame YAML frontmatter and metadata structure.

---

## Overview

A **Knowledge Frame** is a Markdown file with standardized YAML frontmatter. Every frame is uniquely identified, hashable, and verifiable.

```markdown
---
kf-id: unique-frame-id
kf-title: Frame Title
kf-type: concept|technique|case-study|path|implementation
kf-level: foundation|intermediate|advanced
kf-created: 2026-04-11
kf-updated: 2026-04-11
kf-hash: sha256hash
kf-parent-id: optional-parent-frame
kf-tags: tag1,tag2,tag3
---

# Frame Title

Content here...
```

---

## Frontmatter Fields (Required)

### `kf-id`
**Type:** String (lowercase, hyphen-separated)  
**Example:** `learning-knowledge-frames`  
**Rule:** Unique within vault. Must match filename (minus .md).

### `kf-title`
**Type:** String  
**Example:** `Learning Knowledge Frames`  
**Rule:** Human-readable title.

### `kf-type`
**Type:** Enum  
**Values:**
- `concept` — Theoretical idea (e.g., "What is blockchain?")
- `technique` — How-to guide (e.g., "How to create a frame")
- `case-study` — Real-world example (e.g., "Obsidian in production")
- `implementation` — Code or tool example
- `path` — Learning path or MOC (Map of Content)

### `kf-level`
**Type:** Enum  
**Values:** `foundation` | `intermediate` | `advanced`  
**Rule:** Target audience expertise.

### `kf-created`
**Type:** ISO 8601 date (YYYY-MM-DD)  
**Example:** `2026-04-11`  
**Rule:** Immutable. Set once on creation.

### `kf-updated`
**Type:** ISO 8601 date (YYYY-MM-DD)  
**Example:** `2026-04-11`  
**Rule:** Update every time content changes.

### `kf-hash`
**Type:** SHA-256 hex string (64 characters)  
**Example:** `a3b2c1d0e9f8g7h6...`  
**Rule:** Computed via `kos-publish.py`. See Hashing section below.

---

## Frontmatter Fields (Optional)

### `kf-parent-id`
**Type:** String (kf-id reference)  
**Example:** `knowledge-frames`  
**Rule:** Links to parent frame in version chain. Creates tamper-evident history.

### `kf-tags`
**Type:** Comma-separated string  
**Example:** `obsidian,markdown,knowledge-management`  
**Rule:** No spaces around commas. Lowercase preferred.

### `kf-prerequisites`
**Type:** Comma-separated kf-ids  
**Example:** `yaml-basics,markdown-syntax`  
**Rule:** Frames that should be read first.

### `kf-relates-to`
**Type:** Comma-separated kf-ids  
**Example:** `knowledge-graphs,semantic-web`  
**Rule:** Related but not prerequisite frames.

### `kf-author`
**Type:** String  
**Example:** `Jane Doe <jane@example.com>`  
**Rule:** Optional. Credit original author.

### `kf-source`
**Type:** URL  
**Example:** `https://example.com/article`  
**Rule:** Original source if adapted from elsewhere.

### `kf-license`
**Type:** String  
**Example:** `CC-BY-SA-4.0`  
**Rule:** Defaults to repo license if omitted.

---

## Content Structure

### Markdown Sections

```markdown
# Frame Title

## Summary
One-paragraph overview.

## Key Concepts
- Concept A
- Concept B
- Concept C

## Deep Dive
Detailed explanation. Use examples, code blocks, visuals.

## Examples
Concrete, real-world examples.

## See Also
Links to related frames: [Frame Name](./path/to/frame)

## References
Citations, bibliography, links.
```

### Links to Other Frames

Use relative Markdown links:
```markdown
[Frame Title](../../path/to/kf-id.md)
```

---

## Hashing & Integrity (Critical)

### Why Hash?

Hashing creates **tamper-evident** frames. If content changes (intentionally or maliciously), the hash changes. Users can verify authenticity.

### Canonicalization Rules

To ensure deterministic hashing:

1. **Frontmatter YAML**
   - Extract frontmatter between `---` markers
   - Sort keys alphabetically (exception: keep `kf-*` fields first)
   - Remove trailing whitespace on each line
   - Preserve original content body exactly

2. **Hashable String**
   ```
   [canonical YAML]
   \n
   [content body]
   ```

3. **Algorithm**
   ```
   hash = SHA-256(canonical_yaml + '\n' + body)
   ```

### Publishing a Frame

Use `kos-publish.py`:

```bash
python3 kos-publish.py ./KOS-Vault/
```

This:
1. Reads each .md file
2. Canonicalizes frontmatter
3. Computes SHA-256
4. Updates `kf-hash` field
5. Writes updated file

### Verifying Integrity

To verify a frame hasn't changed:

```bash
# Extract frontmatter + body
# Canonicalize
# Compute SHA-256
# Compare to kf-hash field
```

---

## Version Chain (kf-parent-id)

### Creating an Updated Version

1. Read original frame
2. Make edits
3. Create new frame with new `kf-id`
4. Set `kf-parent-id` to original frame's `kf-id`
5. Run `kos-publish.py` to hash

Result: Verifiable history chain.

**Example:**
```
Frame A (original)
  ├─ kf-id: learning-obsidian
  └─ kf-hash: abc123...

Frame B (updated version)
  ├─ kf-id: learning-obsidian-v2
  ├─ kf-parent-id: learning-obsidian
  └─ kf-hash: def456...
```

---

## File Organization

### Directory Structure

```
KOS-Vault/
├── foundation/
│   ├── kf-what-is-kos.md
│   ├── kf-yaml-basics.md
│   └── kf-markdown-syntax.md
├── domains/
│   ├── education/
│   │   ├── kf-learning-design.md
│   │   └── kf-pedagogy.md
│   └── research/
│       ├── kf-research-methodology.md
│       └── kf-data-collection.md
└── paths/
    ├── kf-path-learning-kos.md
    └── kf-path-obsidian-setup.md
```

### Naming Convention

- Use lowercase with hyphens: `kf-learning-obsidian.md`
- `kf-id` field must match filename (minus `.md`)
- Avoid spaces, special characters

---

## Validation Checklist

Before publishing a frame, verify:

- [ ] `kf-id` matches filename
- [ ] All required fields present
- [ ] `kf-title` is clear and descriptive
- [ ] `kf-type` and `kf-level` appropriate
- [ ] Content is 300+ words
- [ ] Links to other frames are correct
- [ ] No broken internal links
- [ ] Grammar and spelling checked
- [ ] Code examples tested (if applicable)
- [ ] `kf-hash` computed via `kos-publish.py`

---

## Examples

### Concept Frame

```yaml
---
kf-id: what-is-knowledge-frame
kf-title: What is a Knowledge Frame?
kf-type: concept
kf-level: foundation
kf-created: 2026-04-01
kf-updated: 2026-04-11
kf-hash: a1b2c3d4e5f6...
kf-tags: kos,knowledge-management,markdown
---
```

### Technique Frame with Prerequisites

```yaml
---
kf-id: create-knowledge-frame
kf-title: How to Create a Knowledge Frame
kf-type: technique
kf-level: foundation
kf-created: 2026-04-05
kf-updated: 2026-04-11
kf-hash: x9y8z7w6v5u4...
kf-prerequisites: what-is-knowledge-frame,markdown-syntax
kf-tags: tutorial,kos
---
```

### Case Study with Version History

```yaml
---
kf-id: obsidian-production-case-study-v2
kf-title: Obsidian in Production: 6-Month Retrospective
kf-type: case-study
kf-level: intermediate
kf-created: 2026-02-01
kf-updated: 2026-04-11
kf-hash: m1n2o3p4q5r6...
kf-parent-id: obsidian-production-case-study
kf-author: John Doe <john@example.com>
kf-tags: obsidian,case-study,knowledge-management
kf-relates-to: obsidian-setup,team-collaboration
---
```

---

## FAQ

**Q: Can I edit a published frame?**  
A: Yes. Change content, update `kf-updated`, run `kos-publish.py` to recompute hash. If major version, create new frame with `kf-parent-id`.

**Q: What if I need to rename `kf-id`?**  
A: Avoid if possible (breaks links). If necessary, create new frame + set `kf-parent-id` to original.

**Q: Can multiple people edit the same frame?**  
A: Yes. Use Git for version control. Last merge wins; `kf-hash` updates on publish.

**Q: Is `kf-hash` cryptographically secure?**  
A: SHA-256 is secure for integrity (not tamper-evident against advanced attackers). For critical frames, pair with digital signatures (future feature).

---

**Schema Version:** 2.1.0  
**Last Updated:** April 2026
