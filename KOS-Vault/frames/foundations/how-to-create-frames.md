---
kf-id: "KF-00005-20260331"
kf-slug: "how-to-create-frames"
kf-title: "How to Create Knowledge Frames"
kf-author: "sudhanshu-singh"
kf-created: "2026-03-31"
kf-version: "1.0.0"
kf-status: "published"
kf-level: 1
kf-domain: "foundation"
kf-template: "technique"
kf-tags: ["#technique", "#creation", "#tutorial"]
kf-visibility: "public"
kf-license: "cc-by-4.0"
kf-prerequisites: ["KF-00001-20260331", "KF-00003-20260331"]
---

# How to Create Knowledge Frames

## Overview

A Knowledge Frame is a single, atomic unit of knowledge in YAML + Markdown format. This guide walks you through creating your first frame in 30 minutes.

## Prerequisites

- Basic familiarity with Markdown
- A text editor (VS Code, Sublime, Obsidian)
- This KOS vault (downloaded and opened)

## Step 1: Choose Your Frame Type (5 min)

Six frame types exist. Pick one:

| Type | Good For | Difficulty |
|------|----------|------------|
| **Concept** | "What is X?" | Easy ⭐ |
| **Technique** | "How to do X?" | Easy ⭐ |
| **Implementation** | Show code | Medium ⭐⭐ |
| **Comparison** | "A vs B" | Medium ⭐⭐ |
| **Learning Path** | Ordered sequence | Hard ⭐⭐⭐ |
| **Glossary** | Define a term | Easy ⭐ |

**For your first frame:** Pick **Concept** or **Technique**. Easiest to write.

---

## Step 2: Pick a Topic (5 min)

**Look at MOC files:**
- Open `MOC-Foundation-0.md` to see what's needed
- Pick a frame that says `⏳ Planned`
- Or create something completely new

**Examples:**
- "What is a hash function?" (Concept)
- "How to link frames in Obsidian" (Technique)
- "Git vs GitHub explained" (Comparison)

---

## Step 3: Copy a Template (5 min)

1. Open `KOS-Vault/templates/KF-ConceptExplainer.md` (or your template type)
2. Copy the entire contents
3. Create new file: `KOS-Vault/frames/foundations/my-topic.md`
4. Paste the template

---

## Step 4: Fill in YAML Metadata (5 min)

At the top of your file, fill in these fields:

```yaml
---
kf-id: "KF-XXXXX-20260331"          # Generate via script or use sequential number
kf-slug: "my-first-frame"            # Your chosen name
kf-title: "My First Frame"           # Display title
kf-author: "your-github-handle"      # Your GitHub username
kf-created: "2026-03-31"             # Today (YYYY-MM-DD)
kf-version: "1.0.0"                  # Start at 1.0.0
kf-status: "draft"                   # Always start as "draft"
kf-level: 1                          # 1=intro, 2=intermediate, 3=advanced
kf-domain: "foundation"              # Which domain?
kf-template: "concept"               # Template type
kf-tags:                             # At least 4 tags
  - "#concept"
  - "#your-topic"
  - "#level#beginner"
  - "#draft"
kf-visibility: "public"
kf-license: "cc-by-4.0"
kf-prerequisites: []                 # Leave empty for first frame
---
```

---

## Step 5: Write Your Content (10 min)

Below the `---` divider, write Markdown content:

```markdown
# Your Title

## Overview
2-3 sentences. What is this? Why does it matter?

## Definition
2-3 paragraphs explaining the core concept.

## Examples
Real-world examples showing your topic in action.

## Why This Matters
Practical applications and importance.

## Related Frames
- [[other-frame-slug]]
- [[another-frame]]

## References
- [Source](http://example.com) — Why you cited this
```

**Length:** 300-1000 words for a solid frame.

---

## Step 6: Add Links to Other Frames (5 min)

Link to related frames using Obsidian format:

```markdown
This relates to [[what-is-kos]] and [[yaml-schema-basics]].
```

