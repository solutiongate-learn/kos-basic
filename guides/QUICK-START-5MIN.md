# Knowledge Operating System (KOS) — 5-Minute Quick Start

**Goal**: Create your first knowledge frame and understand how KOS works.

**Time**: 5 minutes  
**No experience needed**: Just Markdown and a text editor

---

## What You'll Do

1. ✅ Clone the KOS repository
2. ✅ Create your first knowledge frame
3. ✅ Understand the frame structure
4. ✅ Learn what you can do next

---

## Step 1: Get the Repository (1 minute)

### Option A: GitHub Desktop (Easiest)
1. Go to the KOS GitHub repository
2. Click **Code** → **Open with GitHub Desktop**
3. Choose a folder and click **Clone**

### Option B: Command Line
```bash
git clone https://github.com/[username]/kos.git
cd kos
```

### Option C: Download ZIP
1. Click **Code** → **Download ZIP**
2. Extract the folder
3. Open it on your computer

**You now have all KOS templates and guides!** 📁

---

## Step 2: Create Your First Frame (2 minutes)

A **Knowledge Frame** is:
- A unit of knowledge in Markdown
- Structured with YAML metadata at the top
- Shareable, versionable, linkable

### Open a Template

Navigate to `templates/v2.0-core/` and open one:
- **KF-LearningNote.md** (best for beginners)
- KF-IdeaCapture.md (for ideas)
- KF-DecisionLog.md (for decisions)

### Copy This Template

```yaml
---
kf-id: KF-LEARN-001-20260411
kf-template: learning-note
kf-status: active
kf-source-type: "Article"
kf-source-title: "The Title of What You're Learning From"
kf-tags: #learning #knowledge-management
---

# What I Learned Today

## The Main Insight
[Write one sentence capturing the key idea]

## Why It Matters
[Why is this important to you or your work?]

## Concrete Example
[Give a specific example of this idea in action]

## Next Step
[What will you do with this knowledge?]
```

### Fill It In

Here's a real example:

```yaml
---
kf-id: KF-LEARN-001-20260411
kf-template: learning-note
kf-status: active
kf-source-type: "Article"
kf-source-title: "Knowledge Operating System Quick Start"
kf-tags: #learning #tools #productivity
---

# What I Learned About KOS

## The Main Insight
KOS treats knowledge as individual, shareable units called "frames" that can be linked together.

## Why It Matters
Instead of everything living in one notebook app, each idea is its own atomic unit that can be shared, versioned, and linked to related ideas.

## Concrete Example
If I learn about goal-setting, decision-making, and project planning, I create three separate frames and link them together. Later, someone can clone just the goal-setting frame and build on it.

## Next Step
I'll create frames for the next 5 things I learn and start linking them to see how my knowledge network grows.
```

---

## Step 3: Understand the Frame Structure (1 minute)

Every frame has two parts:

### Part 1: Metadata (The YAML Header)

```yaml
---
kf-id: KF-LEARN-001-20260411           # Unique ID for this frame
kf-template: learning-note              # Which template type
kf-status: active                       # active/draft/archived
kf-source-type: "Article"               # Where you learned this
kf-source-title: "The Title"            # What was the source
kf-tags: #learning #knowledge           # How to find this later
---
```

**Why metadata matters**: It makes your knowledge **machine-readable**. Claude, ChatGPT, and other tools can understand your frames better.

### Part 2: Content (Regular Markdown)

```markdown
# What I Learned Today

## The Main Insight
[Your learning summary]

## Why It Matters
[Why is this important?]

## Concrete Example
[Show it in action]

## Next Step
[What's your next action?]
```

**You write this like a normal Markdown file.** No special syntax needed.

---

## Step 4: Save & Share (1 minute)

### Save to GitHub

```bash
# 1. Navigate to your KOS folder
cd kos

# 2. Add your frame
git add your-first-frame.md

# 3. Create a commit
git commit -m "Add learning note about [your topic]"

# 4. Push to GitHub
git push
```

**That's it!** Your frame is now version-controlled, shareable, and part of your knowledge network.

### Share Your Learning

You can now:
- 📧 Send the file to a colleague
- 🐦 Share the GitHub link on Twitter
- 💼 Add it to LinkedIn
- 🔗 Link it to related frames using `[[wikilinks]]`

---

## What's Next? (Choose Your Adventure)

### Want to dive deeper?
→ [15-Minute Quick Start](QUICK-START-15MIN.md)

### Want to set up in Obsidian?
→ [Obsidian Setup Guide](guides/OBSIDIAN-SETUP.md)

### Want to use with Claude or ChatGPT?
→ [AI Integration Guide](guides/CLAUDE-INTEGRATION.md)

### Want to see all templates?
→ [Template Library](docs/TEMPLATE-LIBRARY.md)

### Want to understand the vision?
→ [Back to README](README.md)

---

## Key Takeaways

✅ A **Knowledge Frame** is atomic knowledge with metadata
✅ Metadata makes frames **linkable and shareable**
✅ KOS works with **any tool** (Obsidian, VS Code, ChatGPT, etc.)
✅ The **format is Markdown** (future-proof)
✅ **You can share** individual frames anytime

---

## Common Questions

**Q: Do I need to use Obsidian?**  
A: No. KOS works with any Markdown editor. Obsidian just makes it prettier.

**Q: Can I use this with ChatGPT/Claude?**  
A: Yes! See the [AI Integration Guide](guides/CLAUDE-INTEGRATION.md).

**Q: What if I make a mistake?**  
A: That's why we use Git. You can see your frame's history anytime.

**Q: Can I share individual frames?**  
A: Yes! Each frame is a complete unit. Share just the `.md` file.

**Q: How do I link frames together?**  
A: Use Markdown links: `[[name-of-frame]]` or `[link text](./frame.md)`

---

## You Just Completed the 5-Minute Start! 🎉

**What you've learned:**
- What a Knowledge Frame is
- How to create one
- Why metadata matters
- How to share it

**What's next:**
- Create 3 more frames on related topics (5 min)
- Link them together (5 min)
- Push to GitHub and share (2 min)

Then you're ready for the **[15-Minute Quick Start](QUICK-START-15MIN.md)** where you'll build an actual knowledge network.

---

**Questions?** Open an issue on GitHub or start a discussion. We're here to help! 🚀
