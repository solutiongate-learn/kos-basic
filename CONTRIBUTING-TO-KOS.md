# Contributing to Knowledge Operating System (KOS)

**First**: Thank you for being interested in making KOS better! 

This document explains how to contribute, what kinds of contributions we need, and the process.

---

## Table of Contents

1. [Ways to Contribute](#ways-to-contribute)
2. [How to Get Started](#how-to-get-started)
3. [Contribution Process](#contribution-process)
4. [Pull Request Guidelines](#pull-request-guidelines)
5. [Code of Conduct](#code-of-conduct)
6. [Questions?](#questions)

---

## Ways to Contribute

### 1. Create & Share Templates ⭐ (Most Needed)

**We need**: Domain-specific templates

**Examples**:
- **Legal**: KF-Contract-Template, KF-Legal-Opinion
- **Medicine**: KF-Patient-Case, KF-Research-Protocol
- **Design**: KF-Design-Brief, KF-Design-Decision
- **Teaching**: KF-Lesson-Plan, KF-Student-Project
- **Science**: KF-Lab-Report, KF-Literature-Review

**How to contribute**:
1. Create your template in markdown
2. Add to `templates/` folder
3. Include description (purpose, fields, example)
4. Submit pull request

**Example template submission**:
```markdown
# KF-Contract-Template.md

Legal contract template for KOS

## Purpose
Quick template for capturing contract details, terms, obligations

## YAML Fields
- kf-contract-type: (employment, service, NDA, etc)
- kf-parties: Who are the parties?
- kf-effective-date: When does it start?
- kf-review-date: When should we review?

## Template
[Full template here]

## Example
[Real example of filled-in template]
```

### 2. Improve Documentation

**We need**: 
- Better guides for specific use cases
- Clearer explanations of complex concepts
- Real-world examples
- Tutorials
- FAQ improvements

**How to contribute**:
1. Edit existing docs or create new guides
2. Check for clarity (can a beginner understand?)
3. Add examples from real use
4. Submit pull request

**Good doc improvements**:
- "I was confused by X, here's a clearer explanation"
- "Add example of [use case]"
- "Fix typo in guide"
- "Add section on [topic]"

### 3. Create Examples

**We need**: Real-world KOS workflows

**Examples**:
- Complete learning journey (4+ frames over time)
- Team decision log (showing governance)
- Research workflow (with data lineage)
- Educational course setup
- Community knowledge network

**How to contribute**:
1. Create the example in `examples/` folder
2. Create README explaining the example
3. Show how frames connect
4. Submit pull request

### 4. Build Tools

**We need**: Conversion tools, importers, plugins

**Ideas**:
- CSV → KOS frame converter
- Event log → KOS frame converter
- Obsidian plugin for KOS validation
- VS Code plugin for KOS templates
- Blog exporter (KOS frames → blog posts)

**How to contribute**:
1. Discuss in [GitHub Issues](../../issues) first
2. Explain: Problem, solution, implementation
3. Build (code or no-code tools)
4. Submit pull request with docs

### 5. Find & Report Bugs

**We need**: People testing KOS and finding issues

**Examples of bugs**:
- Template doesn't work as described
- Link in docs is broken
- Example produces error
- Confusing instructions
- Typos

**How to report**:
1. Create [GitHub Issue](../../issues/new)
2. Title: Clear description
3. Description: Steps to reproduce, what happened, what should happen

**Example issue**:
```
Title: QUICK-START-5MIN shows code block but doesn't explain yaml

Description:
When I followed the 5-minute guide, I copied the code block but didn't understand 
what the YAML was. The guide assumes people know what `kf-id` and `kf-template` are.

Steps to reproduce:
1. Go to QUICK-START-5MIN.md
2. Look at "Copy This Template" section
3. Follow along without prior YAML knowledge

Expected:
Brief explanation of what each YAML field does

Actual:
No explanation, just shown code
```

### 6. Suggest Improvements

**We need**: Ideas for making KOS better

**Ideas we love**:
- "I tried to do [task] and couldn't find a guide"
- "I think KOS should support [feature]"
- "Here's a workflow that could be better supported"
- "What about [use case]?"

**How to suggest**:
1. [Open Discussion](../../discussions/new)
2. Title: Your idea
3. Description: Why this would help, examples

---

## How to Get Started

### 1. Fork the Repository

```bash
# Visit https://github.com/[kos]/kos
# Click "Fork" (top right)
# You now have your own copy
```

### 2. Clone Your Fork

```bash
git clone https://github.com/[your-username]/kos.git
cd kos
```

### 3. Create a Branch

```bash
# For templates
git checkout -b add-template-contract

# For docs improvements
git checkout -b improve-guide-obsidian

# For examples
git checkout -b example-research-workflow

# For bug fixes
git checkout -b fix-broken-link-readme
```

### 4. Make Your Changes

- Edit/add files
- Test locally (open in Obsidian, check links, etc.)
- Commit when ready

```bash
git add [your files]
git commit -m "Add contract template with legal fields"
```

### 5. Push to Your Fork

```bash
git push origin [your-branch-name]
```

### 6. Create Pull Request

- Go to https://github.com/[kos]/kos
- Click "Pull Requests" tab
- Click "New Pull Request"
- Select your branch
- Fill in description
- Submit!

---

## Contribution Process

### For Small Changes (Documentation, Templates)

```
1. Fork repo
2. Create branch
3. Make changes (templates, docs)
4. Commit with clear message
5. Push to your fork
6. Create pull request
7. We review & merge
```

**Timeline**: Usually merged within 1-2 weeks

### For Larger Changes (Tools, Major Features)

```
1. Open issue/discussion first
   "I want to build X because Y. Here's my approach"
2. Get feedback from maintainers
3. Fork repo
4. Create branch
5. Implement with updates
6. Submit pull request
7. We review, you iterate
8. Merge when ready
```

**Timeline**: Depends on scope, but we work quickly

---

## Pull Request Guidelines

### Title

Clear, specific:
- ✅ "Add investment decision template"
- ✅ "Fix broken link in OBSIDIAN-SETUP"
- ✅ "Improve FAQ clarity on AI tools"
- ❌ "Updates"
- ❌ "Fix stuff"

### Description

Include:

```markdown
## What This Changes

Brief summary of what you added/changed/fixed

## Why

Why is this valuable? What problem does it solve?

## Testing

How did you test this? (Opened in Obsidian? Checked links? etc.)

## Checklist

- [ ] Follows KOS format (YAML + Markdown)
- [ ] No broken links (checked locally)
- [ ] Clear naming (filenames make sense)
- [ ] Documented (instructions or README included)
- [ ] Licensed correctly (CC-BY-SA 4.0 or compatible)
```

### Code Quality

For template/doc contributions:
- ✅ Clear structure (logical sections)
- ✅ Examples included (working examples)
- ✅ No typos (spellcheck)
- ✅ Links tested (actually work)
- ✅ Format consistent (with other templates/docs)

For tool contributions:
- ✅ Tested (works as described)
- ✅ Documented (clear usage)
- ✅ Dependencies minimal (as few as possible)
- ✅ License compatible (CC-BY-SA 4.0 or open source)

### Feedback

If we ask for changes:
- Don't worry! That's normal
- Update your PR with changes
- Respond to feedback
- We'll review again
- Merge when ready

---

## Code of Conduct

### Our Principles

1. **Respectful**: Treat everyone with kindness
2. **Inclusive**: Welcome all perspectives
3. **Open**: Assume good intent
4. **Focused**: Keep discussions on-topic
5. **Safe**: Harassment won't be tolerated

### Expected Behavior

✅ Be kind in feedback ("This could be clearer..." vs "This is stupid")  
✅ Give credit (mention collaborators, sources)  
✅ Listen (others might see something you missed)  
✅ Focus on ideas (not personalities)  
✅ Ask questions (if you don't understand)

### Unacceptable Behavior

❌ Harassment, discrimination, abuse  
❌ Hate speech or slurs  
❌ Unwelcome sexual content  
❌ Doxxing (sharing private info)  
❌ Spam or self-promotion

**Violations**: Report to maintainers. We will address promptly.

---

## Types of Contributions & Level of Review

| Type | Review Time | Complexity | Scope |
|------|-------------|-----------|-------|
| Template | 1-2 weeks | Low | 5-10 people benefit |
| Doc fix | 1 week | Low | Clarity, typos |
| New guide | 2 weeks | Medium | Specific use case |
| Example | 2 weeks | Medium | Real workflow |
| Tool | 2-4 weeks | High | Broad ecosystem |
| Major feature | 1+ month | Very High | KOS architecture |

---

## What Happens After PR Submission

1. **Initial Review** (1-3 days)
   - Does it fit KOS mission?
   - Does it follow guidelines?
   - Quick feedback or approval

2. **Community Review** (3-7 days)
   - Others read and test
   - Feedback on quality, clarity
   - You respond to questions

3. **Final Review** (1-3 days)
   - Maintainers decide
   - Either: approved/merged or needs revision

4. **Merge & Celebrate** 🎉
   - Your contribution is live!
   - You're credited in commit history
   - It helps thousands

---

## Recognition

Contributors are:
- ✅ Listed in [CONTRIBUTORS.md](CONTRIBUTORS.md)
- ✅ Credited in commit messages
- ✅ Thanked in release notes
- ✅ Featured (if major contribution)

---

## Questions?

- 📖 **This document unclear?** → Suggest an improvement
- 💡 **Have an idea?** → [Open discussion](../../discussions)
- 🤔 **Not sure where to start?** → Ask in [Issues](../../issues)
- 🐛 **Found a bug?** → [Report it](../../issues/new)

---

## In Summary

**Contributing to KOS is**:
- ✅ Welcomed (we love contributors!)
- ✅ Flexible (many ways to help)
- ✅ Appreciated (you're helping everyone)
- ✅ Rewarding (your work matters)

**We'll**:
- ✅ Guide you (first-time friendly)
- ✅ Review fairly (constructive feedback)
- ✅ Merge quickly (if it's good)
- ✅ Credit you (always)

**Let's build this together.** 🚀

---

*Last updated: April 11, 2026*  
*KOS Version: 2.1.0*  
*Questions?* [Ask in Issues](../../issues)
