# KOS v2.0: Using KOS with Claude

**Purpose**: How to use Claude to enhance your KOS frames  
**Level**: Beginner to intermediate  
**Time**: 10-15 minutes to set up

---

## Overview: Claude + KOS Powers

### What Claude Can Do With Your Frames:

✅ **Improve your writing** - Make unclear ideas clear  
✅ **Extract key points** - Summarize long content  
✅ **Find connections** - Link to related frames  
✅ **Tag suggestions** - Recommend better tags  
✅ **Quality feedback** - Spot gaps or unclear sections  
✅ **Expand ideas** - Develop rough ideas further  
✅ **Check consistency** - Ensure aligned with rulebook  

### This Document Shows You:

1. How to use Claude in Claude.com
2. How to use Claude in Claude Code (advanced)
3. How to use Claude within Obsidian (when available)

---

## Method 1: Using Claude.com (Easiest)

### Step 1: Open Claude

Go to: https://claude.com

Sign in with your account (or create one)

### Step 2: Copy Your Frame

1. Open your KOS frame in Obsidian
2. Select all text: **Ctrl+A** (Windows) or **Cmd+A** (Mac)
3. Copy: **Ctrl+C** or **Cmd+C**

### Step 3: Paste into Claude

1. Go to Claude.com chat
2. Paste your frame: **Ctrl+V** or **Cmd+V**
3. Tell Claude what you want

### Example Prompts:

#### "Improve This Frame"
```
Here's my KOS knowledge frame. Can you:
1. Make the writing clearer and more concise
2. Suggest better tags based on content
3. Point out any gaps or unclear sections
4. Recommend related frames I should link to

[Paste your frame]
```

#### "Find Connections"
```
I'm adding this frame to my KOS vault. Based on the content, what other
knowledge areas should I mention or link to? What frames might relate to this?

[Paste your frame]
```

#### "Extract Key Points"
```
Summarize this frame in bullet points (5-7 bullets). Make each point
actionable and clear.

[Paste your frame]
```

#### "Tag Suggestions"
```
Based on this KOS frame content, suggest 5-10 tags in the format:
#domain#category#specific

[Paste your frame]
```

#### "Check Quality"
```
I have a rulebook for my KOS vault. Check if this frame meets these criteria:
- Clear title
- At least 4 relevant tags
- A section on "why this matters"
- Links to related ideas
- Actionable insights

[Paste your frame, then paste rulebook if you have one]
```

### Step 4: Copy Improvements Back

1. Read Claude's suggestions
2. Copy the revised content
3. Paste back into your Obsidian frame
4. Save in Obsidian

✅ **Your frame is now improved!**

---

## Method 2: Claude Code (For Automation)

### What is Claude Code?

Claude Code is a command-line tool that lets you automate KOS tasks.

**Note**: This is more advanced. If you're just starting, skip to "Next Steps" below.

### Install Claude Code:

```bash
# If you have Node.js installed:
npm install -g @anthropic-ai/claude-code

# If you have Python:
pip install anthropic-claude-code
```

### Use Claude Code to Process Frames:

Create a file `enhance-frames.py`:

```python
#!/usr/bin/env python3
"""
Enhance KOS frames using Claude
Usage: python enhance-frames.py /path/to/frame.md
"""

from pathlib import Path
from anthropic import Anthropic

client = Anthropic()

def read_frame(path):
    """Read a KOS frame"""
    return Path(path).read_text()

def enhance_frame(frame_content):
    """Ask Claude to enhance the frame"""
    
    response = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=2000,
        messages=[{
            "role": "user",
            "content": f"""You are a KOS (Knowledge Operating System) assistant.

Review this knowledge frame and provide:
1. Improvement suggestions for clarity
2. Suggested tags (format: #domain#category#specific)
3. Related topics to mention
4. Missing sections or gaps
5. Quality score (1-10)

Frame:
{frame_content}

Return as structured feedback."""
        }]
    )
    
    return response.content[0].text

def main():
    import sys
    if len(sys.argv) < 2:
        print("Usage: python enhance-frames.py <frame-path>")
        return
    
    frame_path = sys.argv[1]
    frame = read_frame(frame_path)
    
    print(f"Enhancing: {frame_path}\n")
    print("=" * 50)
    
    feedback = enhance_frame(frame)
    print(feedback)
    
    print("=" * 50)
    print("\n✅ Feedback complete!")
    print("Copy suggestions back into your Obsidian frame.")

if __name__ == "__main__":
    main()
```

### Run It:

```bash
python enhance-frames.py 20_Frames/My-Frame.md
```

Claude will analyze your frame and provide suggestions!

---

## Method 3: Using Claude in Obsidian (Future)

**Coming Soon**: Official Obsidian plugin for Claude integration

For now, use Methods 1 or 2 above.

---

## Workflow Example: Complete Process

### Scenario: You've created a new frame, want to polish it

**Step 1**: Create frame in Obsidian
```markdown
---
kf-id: "KF-LEARN03-202604110900"
kf-title: "Learning from Grok's Architecture"
kf-created: "2026-04-11"
kf-status: "draft"
kf-tags: ["#technology"]
---

# Learning from Grok

Grok is an interesting AI tool from X. It has real-time knowledge which is cool.
I should learn more about how it works. The personality is interesting too.
```

**Step 2**: Copy to Claude and ask for improvement
```
Here's my KOS learning frame (draft). Help me:
1. Improve writing clarity
2. Suggest better tags
3. Recommend structure
4. Point out gaps

[Frame pasted]
```

**Step 3**: Claude suggests:
```
Suggestions:
- Add "Key Takeaways" section
- More specific about Grok's architecture
- Tags: #technology#AI#grok, #technology#architecture
- Link to related learning frame
```

