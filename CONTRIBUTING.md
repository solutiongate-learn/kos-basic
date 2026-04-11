# Contributing to KOS

Thank you for contributing to the Knowledge Operating System! Whether you're creating frames, validating quality, or building domains, you're helping build the knowledge economy.

---

## How to Contribute

### 1. **Create a Knowledge Frame** (Most Valuable)

Knowledge Frames are the atoms of KOS. Every frame is a YAML + Markdown file documenting one concept, technique, or learning path.

**Types of Frames:**
- **KF-ConceptExplainer** — "What is X?" Define a concept
- **KF-TechniqueGuide** — "How do I do X?" Step-by-step methodology
- **KF-Implementation** — Code implementation in Python/R/SQL/JavaScript
- **KF-Comparison** — "A vs B" — Compare two approaches
- **KF-LearningPath** — Ordered sequence of frames (prerequisites → expert)
- **KF-GlossaryTerm** — Definition for a term

👉 **Start here:** See `QUICK-START.md` for step-by-step frame creation guide.

### 2. **Validate Frames** (Help Quality)

Review pull requests to ensure:
- ✅ YAML metadata is complete and valid
- ✅ Prerequisites form a valid DAG (no circular dependencies)
- ✅ kf-level is consistent with prerequisites
- ✅ Code implementations actually run
- ✅ Links to other frames are correct
- ✅ Content is clear and well-written

**How to validate:**
1. Click "Files changed" on any PR
2. Add comments on specific lines
3. For code: run the implementation locally first
4. Approve or request changes

### 3. **Build a Domain** (Shape Roadmap)

A domain is a collection of 20+ frames in a specific area (Business Analytics, Data Science, Philosophy, etc.).

**To build a domain:**
1. Design a MOC (Master of Ceremonies) frame
   - Lists all frames in the domain
   - Shows recommended learning order
   - Links to each frame
2. Create 5-10 foundational frames
3. Submit as a domain PR
4. Become domain maintainer

