# Quick Start: Get KOS Running in 5 Minutes

Welcome! This guide gets you up and running with KOS in Obsidian. By the end, you'll have a working knowledge vault and understand the core concepts.

---

## Prerequisites

- **Obsidian** (free) — [Download here](https://obsidian.md)
- **Git** (optional, for contributions) — [Download here](https://git-scm.com)
- **Text editor** (VS Code, Sublime, etc. — optional for editing YAML)

---

## Step 1: Download KOS

### Option A: Via Git (Recommended for contributors)
```bash
git clone https://github.com/[your-repo]/knowledge-operating-system.git
cd knowledge-operating-system
```

### Option B: Download ZIP (For casual users)
1. Go to [GitHub repo](https://github.com/[your-repo]/knowledge-operating-system)
2. Click **Code** → **Download ZIP**
3. Unzip to a folder (e.g., `~/Documents/KOS`)

---

## Step 2: Open in Obsidian

1. **Launch Obsidian** (download from obsidian.md if you haven't)
2. Click **Open folder as vault**
3. Navigate to your `knowledge-operating-system` folder
4. Select the `KOS-Vault` subfolder → **Open**

Obsidian will ask: "Trust author and enable plugins?" → Click **Trust author**

---

## Step 3: Explore the Graph

In the left sidebar, you'll see:

| Item | What It Is |
|------|-----------|
| **File explorer** | Folder structure of frames |
| **Graph view** | Visual prerequisite network |
| **Backlinks** | Frames that reference this one |
| **Outline** | Table of contents for current frame |

👉 **Click the graph icon** (top-right) to see your knowledge network.

---

## Step 4: Read Your First Frame

1. Open **`MOC-Foundation-0.md`** (Master of Ceremonies)
2. This is your **guide map** — it lists all Foundation-0 frames
3. Click a link to explore (e.g., `what-is-kos.md`)

**What you'll see:**
- YAML header with metadata (kf-id, kf-author, kf-status)
- Markdown content below the `---` divider
- Links to prerequisite frames
- Attribution and citations

---

## Step 5: Understand the Structure

### YAML Metadata (Top of Every Frame)

```yaml
---
kf-id: "KF-XXXXX-1234567890"    # Unique identifier
kf-slug: "what-is-kos"           # Human-readable URL
kf-title: "What is KOS?"         # Display name
kf-author: "author-username"     # GitHub username
kf-created: "2026-03-31"         # ISO date
kf-version: "1.0.0"              # Semantic version
kf-status: "published"           # draft|review|published
kf-level: 1                      # 1=intro, 2=intermediate, 3=advanced
kf-domain: "foundation"          # Knowledge domain
kf-template: "concept"           # Template type used
kf-tags: ["#concept", "#foundation"]  # Search tags
kf-visibility: "public"          # public|private|premium
kf-license: "cc-by-4.0"          # Content license
kf-prerequisites: []             # Depends on these frames
---
```

**Key fields:**
- `kf-id` — Never changes after publish. Identifies exact version.
- `kf-slug` — Human-friendly. Used in URLs.
- `kf-status` — Shows workflow: draft → review → published
- `kf-prerequisites` — What you should read first
- `kf-level` — Self-directed learner? Start at level 1.

---

## Step 6: Create Your First Frame

### Copy a Template

1. Navigate to **`KOS-Vault/templates/`**
2. Open **`KF-ConceptExplainer.md`** (simplest template)
3. **Right-click** → **Duplicate** → Give it a new name
   - Example: `my-first-concept.md`

### Edit the YAML

Replace the template placeholders:

```yaml
kf-id: "KF-XXXXX-9999999999"     # Keep this format, replace XXXXX
kf-slug: "my-first-concept"       # Your chosen name
kf-title: "My First Concept"      # Display title
kf-author: "your-github-username" # Your name
kf-created: "2026-03-31"          # Today's date (YYYY-MM-DD)
kf-domain: "foundation"           # Which domain? (see MOC files)
kf-tags: ["#concept", "#test"]   # Add meaningful tags
```

### Write Your Content

Below the `---` divider, write your explanation:

```markdown
## Overview

One paragraph: what is this concept, why does it matter?

## Definition

2-3 paragraphs explaining the core idea.

## Examples

Real-world examples showing the concept in action.

## Why This Matters

Practical implications and connections to other frames.
```

### Save & Preview

- **Save** (Ctrl+S / Cmd+S)
- **Switch to preview** mode (top-right toggle)
- Check that formatting looks good

---

## Step 7: Link to Other Frames

To reference another frame, use standard Obsidian links:

```markdown
This relates to [[what-is-kos]] and [[yaml-schema]].
```

**Obsidian will:**
- Show autocomplete as you type
- Add backlinks automatically
- Display linked frames in graph view

---

## Step 8: Submit Your Frame

### For Contributors (via Git)

```bash
# 1. Create a new branch
git checkout -b add-my-frame

# 2. Add your frame to KOS-Vault/Foundation-0/ (or appropriate domain)
cp my-first-concept.md KOS-Vault/Foundation-0/

# 3. Commit with descriptive message
git add KOS-Vault/Foundation-0/my-first-concept.md
git commit -m "Add: My First Concept (KF-XXXXX)"

# 4. Push to your fork
git push origin add-my-frame

# 5. Open Pull Request on GitHub
# - Title: "Add: My First Concept"
# - Description: Why this frame matters
```

### For Everyone Else

1. Save your frame as a text file
2. Share via [GitHub Issues](https://github.com/[your-repo]/knowledge-operating-system/issues)
3. Or email: contact@kos.org

---

## Step 9: Learn More

### Browse Domains

**Foundation-0** (Fundamentals)
- What is KOS?
- YAML Schema
- Blockchain Basics
- How to Create Frames

**Business Analytics** (Coming soon)
- Descriptive Statistics
- Data Visualization
- Causal Inference
- And more...

### Follow a Learning Path

1. Open a **`KF-LearningPath`** frame (once published)
2. It shows prerequisite order
3. Follow the `kf-prerequisites` links in order

### Get Credentials (Phase 2+)

Once you complete a learning path:
- Receive hash-anchored credential
- Proves you learned from specific frame versions
- Portable — works across platforms

---

## Step 10: Join the Creator Economy (Phase 2+)

Future phases will let you:
- **Sell** high-quality frames (70% revenue share)
- **Share** free content to build audience
- **Earn** from creator subscriptions

For now, focus on creating great frames and building your reputation.

---

## Troubleshooting

### **Frames not showing in graph view?**
- Make sure you're in the `KOS-Vault` folder
- Graph icon is in top-right corner
- If still not working: close & reopen vault

### **Links not working (turning red)?**
- Check the spelling of the frame slug
- Make sure the linked frame exists in the vault
- Use `[[frame-slug]]` format (lowercase, hyphens)

### **YAML parsing errors?**
- Make sure each key is followed by a colon `:` and space
- Strings with special characters need quotes: `"my: value"`
- Use proper indentation (spaces, not tabs)

### **Want to learn more?**
- See `CONTRIBUTING.md` for frame submission guidelines
- Check `README.md` for architecture details
- Read the templates in `KOS-Vault/templates/`

---

## Next Steps

✅ **Just completed Quick Start?** You're ready to:
1. Explore more frames in the vault
2. Create your own frame (see Step 6-8)
3. Share your frame via PR or email

✅ **Want to contribute more?**
- See `CONTRIBUTING.md` for detailed guidelines
- Browse `ROADMAP.md` for Phase 1 priorities
- Check `MOC-*.md` files to see what's needed in each domain

✅ **Have questions?**
- Open a GitHub issue
- Email contact@kos.org
- Join discussions (coming Phase 2)

---

**Happy learning. Happy creating. Welcome to KOS.** 🚀
