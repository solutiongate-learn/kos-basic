# KOS + AI: Context Management Guide

**How to use KOS as your AI's personal knowledge operating system**

---

## Core Concept

Instead of asking AI the same questions repeatedly, give it **full context** of your knowledge base.

**Result**: 
- ✅ AI remembers everything (no amnesia)
- ✅ AI reduces hallucinations (grounded in your facts)
- ✅ AI executes smarter (sees connections you don't)

---

## The Three Layers

### Layer 1: Raw Sources (`sources/`)
Store original inputs:
```
sources/
├── articles/           (web clips, PDFs)
├── videos/            (transcripts, notes)
├── meetings/          (recordings, notes)
└── research/          (papers, data)
```

### Layer 2: Processed Wiki (`docs/` or `wiki/`)
AI-generated summaries and connections:
```
wiki/
├── concepts/          (synthesized ideas)
├── decisions/         (linked to sources)
├── summaries/         (AI-condensed knowledge)
└── index.md          (connection map)
```

### Layer 3: AI Instructions (`claude.md`)
Core rules for your AI agent:
```yaml
---
kf-id: KOS-AGENTS-MAIN
kf-template: ai-instructions
kf-role: "Personal knowledge assistant"
---

# KOS Agent Instructions

## Your Role
You are [description of what you do]

## Your Knowledge Base
Location: This folder structure
Context: Read frames from `wiki/` for current knowledge
Sources: Verify claims against `sources/`

## Your Rules
1. [Rule 1]
2. [Rule 2]
...

## Your Tasks
When asked to [task], follow [process]
```

---

## Implementation: 3-Folder Structure

### Setup (15 minutes)

```bash
mkdir -p kos/{sources,wiki,agents}
cd kos

# Create agent instructions
cat > claude.md << 'EOF'
# KOS Agent Instructions

## Your Context
You have full access to this vault structure:
- sources/ = raw inputs (articles, transcripts, data)
- wiki/ = processed knowledge (synthesized, connected)
- agents/ = your own instructions and logs

## Your Capabilities
1. Read any file in this vault
2. Generate summaries linking sources → wiki
3. Update wiki pages with new insights
4. Find and fill knowledge gaps
5. Detect contradictions between sources

## Your Process
When given a task:
1. Search vault for relevant sources
2. Read and synthesize
3. Update wiki pages with findings
4. Report what you learned and created
EOF
```

### Layer 1: Sources Folder

Store anything you want AI to know:

```
sources/
├── articles/
│   ├── deep-work-cal-newport.md
│   ├── attention-residue-research.pdf
│   └── ...
├── transcripts/
│   ├── podcast-episode-123.md
│   ├── meeting-2026-04-11.md
│   └── ...
└── data/
    ├── company-metrics-q2.csv
    └── research-results.json
```

**How to add**:
- Copy articles → Markdown files
- Transcribe videos/meetings → Markdown
- Export CSVs/JSONs → Add to sources

### Layer 2: Wiki Folder

AI-processed knowledge:

```
wiki/
├── index.md                    (connection map)
├── concepts/
│   ├── deep-work.md           (synthesized from sources)
│   ├── attention.md
│   └── ...
├── decisions/
│   ├── implement-deep-work.md  (links to sources)
│   └── ...
└── summaries/
    ├── weekly-digest.md        (auto-generated)
    └── monthly-report.md
```

### Layer 3: Agent Instructions (`claude.md`)

Your personal rulebook for AI:

```markdown
# [Your Name]'s KOS Agent

## Identity
[Who I am, what I do]

## Knowledge Base Location
This vault: `sources/` + `wiki/`

## Default Behaviors
1. When you see a new source → summarize to wiki/
2. When you find a connection → update index.md
3. When you detect a gap → note it for research
4. When you find a contradiction → flag it

## My Custom Tasks
[Your specific workflows]

## Constraints
[What I shouldn't do]

## Success Metrics
[How you measure my effectiveness]
```

---

## Real-World Example

### Scenario: Video Editor with KOS Agent

**Setup**:
```
kos/
├── sources/
│   └── videos/
│       ├── episode-001-transcript.md
│       ├── episode-002-transcript.md
│       └── broll-inventory.csv
├── wiki/
│   ├── video-library-index.md
│   ├── topics/
│   │   ├── "interview-clips.md
│   │   └── "environmental-broll.md
│   └── scripts/
│       ├── episode-003-script.md
│       └── ...
└── claude.md  (Instructions: "Extract scenes, find B-roll, match tonality")
```

**Workflow**:
1. Editor uploads new episode transcript to `sources/videos/`
2. Tells AI: "Process new episode"
3. AI reads transcript, updates wiki with:
   - Scene summaries (linked to timecodes)
   - Required B-roll (with tags)
   - Tonality analysis (vs past episodes)
4. Editor searches wiki for "doctor talking about climate"
5. AI returns relevant clips + timecodes from vault
6. Editor drags clips directly to timeline

**Result**: AI remembers all past content, tonality, and style. No hallucinations.

---

## AI Context Management

### How to Share Full Context

**Method 1: Quick Paste (5-10 frames)**
```
You're my KOS agent. Here's my current vault:

[copy-paste relevant frames]

Now when I ask [question], use this context.
```

**Method 2: Full Vault (Using Claude/ChatGPT)**
```
I have a knowledge vault. Let me paste the index:

[paste index.md]

Then when I ask questions, I'll paste specific frames.
```

**Method 3: Structured Prompts**
```
You have access to my KOS vault in this structure:

sources/ = [list what's here]
wiki/ = [list what's here]

When I ask [task], read [these folders] and [output format].
```

---

## The Compounding Effect

Once you have the structure, value compounds:

**Week 1**: 
- Sources: 5 articles
- Wiki: 3 summary pages
- AI: Can answer basic questions

**Week 4**:
- Sources: 20 articles + transcripts
- Wiki: 15 summary pages + connections
- AI: Can see patterns, suggest gaps, auto-update pages

**Month 3**:
- Sources: 50+ items
- Wiki: 30+ pages, fully connected
- AI: Proactively updates, finds contradictions, generates insights

---

## Anti-Hallucination Strategy

### Without KOS Context
```
User: "What was the key finding from the research?"
AI: "Based on my training, the key finding was..."
Problem: AI might guess, hallucinate, or use outdated info
```

### With KOS Context
```
User: "What was the key finding from the research?"
AI: [reads sources/research/study-001.md]
AI: "According to your vault, the key finding was... (from source: [link])"
Benefit: Grounded in YOUR facts, verifiable, current
```

---

## Quick Start: Your First Agent

**Step 1: Create claude.md**
```markdown
---
kf-id: KOS-AGENT-PERSONAL
kf-template: ai-instructions
kf-role: "Personal research assistant"
---

# My KOS Agent

## What I Do
Help me synthesize knowledge from sources into actionable insights

## My Knowledge Base
- sources/ = Raw research (articles, papers, transcripts)
- wiki/ = Synthesized knowledge (concepts, connections)

## My Default Process
1. When given a topic → search sources/
2. Read and synthesize → create/update wiki pages
3. Report findings → note contradictions
4. Suggest next research → identify gaps

## My Output Format
Markdown frames with citations to sources/
```

**Step 2: Add Sources**
```bash
cp my-article.pdf sources/articles/
mkdir -p sources/transcripts/
# Add transcript of video
```

**Step 3: Use AI**
```
I've created a KOS vault with the structure above.
Here's my claude.md [paste it]
Here are my sources [paste a summary]

Now, synthesize these sources into wiki/concepts/
```

---

## Advanced: Scheduled Updates

Have AI automatically process new sources:

```yaml
# Scheduled task (v2.2+)
- Daily: Process new articles → update wiki summaries
- Weekly: Generate connections map
- Monthly: Identify knowledge gaps
```

---

## Next Steps

1. **Create 3-folder structure** (sources/, wiki/, agents/)
2. **Write claude.md** (your agent instructions)
3. **Add 3-5 sources** (articles, transcripts, etc.)
4. **Ask AI to process them** (generate wiki summaries)
5. **Ask AI questions** (using your vault as context)

---

## Tools & Integration

**Works with**:
- Claude (best for context awareness)
- ChatGPT (paste vault structure)
- Gemini (multimodal sources)
- Ollama (private, local)

**Future (v2.2+)**:
- Pinecone vector database (for large vaults)
- Automated ingestion pipelines
- Multi-agent systems (specialized agents)

---

*This strategy prevents AI amnesia and grounds reasoning in YOUR knowledge.*

*Your vault becomes your AI's personal memory system.*

See [CLAUDE-INTEGRATION-GUIDE.md](CLAUDE-INTEGRATION-GUIDE.md) for more.