**Current domains needing work:**
- [ ] Foundation-0 (20 frames) — base concepts
- [ ] Business Analytics (50 frames) — stats, visualization, dashboards
- [ ] Data Science (40 frames) — ML, statistics, algorithms
- [ ] Philosophy (30 frames) — epistemology, metaphysics, ethics
- [ ] Climate Science (35 frames) — systems, modeling, impacts
- [Submit a new domain](https://github.com/[your-repo]/knowledge-operating-system/issues/new?labels=domain-proposal)

---

## Frame Creation Checklist

### Before You Start

- [ ] Read `QUICK-START.md`
- [ ] Choose a frame template from `KOS-Vault/templates/`
- [ ] Pick a domain (see MOC-*.md files)
- [ ] Check if frame already exists (search MOC files)

### Writing Your Frame

- [ ] **Title is clear** — "What is X?" or "How to do X?"
- [ ] **Content is original** — Written from your understanding, not copied
- [ ] **Explain the why** — Not just what, but why it matters
- [ ] **2-3 examples** — Real-world illustrations
- [ ] **Link to prerequisites** — Using `[[frame-slug]]` links
- [ ] **No placeholder text** — All fields filled in
- [ ] **Code tested** (if applicable) — Actually runs
- [ ] **Licensed correctly** — Respect copyright

### YAML Metadata (Required Fields)

```yaml
---
kf-id: "KF-XXXXX-YYYYYYYYYY"  # Generate via `python .kos/scripts/generate-id.py`
kf-slug: "unique-name"        # URL-safe, lowercase, hyphens
kf-title: "Clear Title"       # What is this frame about?
kf-author: "your-github-handle"
kf-created: "2026-03-31"      # ISO date (YYYY-MM-DD)
kf-version: "1.0.0"           # Start at 1.0.0
kf-status: "draft"            # Always submit as "draft"
kf-level: 1                   # 1=intro, 2=intermediate, 3=advanced
kf-domain: "foundation"       # Which domain? See MOC files
kf-category: "concept"        # Usually matches kf-template
kf-template: "concept"        # Template type used
kf-tags:                      # Minimum 4 tags
  - "#domain#foundation"
  - "#topic#blockchains"
  - "#level#beginner"
  - "#status#draft"
kf-visibility: "public"       # public|private|premium
kf-license: "cc-by-4.0"       # Default. Can choose: cc0|mit|custom
kf-prerequisites: []          # List kf-ids of prerequisites
---
```

**How to generate kf-id:**
```bash
python .kos/scripts/generate-id.py --slug "your-frame-slug" --author "your-username"
# Output: KF-XXXXX-1234567890
```

### Markdown Content

```markdown
## Overview

One paragraph: what is this, why matters, who should read?

## Definition

2-3 paragraphs on the core concept.

## Examples

Real-world examples showing concept in action.

## Why This Matters

Practical applications and connections to other frames.

## Related Frames

- [[linked-frame-1]]
- [[linked-frame-2]]

## References

- [URL](http://example.com) — Why you cited this

## Author Notes

(Optional) Working notes, known issues, ideas for expansion.
```

---

## Pull Request Workflow

### Step 1: Fork & Clone

```bash
git clone https://github.com/[your-username]/knowledge-operating-system.git
cd knowledge-operating-system
git checkout -b add-my-frame
```

### Step 2: Create Your Frame

```bash
# Copy template
cp KOS-Vault/templates/KF-ConceptExplainer.md \
   KOS-Vault/Foundation-0/my-concept.md

# Edit the file
# - Update YAML metadata
# - Write markdown content
# - Save

# Generate kf-id
python .kos/scripts/generate-id.py --slug "my-concept" --author "your-handle"
# Copy the output and update kf-id in your frame
```

### Step 3: Validate Locally

```bash
# Run validation script (Phase 2+)
python .kos/scripts/validate-graph.py KOS-Vault/

# Check for common errors:
# - Circular prerequisites?
# - Broken links?
# - Duplicate kf-ids?
```

### Step 4: Commit & Push

```bash
git add KOS-Vault/Foundation-0/my-concept.md
git commit -m "Add: My Concept (KF-XXXXX)"

git push origin add-my-frame
```

### Step 5: Open Pull Request

1. Go to [GitHub repo](https://github.com/[your-repo]/knowledge-operating-system)
2. Click "New Pull Request"
3. Select your branch
4. **Title:** `Add: My Concept` or `Update: My Concept`
5. **Description:**
   ```markdown
   ## Summary
   - **Frame:** My Concept (KF-XXXXX)
   - **Type:** Concept / Technique / Implementation
   - **Domain:** Foundation-0
   - **Level:** 1 (Intro)
   - **Prerequisites:** [[what-is-kos]]

   ## Why This Matters
   This frame teaches...

   ## Checklist
   - [x] YAML metadata complete
   - [x] No placeholder text
   - [x] Links to prerequisites
   - [x] Tested locally
   - [x] Licensed CC-BY-4.0
   ```

### Step 6: Community Review

- Reviewers will check your frame
- They may request changes
- Make updates and push again (same PR auto-updates)
- Once approved, frame moves to "review" status
- Maintainer publishes frame

---

## Review Criteria

Reviewers check for:

| Criterion | What We Look For |
|-----------|------------------|
| **Clarity** | Can a learner understand from reading? |
| **Accuracy** | Is the content factually correct? |
| **Originality** | Written from first principles? No copyright issues? |
| **Structure** | Follows template format? YAML complete? |
| **Completeness** | All sections filled? Code tested? |
| **Links** | Prerequisites valid? Backlinks correct? |
| **Scope** | Right level? Right domain? |
| **Quality** | Professional tone? Well-edited? |

---

## Code of Conduct

We're building a welcoming, inclusive community. By contributing, you agree to:

- **Be respectful** — Engage constructively with reviewers
- **Give credit** — Cite sources, acknowledge ideas
- **Respect licenses** — Don't reproduce copyrighted content
- **Be honest** — Disclose conflicts of interest, data sources
- **Support others** — Help new contributors succeed

---

## Reputation & Recognition

### Author Badges (Phase 2+)

As you contribute, you earn badges:
- 🟢 **Contributor** — 1+ frame published
- 🔵 **Domain Expert** — 10+ frames in one domain
- 🟡 **Validator** — 20+ PR reviews approved
- 🟣 **Maintainer** — Domain lead
- 🔴 **Founding Member** — Early Phase 1 contributor

### Revenue Share (Phase 2+)

When you create a premium frame:
- **You earn:** 70% of sales
- **KOS platform:** 30%
- **Monthly payout** via PayPal/Stripe

### Featured Creators

Top creators featured on:
- Home page
- Domain landing pages
- Monthly newsletter
- Social media

---

## Getting Help

### Questions?
- Check `QUICK-START.md` for tutorials
- See `README.md` for architecture
- Read template files in `KOS-Vault/templates/`

### Stuck on something?
- Open a [GitHub Discussion](https://github.com/[your-repo]/knowledge-operating-system/discussions)
- Ask in [GitHub Issues](https://github.com/[your-repo]/knowledge-operating-system/issues)
- Email contact@kos.org

### Want to propose a feature?
- [Open a feature request](https://github.com/[your-repo]/knowledge-operating-system/issues/new?labels=enhancement)
- Describe the use case
- Include examples

---

## What We Need Most (Phase 1)

**Highest priority frames:**
- [ ] Foundation-0: 20 foundational concept frames
- [ ] Business Analytics: 50 frames on statistics, visualization, dashboards
- [ ] MOC frames for each domain
- [ ] Implementations (Python/R/SQL code)
- [ ] Domain bridge frames (connections across areas)

**See:** [ROADMAP.md](ROADMAP.md) for complete checklist

---

## License

By contributing, you agree:
- **Your content:** Default CC-BY-4.0 (you can choose different open license)
- **Code:** MIT License
- **You retain copyright** — We just get rights to publish

---

## Thank You!

Every frame you create helps someone learn. Every review you do keeps our community honest. Every domain you build shapes the future of knowledge.

**Let's build something great together.** 💙

Made with ❤️ by [Sudhanshu Singh](https://github.com/[username]) and contributors like you.