**Format:** `[[frame-slug]]` (lowercase, hyphens, no .md)

Obsidian will auto-complete as you type.

---

## Step 7: Test in Obsidian (5 min)

1. Save your file
2. Open KOS-Vault in Obsidian
3. Search for your frame (Cmd+K or Ctrl+K)
4. Click to preview
5. Check that:
   - YAML is valid (no errors)
   - Links appear in backlinks
   - Preview looks good

**If you see red links:** Make sure the linked frame exists.

---

## Step 8: Submit Your Frame (5 min)

### Option A: Via GitHub (for contributors)

```bash
# 1. Create branch
git checkout -b add-my-first-frame

# 2. Add file
git add KOS-Vault/frames/foundations/my-first-frame.md

# 3. Commit
git commit -m "Add: My First Frame (KF-XXXXX)"

# 4. Push
git push origin add-my-first-frame

# 5. Open PR on GitHub
```

### Option B: Via Email
Send file to contact@kos.org with subject: "New Frame: My First Frame"

### Option C: Via GitHub Issue
1. [Open new issue](https://github.com/[your-repo]/knowledge-operating-system/issues)
2. Paste frame content
3. Title: "Proposed: My First Frame"

---

## Common Mistakes to Avoid

❌ **Don't:** Leave YAML fields empty
✅ **Do:** Fill all required fields

❌ **Don't:** Copy from Wikipedia or blogs (copyright issues)
✅ **Do:** Write from your understanding

❌ **Don't:** Make it too long (5,000+ words)
✅ **Do:** Keep it focused (300-1000 words)

❌ **Don't:** Forget prerequisites
✅ **Do:** List frames you assume readers know

❌ **Don't:** Use emoji extensively in content
✅ **Do:** Use markdown formatting (bold, lists, headers)

---

## Example: A Real Frame (Concept)

```yaml
---
kf-id: "KF-00006-20260331"
kf-slug: "what-is-a-hash"
kf-title: "What is a Hash Function?"
kf-author: "your-username"
kf-created: "2026-03-31"
kf-version: "1.0.0"
kf-status: "draft"
kf-level: 1
kf-domain: "foundation"
kf-template: "concept"
kf-tags: ["#concept", "#cryptography", "#hashing"]
kf-visibility: "public"
kf-license: "cc-by-4.0"
kf-prerequisites: []
---

# What is a Hash Function?

## Overview

A hash function is a mathematical algorithm that takes any input and produces a fixed-length "fingerprint." The same input always produces the same output, but different inputs produce different outputs.

## Definition

A hash function `H(x)` converts input `x` (any size) to output `H(x)` (fixed size):

- Input: "hello world" (11 characters)
- SHA-256: `b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9` (64 chars)

## Examples

**Real World:**
- Fingerprints uniquely identify people
- Checksums verify file integrity
- Passwords stored as hashes (not plaintext)

## Why This Matters

Hash functions enable:
- Secure password storage
- Content verification
- Blockchain integrity
- File integrity checking

## Related Frames
- [[three-identifier-system]] — uses hashing
- [[blockchain-basics]] — builds on hashing

---
```

---

## Checklist

Before submitting, verify:

- [ ] YAML fields all filled
- [ ] No placeholder text remains
- [ ] At least 300 words of content
- [ ] 4+ tags provided
- [ ] Links formatted as `[[slug]]`
- [ ] Tested in Obsidian
- [ ] No copyright issues
- [ ] kf-status is "draft"

---

## Next Steps

1. **Write your frame now** — Pick a topic, follow steps above
2. **Submit via GitHub** — See Option A in Step 8
3. **Wait for review** — Validator checks quality
4. **Celebrate** — Your frame is published!

---

## Questions?

- Check templates in `KOS-Vault/templates/`
- Read existing frames for examples
- Email contact@kos.org

---

**Status:** Published
**Level:** Beginner
**Time to Read:** 8 minutes
**Time to Create a Frame:** 30 minutes
**License:** CC-BY-4.0