**Step 4**: Update your frame
```markdown
---
kf-id: "KF-LEARN03-202604110900"
kf-title: "Learning: Grok's Real-Time AI Architecture"
kf-created: "2026-04-11"
kf-status: "draft"
kf-tags: ["#technology#AI#grok", "#technology#architecture"]
---

# Learning: Grok's Architecture

## Overview

Grok is an AI tool from X that differentiates itself through real-time knowledge
access and distinctive personality. Understanding its architecture provides insights
into modern AI system design.

## Key Differentiators

- Real-time information access (unlike most LLMs with fixed training data)
- Personality-driven responses (sarcasm, engagement)
- Integration with X platform data

## Architecture Insights

[Detailed explanation]

## Key Takeaways

- Real-time data > static training
- Personality matters for user experience
- Integration platforms enhance capabilities

## Related Learning

- [[Learning: Claude Architecture]]
- [[Learning: ChatGPT Design]]

---
```

**Step 5**: Save in Obsidian

✅ **Frame is now polished and ready!**

---

## Claude Prompts for Different Frame Types

### For Idea Capture Frames:
```
This is an idea I want to develop. Help me:
1. Clarify the core concept
2. Suggest how it could be applied
3. Identify potential challenges
4. Recommend related areas to explore

[Frame content]
```

### For Learning Notes:
```
I'm capturing learning from a source. Review for:
1. Clarity of key concepts
2. Practical applications explained well
3. Connections to related ideas
4. Actionable takeaways

[Frame content]
```

### For Process Documentation:
```
I've documented a process. Check for:
1. Clear step-by-step instructions
2. Decision points explained
3. Troubleshooting section helpful
4. Tools/resources listed

[Frame content]
```

### For Person Profiles:
```
I'm creating a profile of someone I work with. Review for:
1. Respectfulness and accuracy
2. Useful expertise summary
3. Relationship context clear
4. Appropriate detail level (not too personal)

[Frame content]
```

---

## Compounding Effect with Claude

**Important**: In v2.0, Claude can do "compounding effect" automatically.

### What It Means:

When you add a new frame, Claude can:
1. Find 10-15 related existing frames
2. Suggest updates to those frames
3. Identify contradictions to resolve
4. Strengthen your knowledge network

### To Use (Future v2.0 Feature):

```
@claude, apply the KOS compounding effect to this frame.
Find related frames and suggest how each should be updated
to incorporate this new knowledge.

[Frame content]
```

For now, you can manually:
1. Ask Claude to suggest related frames
2. Review each one
3. Update with references to your new frame

---

## Best Practices: Claude + KOS

### 1. Be Specific in Your Requests
❌ "Improve this"  
✅ "Make the writing clearer and suggest tags"

### 2. Paste Full Frame Frontmatter
Include metadata so Claude understands context:
```
---
kf-id: "KF-IDEA01-..."
kf-tags: ["#domain#category"]
---
[Content]
```

### 3. Review Claude's Suggestions
Claude is helpful but might:
- Suggest tags that don't fit your system
- Miss your vault's unique conventions
- Not understand your rulebook

Always review and adapt!

### 4. Keep Your Voice
Don't let Claude change your writing style too much. You want frames that sound like YOU, not generic Claude.

### 5. Don't Over-Process
Not every frame needs Claude review:
- Quick idea captures: maybe not
- Important frames: definitely yes
- Ones you'll share: absolutely

---

## Integrating with Obsidian Workflow

### Current Workflow (Today):

```
1. Write in Obsidian
2. Copy to Claude.com
3. Get suggestions
4. Manually update in Obsidian
5. Save
```

### Future Workflow (v2.1+):

```
1. Write in Obsidian
2. Click "Enhance with Claude" button
3. AI suggestions appear
4. Accept/reject each suggestion
5. Auto-save

(Or: /enhance command in chat mode)
```

For now, use the copy-paste workflow above!

---

## Troubleshooting

### "Claude's suggestion doesn't fit my vault"
**Solution**: Adapt it to match your style and conventions

### "Suggestions are too generic"
**Solution**: Be more specific in your prompt. Include your rulebook or vault details.

### "It's taking too long"
**Solution**: 
- For quick frames: use Method 1 (Claude.com)
- For bulk processing: use Method 2 (Claude Code)

### "The tags Claude suggests don't match mine"
**Solution**: Include your tag hierarchy in the prompt:
```
My vault uses tags like: #domain#category#specific
Examples: #technology#AI#compounding

Based on that format, suggest tags for this frame...
```

---

## What's Coming in v2.0+

### Planned Claude Integration Features:

- [ ] Obsidian button: "Enhance with Claude"
- [ ] Automatic compounding effect runner
- [ ] Batch frame improvement
- [ ] Rulebook validation checking
- [ ] Tag suggestion modal
- [ ] Related frame discovery
- [ ] Contradiction detection
- [ ] Quality scoring system

---

## Next Steps

### Right Now:
1. ✅ Open Claude.com
2. ✅ Copy one of your frames
3. ✅ Ask Claude to "improve this KOS frame"
4. ✅ Review suggestions
5. ✅ Update your Obsidian frame

### This Week:
- Process several frames with Claude
- Refine your tag system based on Claude's suggestions
- Experiment with different prompts

### Next:
- Learn about "Compounding Effect" (automatic multi-frame updates)
- Explore advanced Claude features (see other guides)

---

**Status**: Ready to enhance your KOS frames!  
**Next**: Publish to GitHub and share with others

See: `GITHUB-SETUP-GUIDE.md`
