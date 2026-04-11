# Knowledge Operating System (KOS) — 15-Minute Quick Start

**Goal**: Build your first knowledge network by linking frames together.

**Time**: 15 minutes (includes the 5-minute start)  
**Prerequisite**: Complete [5-Minute Quick Start](QUICK-START-5MIN.md) first

---

## What You'll Do

1. ✅ Create 3 related frames (on the same topic)
2. ✅ Link them together using wikilinks
3. ✅ See how knowledge compounds
4. ✅ Understand the power of federation

---

## Step 1: Create 3 Related Frames (5 minutes)

You already created one frame. Now create 2-3 more on the **same general topic**.

### Example: Learning About Productivity

**Frame 1**: Learning Note
- Source: Article about "Deep Work"
- Topic: How deep focus increases productivity

**Frame 2**: Idea Capture  
- New idea: "Time blocking" inspired by the article
- Testing plan: Try time blocking for one week

**Frame 3**: Decision Log
- Decision: Switch from calendar-based to time-block-based scheduling
- Reasoning: Deep Work shows focused blocks are more effective

---

## Step 2: Link Your Frames (3 minutes)

### The Power of Wikilinks

Markdown has a simple syntax for linking to other files:

```markdown
I learned about [[deep-work]] and created a new idea for [[time-blocking]].
```

This creates **knowledge connections** that compound over time.

### Add Links to Your Frames

Open your first frame and add this at the bottom:

```markdown
## Related Frames

- [[Frame-Name-2]] — What I learned
- [[Frame-Name-3]] — How I'll use it
```

Then open Frame 2 and add:

```markdown
## Related Ideas

- [[Frame-Name-1]] — The source article
- [[Frame-Name-3]] — How this connects to my decision
```

And Frame 3:

```markdown
## What Led Here

- [[Frame-Name-1]] — The original insight
- [[Frame-Name-2]] — The testing plan
```

### See Your Network

In Obsidian, open the **Graph View** (Ctrl/Cmd + G) to see your connected frames visually:

```
        Learning Note
             ↓ ↑
         ↙ ↙   ↖ ↖
    Idea Capture ← Decision Log
```

---

## Step 3: Understand Knowledge Compounding (2 minutes)

### What Just Happened

You went from:
- **Isolated knowledge** ("I learned something")
- **To a network** ("Here's how different ideas connect")

### Why This Matters

When you link knowledge:
- **Recall improves**: Seeing "this relates to that" helps you remember better
- **Discovery works**: Related ideas surface when you need them
- **Collaboration opens**: Others can see HOW you think
- **New insights emerge**: Patterns appear only when connected

### Real Example

Imagine you create frames on:
- 📚 Learning Note: "Stoicism philosophy"
- 💡 Idea Capture: "Apply Stoic principles to work stress"
- 🎯 Decision Log: "Stop reacting to emails immediately"

**Now the magic**: Six months later, you're learning about boundaries, and you see your network. You remember Stoicism helps with boundaries. You link them. A colleague sees your network and now they're reading about Stoicism too.

**Your knowledge just helped someone else.**

---

## Step 4: Commit Your Network (2 minutes)

### Save Everything to Git

```bash
# You should be in your KOS folder
cd kos

# Add all your frames
git add *.md

# Or if they're in subfolders
git add "my-frames/"

# Create a meaningful commit
git commit -m "Add knowledge network: [topic name]"

# Push to GitHub
git push
```

### What You've Created

Your GitHub repository now contains:
- 3 connected frames (knowledge units)
- Git history (version control)
- Public sharing (anyone can learn from you)

---

## Step 5: Explore Public Knowledge Networks (3 minutes)

### Clone a Public Awesome List

In KOS, you can import existing knowledge by cloning public repositories.

**Example**: JavaScript awesome list

```bash
# Inside your KOS repository
mkdir -p federation/javascript
cd federation/javascript
git clone https://github.com/sorrycc/awesome-javascript.git .
```

Now you have thousands of JavaScript resources. You can:
- 📝 Create frames that cite these resources
- 🔗 Link to specific projects
- 📊 Synthesize a meta-overview
- 🤝 Share your synthesis

### Create a Synthesis Frame

Now create a new frame that brings it together:

