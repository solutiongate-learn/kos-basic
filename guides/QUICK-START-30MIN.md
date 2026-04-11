# Knowledge Operating System (KOS) — 30-Minute Setup

**Goal**: Complete setup with Obsidian + Federation + Multi-channel sharing.

**Time**: 30 minutes (includes 5 & 15-minute starts)  
**Prerequisite**: Complete [15-Minute Quick Start](QUICK-START-15MIN.md) first

---

## What You'll Do

1. ✅ Set up Obsidian for a beautiful interface
2. ✅ Understand and use GitHub federation
3. ✅ Create a shareable knowledge network
4. ✅ Learn to share frames to multiple channels
5. ✅ Set up for ongoing knowledge building

---

## Step 1: Set Up Obsidian (10 minutes)

### Why Obsidian?

- 🎨 **Beautiful**: Graph view, visual interface
- 🔗 **Linking**: Easy wikilink support
- 🔍 **Search**: Find anything instantly
- 🖥️ **Offline**: Works completely local
- 🎨 **Customizable**: Themes, plugins, layouts

### Install Obsidian

1. Go to [obsidian.md](https://obsidian.md)
2. Download for your OS (Mac, Windows, Linux)
3. Install (takes 2 minutes)
4. Launch Obsidian

### Open Your KOS Vault

1. Click **Open** in the startup screen
2. Select your KOS folder
3. Click **Open** to confirm

**Your frames are now visible in Obsidian!** 📁

### Enable Key Features

Go to **Settings** (left sidebar, gear icon):

#### 1. Turn On Graph View
- Settings → Core Plugins → Graph View (toggle ON)
- View → Open graph view (Ctrl/Cmd + G)
- See your knowledge network visually!

#### 2. Turn On Backlinks
- Settings → Core Plugins → Backlinks (toggle ON)
- Now see what links to each frame

#### 3. Turn On Search
- Settings → Core Plugins → Search (toggle ON)
- Find any frame instantly with Ctrl/Cmd + F

#### 4. Set Theme
- Settings → Appearance → Theme
- Choose "Dark mode" (easier on eyes)
- Or pick any theme you like

#### 5. Install Essential Plugins (Optional)
- Settings → Community Plugins → Browse
- Search "Obsidian Git" → Install
  - Now you can push to GitHub without terminal
- Search "Dataview" → Install
  - Advanced queries across frames

### Your Obsidian Setup

You now have:
- 📂 Local vault with all your frames
- 🔗 Visual graph of your knowledge network
- 🔍 Instant search
- 🎨 Beautiful interface
- 🔄 Git integration (auto-push)

---

## Step 2: Understand GitHub Federation (8 minutes)

### What is Federation?

**Federation** = Sharing knowledge across repositories without central control.

Instead of everyone having to use one app or server:
- Your KOS repo has your frames
- Friend's KOS repo has their frames
- You can link, remix, and learn from each other
- No central authority

### Real Federation Example

```
You                Your Friend           Research Community
└─ KOS repo        └─ KOS repo          └─ KOS public repo
   ├─ Deep Work    ├─ Productivity       ├─ 100 papers
   ├─ Focus        ├─ Time blocking      ├─ Study designs
   └─ Learning     └─ Note-taking        └─ Results database
       ↓ ↓ ↓        ↓ ↓ ↓                    ↓ ↓ ↓
    Everyone can link, remix, improve!
```

### Implement Federation in Your KOS

#### Step 1: Create Federation Folder

```bash
cd your-kos
mkdir federation
cd federation
```

#### Step 2: Clone a Public Source

Clone an "awesome list" (curated resource collection):

```bash
# Example: awesome-python
git clone https://github.com/vinta/awesome-python.git python

# Example: awesome-javascript
git clone https://github.com/sorrycc/awesome-javascript.git javascript

# Example: awesome-learning (meta!)
git clone https://github.com/learn-anything/learn-anything.github.io.git learning
```

#### Step 3: Reference in Your Frames

Create a new frame:

```yaml
---
kf-id: KF-AWESOME-001-20260411
kf-template: github-knowledge-network
kf-status: active
kf-title: "Python Learning Resources"
kf-tags: #python #learning #awesome
---

# Python Learning Resources

## Sources

I've federated these public repositories:
- [[python]] — awesome-python GitHub repo
- [[learning]] — learn-anything platform

## My Synthesis

From the combined resources, Python learning breaks into:
- **Basics**: Syntax, data structures, control flow
- **Web**: Django, Flask, FastAPI
- **Data Science**: NumPy, Pandas, Scikit-learn
- **Testing**: pytest, coverage

## Resources I Found

### For Beginners
- Python docs (official)
- Real Python tutorials
- Automate the Boring Stuff with Python

### For Web Development
- Django for Beginners
- FastAPI tutorial
- Flask mega-tutorial

## Next Frame

[[my-python-learning-plan]] — How I'll learn based on these resources
```

---

## Step 3: Create a Shareable Knowledge Network (7 minutes)

### What We're Building

An **index frame** that shows your complete knowledge network in one place.

### Create Index Frame

```yaml
---
kf-id: KF-INDEX-001-20260411
kf-template: index-frame
kf-status: active
kf-title: "[Your Name]'s Knowledge Network"
kf-tags: #index #network #knowledge
---

# [Your Name]'s Knowledge Network

Welcome to my public knowledge base. This is how I think and what I'm learning.

## Knowledge Areas

### Learning & Productivity
- [[learning-note-deep-work]]
- [[idea-time-blocking]]
- [[decision-scheduling-system]]
- [[synthesis-productivity-system]]

### Technology & Programming
- [[awesome-python-resources]]
- [[learning-note-javascript]]
- [[comparison-frameworks]]

### Personal Development
- [[daily-journal-habit-tracking]]
- [[goal-2026-read-24-books]]

## How to Use This Network

1. **Browse the Graph** → Click graph view to see connections
2. **Search** → Use Ctrl+F to find topics
3. **Follow Links** → Click [[like-this]] to jump between frames
4. **Use as Reference** → Copy templates for your own KOS

## Federation

I've integrated these public knowledge sources:
- [[awesome-python]] — Curated Python resources
- [[awesome-javascript]] — JavaScript ecosystem
- [[learning-platform]] — General learning resources

## For Visitors

Found something useful? You can:
- Clone this repo
- Remix these frames for your own KOS
- Link to specific frames
- Improve and PR back (I credit contributions!)

## Latest Additions

- 2026-04-11: Python learning synthesis
- 2026-04-10: JavaScript framework comparison
- 2026-04-09: Stoicism & work stress decision

## Contact & Feedback

- Open an issue on GitHub
- Or reach out directly
- Always interested in new ideas!

---

*Last updated: 2026-04-11*  
*View the graph → Explore the network → Build your own*
```

### Push This to GitHub

```bash
git add index-frame.md
git commit -m "Add knowledge network index"
git push
```

### Share Your Network

Now you have a public URL:
```
https://github.com/[you]/kos/blob/main/index-frame.md
```

Share this link with:
- 🐦 Twitter: "Built my knowledge network with KOS"
- 💼 LinkedIn: "Sharing how I organize learning"
- 📧 Email: "Check out my knowledge base"
- 💬 Slack/Discord: Share in communities

---

## Step 4: Learn Multi-Channel Sharing (3 minutes)

### Create a Frame Designed for Sharing

Use the Frame Sharing Distribution template:

```yaml
---
kf-id: KF-SHARE-001-20260411
kf-template: frame-sharing-distribution
kf-status: active
kf-title: "My Favorite Learning Framework"
kf-tags: #learning #productivity #shareable
---

# Learning Framework: Spaced Repetition

## The Core Idea

Space your learning over time to maximize retention:
- Day 1: Learn new topic
- Day 3: Review (70% retention)
- Day 7: Review (85% retention)
- Day 30: Final review (95% retention)

## Why It Works

The brain forgets at a predictable rate. Reviewing just before you forget strengthens the memory.

## How to Use

1. Learn something
2. Review in 3 days (use calendar reminder)
3. Review in 7 days
4. Review in 30 days

## Where I'll Share This

- 🌐 **Blog**: Longer explanation with research links
- 🐦 **Twitter**: Quick visual summary
- 💼 **LinkedIn**: How this applies to professional learning
- 💬 **Slack/Discord**: Share in learning communities
- 📊 **GitHub**: The canonical version (this file)

## Versions for Each Platform

### Twitter Version (280 chars)
"Spaced repetition: Learn → Review after 3 days, 7 days, 30 days. Retention jumps from 40% → 95%. Works for anything. [[KOS]] #learning"

### Blog Version
[Expanded with neuroscience research, examples, tools]

### LinkedIn Version
[Tie to professional development and team learning]

## Remix & Share

Feel free to:
- Link to this frame
- Copy and improve it
- Share with others
- Credit the original

## Related Frames

- [[learning-science-research]]
- [[brain-retention-study]]
- [[tools-spaced-repetition]]
```

### The Magic

You created ONE frame. Now you can share it everywhere:
- Share the raw `.md` file
- Tweet the summary
- Blog about it (longer version)
- Share on LinkedIn (professional angle)
- Use in Slack (practical tip)

---

## Step 5: Set Up for Ongoing Knowledge Building (2 minutes)

### Daily Routine

1. **Morning** (2 min): Open KOS in Obsidian
2. **Learn** (throughout day): Read articles, books, conversations
3. **Capture** (5 min): Create 1-2 frames from what you learned
4. **Link** (2 min): Connect to related frames
5. **Push** (1 min): `git push` to GitHub
6. **Done!**: Your knowledge is captured, versioned, shareable

### Weekly Routine

- **Review**: Look at graph view, see patterns
- **Synthesize**: Create synthesis frames combining ideas
- **Share**: Pick 1-2 frames to share publicly
- **Learn from others**: Check out public KOS networks

### Monthly Routine

- **Assess**: How is your knowledge growing?
- **Organize**: Reorganize if needed
- **Contribute**: Help others improve their frames
- **Celebrate**: See how far you've come

---

## What You've Accomplished

✅ Beautiful Obsidian interface  
✅ Visual graph of your knowledge  
✅ Federated public knowledge sources  
✅ Shareable knowledge network  
✅ System for ongoing knowledge building  
✅ Multi-channel sharing strategy

---

## Advanced Topics (Learn Later)

- 🤖 **AI Integration**: Use with Claude, ChatGPT
- 📊 **Automation**: Auto-generate reports from frames
- 🔬 **Scientific Extension**: Temporal tracking, data lineage (v2.2)
- 🌐 **Federation**: Set up your own awesome list
- 🛠️ **Plugins**: Create custom templates and tools

---

## Guides for What's Next

### By Use Case

| Goal | Time | Guide |
|------|------|-------|
| Use with Claude/ChatGPT | 10 min | [AI Integration](guides/CLAUDE-INTEGRATION.md) |
| Share to multiple platforms | 15 min | [Sharing Guide](guides/SHARING-GUIDE.md) |
| Understand the architecture | 20 min | [Architecture Guide](docs/ARCHITECTURE.md) |
| Set up team collaboration | 30 min | [Team Setup](guides/TEAM-SETUP.md) |
| Teach others | 30 min | [Educational Guide](guides/EDUCATIONAL-USE.md) |

---

## You're Now a KOS Power User! 🚀

**What you can do:**
- ✅ Create knowledge frames
- ✅ Link and organize them
- ✅ Use a beautiful interface (Obsidian)
- ✅ Share publicly on GitHub
- ✅ Federate external knowledge
- ✅ Distribute to multiple platforms
- ✅ Build an ongoing practice

**What's next:**
- Keep building your knowledge network
- Share your learning publicly
- Help others improve their frames
- Watch your knowledge compound

---

## Key Insight

The true power of KOS isn't any single feature.

It's the **combination**:
- **Atomic** (individual frames)
- **Linked** (connected ideas)
- **Versioned** (tracking evolution)
- **Federated** (shared without control)
- **Tool-agnostic** (works everywhere)
- **Open** (remixable)

This combination creates knowledge that:
- Is yours (not locked in)
- Helps others
- Compounds over time
- Becomes more valuable as it spreads

**That's the vision. You're building it right now.** ✨

---

## Join the Community

- 🐛 **Found a bug?** → [Open an issue](https://github.com/[you]/kos/issues)
- 💡 **Have an idea?** → [Start a discussion](https://github.com/[you]/kos/discussions)
- 🤝 **Want to help?** → [See CONTRIBUTING.md](CONTRIBUTING.md)
- 🌐 **Building publicly?** → [Share your KOS URL](https://github.com/[you]/kos/discussions)

---

## Next Steps

1. **Celebrate** 🎉 (You just set up a complete knowledge system!)
2. **Start daily practice** (Create 1-2 frames daily)
3. **Share publicly** (Let others learn from your thinking)
4. **Explore advanced guides** (AI integration, federation, team setup)
5. **Build your knowledge network** (The fun begins!)

---

*You've completed the 30-minute setup. Now the real journey begins.*

*Build something amazing. Share it. Help others do the same.* 🚀

---

**Questions?** → GitHub issues  
**Feedback?** → GitHub discussions  
**Ready for more?** → Explore the [guides/](guides/) folder
