# KOS: Comprehensive FAQ

## Table of Contents

1. [Getting Started](#getting-started)
2. [Tools & Setup](#tools--setup)
3. [Using with AI](#using-with-ai)
4. [Templates & Structure](#templates--structure)
5. [Sharing & Collaboration](#sharing--collaboration)
6. [Technical Questions](#technical-questions)
7. [Privacy & Security](#privacy--security)
8. [Troubleshooting](#troubleshooting)
9. [Roadmap & Future](#roadmap--future)

---

## Getting Started

### Q: What exactly is a Knowledge Frame?

**A**: A Knowledge Frame is a single atomic unit of knowledge with:
- **Metadata** (YAML header): Structured information about the frame
- **Content** (Markdown body): Your knowledge written naturally

Think: "Every insight deserves its own file so it can be linked, shared, and improved."

Example:
```yaml
---
kf-id: KF-LEARN-001
kf-template: learning-note
kf-tags: #productivity #focus
---

# What I Learned About Deep Work
...
```

### Q: How is this different from my current note-taking app?

**A**: 

| Aspect | KOS | Apple Notes | OneNote | Obsidian |
|--------|-----|-----------|---------|----------|
| Open Format | ✅ Markdown | ❌ Proprietary | ❌ Proprietary | ✅ Markdown |
| Shareable | ✅ Easily | ❌ Limited | ⚠️ OneDrive-locked | ⚠️ Obsidian-locked |
| Versioned | ✅ With Git | ❌ No | ⚠️ Basic | ⚠️ If self-hosted |
| Linked | ✅ Designed for it | ⚠️ Weak | ⚠️ Basic | ✅ Yes |
| AI-Compatible | ✅ Plain text | ❌ Proprietary | ❌ Proprietary | ✅ Yes |
| Private | ✅ Your computer | ⚠️ Synced to cloud | ⚠️ Synced to cloud | ✅ Your computer |

**Key difference**: KOS treats knowledge as **shareable, linkable, versionable units** that work everywhere.

### Q: Do I need technical skills to use KOS?

**A**: No, but it helps.

**If you know Markdown**:
- Copy a template
- Fill it in
- You're done

**If you don't know Markdown**:
- Use Obsidian (friendly editor)
- Or [learn Markdown in 10 minutes](https://www.markdownguide.org/getting-started/)
- It's very simple (just `#` for headings, `**bold**` for bold)

### Q: Can I use KOS for personal knowledge or just team?

**A**: Both! KOS works for:
- **Personal learning** (capture what you learn)
- **Professional knowledge** (team processes, decisions)
- **Research** (experiments, findings, data lineage)
- **Education** (course materials, student collaboration)
- **Community** (shared awesome lists, public knowledge)

---

## Tools & Setup

### Q: Do I need to use Obsidian?

**A**: No. Obsidian is recommended for beginners because it's beautiful and easy, but KOS works with:

- ✅ **VS Code** (minimal, developer-friendly)
- ✅ **Sublime Text** (fast, powerful)
- ✅ **iA Writer** (beautiful, distraction-free)
- ✅ **Vim/Nano** (terminal-based)
- ✅ **GitHub Web UI** (edit directly in browser)
- ✅ **Any Markdown editor** (future-proof)

The key: Files are plain Markdown, so any editor works.

### Q: I use Notion/Roam/Logseq. Can I use KOS instead?

**A**: Kind of. Two approaches:

**Approach 1: Export and Migrate**
- Export your notes from those tools (usually Markdown possible)
- Add KOS metadata (YAML header)
- Push to GitHub
- Done!

**Approach 2: Use Both**
- Keep using your favorite tool
- When you want to share/version/link: Create KOS frame
- Best of both worlds

Note: These tools lock you in with proprietary formats. KOS is designed to avoid that forever.

### Q: Is there a mobile app for KOS?

**A**: Not yet, but:
- ✅ Use GitHub web interface (mobile-friendly)
- ✅ Use iCloud Drive + any Markdown editor
- ✅ Edit on desktop, view on mobile (with syncing)
- 🚀 Mobile app planned for v2.3+

### Q: Can I use KOS offline?

**A**: Yes! KOS is 100% local-first.
- All files on your computer
- Works completely offline
- Sync to GitHub when online
- No internet required to use KOS

---

## Using with AI

### Q: Can I really use this with Claude/ChatGPT/Gemini?

**A**: Yes! See [AI Integration Guide](CLAUDE-INTEGRATION-GUIDE.md) for details, but basically:

**How it works**:
1. Copy a KOS frame into your AI chat
2. Ask the AI to improve it
3. The AI understands the metadata
4. Get better suggestions (formatted response)

**Example**:
```
Me: Here's a learning note [paste frame]. Make it more structured.
Claude: [Improves with better sections, formatting]
Me: [Copy improved version back to file]
```

This is harder with Notion/OneNote (proprietary format doesn't work well with AI).

### Q: Which AI tool is "best" for KOS?

**A**: They're all good for different reasons:

- **Claude**: Best at understanding context, writing, and structure
- **ChatGPT**: Great for brainstorming, most accessible
- **Gemini**: Good for multimodal (text + images), Google integration
- **Grok**: Real-time info, good for current events learning
- **Ollama**: Local/private, no data shared with anyone

See [Multiple AIs Guide](guides/MULTIPLE-AIS.md) to use them together.

---

## Templates & Structure

### Q: Can I create my own templates?

**A**: Absolutely. Two levels:

**Level 1: Customize existing template**
- Copy KF-LearningNote.md
- Change the structure to what you like
- Save as KF-LearningNote-CUSTOM.md
- Use for your notes

**Level 2: Create entirely new template**
- Create new structure
- Add your custom YAML fields
- Document it (put in templates/ folder)
- Share with others

### Q: What should `kf-id` be?

**A**: A unique identifier for your frame. Format:

```
kf-id: KF-[TYPE]-[SEQUENTIAL]-[DATE]
```

Examples:
- `KF-LEARN-001-20260411` (Learning Note #1 on April 11)
- `KF-DECISION-042-20260411` (Decision #42 on April 11)
- `KF-PROJ-MYPROJECT-01-20260411` (Project-specific)

**Key**: Make it unique so you can find/reference it.

### Q: Do I need to fill out all YAML fields?

**A**: No. Minimum required:
```yaml
---
kf-id: KF-LEARN-001-20260411
kf-template: learning-note
kf-status: active
---
```

Everything else is optional. Add fields that matter to you.

### Q: Can I link between frames?

**A**: Yes! Two ways:

**Markdown links** (works everywhere):
```markdown
See [[my-other-frame]] for more details
Or: [Click here](./my-other-frame.md)
```

**Obsidian wikilinks** (prettier in Obsidian):
```markdown
Check out [[my-other-frame]]
```

Both work. Wikilinks are easier if you use Obsidian.

---

## Sharing & Collaboration

### Q: How do I share a frame?

**A**: Multiple ways:

**Share via GitHub**:
- Link to raw file: `https://github.com/[you]/kos/blob/main/my-frame.md`
- Send in email/Slack
- Others can clone your repo

**Share on social media**:
- Copy the content (Markdown)
- Paste to Twitter/LinkedIn
- Share GitHub link

**Share with specific people**:
- Email the `.md` file
- They can open in any editor
- They can copy it to their KOS

### Q: Can multiple people edit the same frame?

**A**: Yes, with collaboration:

**Simple way**: Take turns
- Person A updates
- Pushes to GitHub
- Person B pulls
- Person B updates
- Person B pushes
- No conflicts

**Better way**: Branches
```bash
git checkout -b person-b-edits
# Make changes
git commit
git push origin person-b-edits
# Create pull request
# Person A reviews and merges
```

**Team way**: Use [TEAM-SETUP-GUIDE](TEAM-SETUP-GUIDE.md) for governance.

### Q: Is my knowledge really private?

**A**: It depends on your setup:

**Most private**: 
- Files on your computer
- GitHub repo set to **Private**
- Only invited collaborators can see

**Less private**:
- GitHub repo set to **Public**
- Anyone can find and read

**Least private**:
- Share links widely
- Post on social media
- Publish on blog

**Your choice**. KOS doesn't force anything public.

---

## Technical Questions

### Q: Why Markdown?

**A**: Because Markdown:
- **Works anywhere** (every device, every tool)
- **Lasts forever** (works in 2040)
- **Is human-readable** (can read the raw file and understand)
- **Has no vendor lock-in** (not controlled by anyone)
- **Plays well with AI** (plain text, easy to parse)

Proprietary formats lock you in (Notion, OneNote, Roam). 20 years from now, those apps might not exist. Markdown will.

### Q: How does federation work?

**A**: Federation means sharing knowledge across separate repos:

```
Your Repo               Friend's Repo
├─ your-frames          ├─ their-frames
├─ federation/          └─ federation/
│  └─ awesome-python/       └─ awesome-python/
```

You both have the same `awesome-python` repo cloned. You can:
- Cite the same sources
- Build on shared knowledge
- Create synthesis frames combining both

See [Federation Guide](docs/FEDERATION.md).

### Q: Can I automate creating frames?

**A**: Yes, v2.2+ will have:
- Event log → Frame converter
- CSV → Frame converter
- API to create frames programmatically

For now, you create manually.

### Q: What about versioning? How does it work?

**A**: Git tracks everything:

```bash
git log --oneline my-frame.md
# Shows every change ever made to that frame
# You can revert to any version
```

See the history in GitHub UI or with:
```bash
git blame my-frame.md
# See who changed what when
```

---

## Privacy & Security

### Q: Is my data safe on GitHub?

**A**: If your repo is **Private**:
- ✅ Only you and invited people can access
- ✅ GitHub doesn't read your files
- ✅ Data encrypted in transit
- ✅ You own it completely

**Note**: GitHub is owned by Microsoft. If that concerns you:
- Host your own Git server (Gitea, GitLab self-hosted)
- Or use GitLab.com (different company)

### Q: What if I want zero cloud storage?

**A**: No problem. KOS doesn't require GitHub:

**Approach 1: Local only**
- Keep repo on your computer
- Never push anywhere
- 100% private

**Approach 2: Sync to cloud (encrypted)**
- Sync folder via iCloud/OneDrive
- Encrypt the folder
- Get backup without exposing to GitHub

**Approach 3: Self-hosted Git**
- Run Gitea on your own server
- Complete control
- No external dependencies

### Q: Can I delete a frame after sharing?

**A**: Yes, but with caveats:

**If shared with links**: Deletion breaks links

**If in public repo**: Others may have cloned it (copies persist)

**Best practice**: Archive instead of delete
- Change `kf-status: archived`
- Leave note explaining why
- Others can still reference it

### Q: What about copyright of shared knowledge?

**A**: KOS uses CC-BY-SA 4.0 license by default:
- ✅ Others can use your frames
- ✅ They must credit you
- ✅ Modifications must be shared
- ✅ You still own it

You can change license per repo if you want (MIT, Apache, proprietary, etc).

---

## Troubleshooting

### Q: My frames aren't linking in Obsidian

**A**: Check:
1. **Spelling**: `[[my-frame]]` must match exactly
2. **File location**: Frame must be in same folder (or use path)
3. **Correct syntax**: Double brackets `[[like-this]]`

If still broken:
- Restart Obsidian
- Settings → Community Plugins → Check if Link plugin is on

### Q: GitHub shows merge conflicts

**A**: When two people edit same frame simultaneously:

```bash
# You see conflict markers like:
<<<<<<< HEAD
Person A's version
=======
Person B's version
>>>>>>> branch
```

**Solution**:
1. Decide which version to keep
2. Delete the conflict markers
3. Keep the version you want
4. Commit and push

Or use: `git merge --theirs` (keep their changes) or `--ours` (keep yours).

### Q: I accidentally deleted a frame

**A**: Git has it in history!

```bash
# See deleted files
git log --diff-filter=D --summary | grep delete

# Restore it
git checkout [commit-hash]~ -- path/to/file.md
```

Or just:
```bash
git reflog
# Find the point before deletion
git reset --hard [commit-hash]
```

### Q: My Obsidian graph is too messy

**A**: 

**Solution 1**: Use folder structure
- Put related frames in folders
- Graph groups them better

**Solution 2**: Filter by tag
- Click tag in graph view
- See only frames with that tag

**Solution 3**: Archive old frames
- Change `kf-status: archived`
- They hide from graph in Obsidian settings

### Q: How do I back up my frames?

**A**: You have multiple backups already:

1. **Git history** (GitHub has all versions)
2. **Your computer** (original files)
3. **Automated backups** (computer OS backups)

Plus:
```bash
# Manual backup
cp -r kos-folder ~/Backups/kos-backup-$(date +%Y%m%d)

# Or use git
git clone https://github.com/[you]/kos.git kos-backup
```

---

## Roadmap & Future

### Q: What's coming in v2.2?

**A**: Scientific research tools:
- Temporal tracking (timestamps, event logs)
- Data lineage (trace findings → data → experiment)
- Scientific templates (experiments, analysis, findings)
- Multi-lab collaboration
- Reproducibility support

See [KOS-v2.2-SCIENTIFIC-EXTENSION.md](science/KOS-v2.2-SCIENTIFIC-EXTENSION.md).

### Q: When is v2.2 coming?

**A**: Q2 2026 (targeting May/June)

### Q: Can I contribute?

**A**: Yes! See [CONTRIBUTING.md](CONTRIBUTING.md)

Ideas for contributions:
- Domain-specific templates (law, medicine, design, etc.)
- Conversion tools (CSV → frames, logs → frames)
- Plugins (VS Code, Obsidian)
- Documentation improvements
- Real-world examples

### Q: Will KOS always be free?

**A**: Yes. The core is open-source and free forever (CC-BY-SA 4.0).

Optional services might come later:
- Hosted version (you don't manage GitHub)
- Plugins/extensions (premium)
- Consulting (help set up for your org)

But the core? Always free and open.

### Q: Can you add feature X?

**A**: Maybe! Check:
1. Does it exist in [CONTRIBUTING.md](CONTRIBUTING.md)?
2. Open an issue and describe it
3. We'll discuss approach
4. Could be you implements it! (We credit contributions)

### Q: What if GitHub disappears?

**A**: Your data is safe:

1. **You have local copy** (on your computer)
2. **You can migrate to GitLab** (same Git format)
3. **You can self-host** (run your own Git server)
4. **Markdown works everywhere** (format is universal)

KOS is designed to never lock you in.

---

## Still Have Questions?

- 💬 **[GitHub Discussions](../../discussions)** — Ask the community
- 🐛 **[GitHub Issues](../../issues)** — Report problems
- 📖 **[Full Documentation](../)** — Browse guides
- 💡 **[Examples](examples/)** — See real KOS in action

---

*Last updated: April 11, 2026*  
*KOS Version: 2.1.0*  
*Found an issue?* [Let us know](../../issues)