```yaml
---
kf-id: KF-SYNTHESIS-001-20260411
kf-template: synthesis-frame
kf-status: active
kf-source-type: "Knowledge Network"
kf-tags: #synthesis #javascript #learning
---

# JavaScript Ecosystem Overview

## What I Found

From the JavaScript awesome list, the ecosystem breaks into:
- **Frameworks**: React, Vue, Angular, Svelte
- **Build Tools**: Webpack, Vite, Rollup
- **Package Managers**: npm, yarn, pnpm
- **Testing**: Jest, Vitest, Playwright

## Key Insight

The JavaScript ecosystem is so rich that beginners get overwhelmed. But it breaks cleanly into categories.

## For Someone Learning JavaScript

- Start with Node.js + npm (basics)
- Pick ONE framework (React recommended)
- Learn testing alongside (Jest)
- Later explore build optimization

## Related Frames

- [[learning-note-javascript]]
- [[decision-selecting-framework]]
```

---

## Step 6: Share Your Network (Optional, but Powerful)

### Make Your Frames Discoverable

Add your knowledge to places where others learn:

```bash
# Update your GitHub profile with a link to your KOS
# In your GitHub bio: "My knowledge: https://github.com/[you]/kos"

# Tweet about your frames
# "Today I created a knowledge network on [topic] using @KOSystem"

# Add to Reddit/communities where relevant
# "I created a knowledge frame on [topic] here: [link]"
```

### Link Back to Sources

Every frame should credit where you learned:

```yaml
kf-source-type: "Book"
kf-source-title: "Atomic Habits by James Clear"
```

---

## What You've Built

✅ A 3-frame knowledge network on one topic  
✅ Linked frames (showing relationships)  
✅ Version-controlled knowledge (Git history)  
✅ Shareable knowledge (GitHub URL)  
✅ Foundation for collaboration (others can remix)

---

## What's Next?

### Go Deeper: 30-Minute Full Setup
→ [30-Minute Quick Start](QUICK-START-30MIN.md)

### Set Up a Beautiful Interface
→ [Obsidian Setup Guide](guides/OBSIDIAN-SETUP.md)

### Share Across Multiple Platforms
→ [Sharing Guide](guides/SHARING-GUIDE.md)

### Use With Claude, ChatGPT, or Other AI
→ [AI Integration Guide](guides/CLAUDE-INTEGRATION.md)

### Create Specialized Frames for Your Domain
→ [All Templates](templates/)

### Understand How Federation Works
→ [Federation Guide](docs/FEDERATION.md)

---

## Pattern Recognition (Going Further)

Now that you understand linking, notice:

**Individual frames** are like cells.
**Linked frames** are like tissues.
**A knowledge network** is like an organism.

The more you link, the more powerful your knowledge becomes because:
- You can navigate ideas faster
- New patterns emerge
- You can teach others (showing your thinking)
- Collaboration multiplies value

---

## Common Questions at This Stage

**Q: Should I link everything?**  
A: No, only genuine relationships. "Is this actually related?" is your test.

**Q: What if I create frames in different tools?**  
A: KOS is tool-agnostic. Use Obsidian, VS Code, any editor. They all read the same files.

**Q: Can I edit my frames later?**  
A: Absolutely. Git tracks all changes. You can see the history anytime.

**Q: Can someone else improve my frame?**  
A: Yes! They can fork your repo, improve it, and do a pull request.

**Q: How do I know if my network is "good"?**  
A: If you find the links helpful. That's it. Simple test.

---

## You Just Built a Knowledge Network! 🎉

**What you accomplished:**
- Created linked knowledge frames
- Built a personal knowledge network
- Learned how knowledge compounds
- Explored public knowledge
- Understood federation

**Your next steps:**
- Keep creating frames (daily)
- Keep linking related ideas
- Share your thinking publicly
- Help others improve

---

## Key Insight

Knowledge is most powerful when it's:
- **Personal** (yours)
- **Shared** (publicly)
- **Linked** (connected)
- **Versioned** (traceable)

You just did all four. ✨

---

**Ready to go deeper?** → [30-Minute Setup Guide](QUICK-START-30MIN.md)

**Questions or feedback?** → Open an issue on GitHub

---

*The knowledge revolution starts with frames. You've built your first network.*

*Now imagine thousands of people doing the same, linking across communities.*

*That's the future KOS is building toward.* 🚀
