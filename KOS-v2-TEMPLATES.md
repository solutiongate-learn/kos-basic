# KOS v2.0: General-Purpose Template Library

**Status**: Ready to use in Obsidian  
**Templates**: 10 additional general-purpose frames  
**Content**: All original, copyright-free examples  
**License**: CC0 (public domain) - modify freely

---

## How to Use These Templates

1. **Copy the template text** below
2. **Create new file in Obsidian**: `20_Frames/`
3. **Paste the template**
4. **Replace "Example" with your content**
5. **Add your own tags and details**
6. **Publish when ready**

All templates follow KOS v2.0 standard:
- Frontmatter with metadata
- Structured content sections
- Built-in for Claude processing
- Ready for compounding effect

---

## Template 1: Idea Capture

**Best for**: Quick ideas, concepts, inspiration  
**When to use**: Brainstorming, "aha moments", interesting thoughts

```markdown
---
kf-id: "KF-IDEA01-[TIMESTAMP]"
kf-title: "[Idea Title]"
kf-created: "[TODAY'S DATE]"
kf-status: "draft"
kf-type: "idea-capture"
kf-tags: ["#[domain]#[category]#idea"]
kf-summary: "[One sentence: what is this idea?]"
---

# [Idea Title]

## The Core Idea

[1-2 sentences describing the essence of the idea]

## Why It Matters

[Why is this idea interesting or important?]

## Possible Applications

- [Application 1]
- [Application 2]
- [Application 3]

## Related Concepts

[Link to existing KOS frames, if any]

## Follow-up Questions

- What would make this idea stronger?
- Who should know about this?
- What's the next step?

## Status

- [ ] Raw idea (just captured)
- [ ] Fleshed out (ready to share)
- [ ] Developed (detailed plan)

---

*Created: [DATE] | Status: Draft | Next Review: [DATE]*
```

**Example Usage**:
```markdown
---
kf-id: "KF-IDEA01-202604110930"
kf-title: "Knowledge Compounding Effect"
kf-created: "2026-04-11"
kf-status: "draft"
kf-tags: ["#technology#AI#compounding"]
kf-summary: "What if adding one knowledge frame automatically updated 15 related frames?"
---

# Knowledge Compounding Effect

## The Core Idea

Adding new information shouldn't just create one new item—it should amplify and strengthen 
all related knowledge by forcing you to reconcile contradictions and clarify relationships.

## Why It Matters

Knowledge silos create isolated information. Compounding creates networks of strengthened knowledge.

## Possible Applications

- Research databases that strengthen when you add papers
- Personal knowledge bases that grow exponentially
- Team documentation that self-improves

## Related Concepts

- [[knowledge-graphs|Knowledge Graphs]]
- [[AI-memory|AI Super Memory]]

## Follow-up Questions

- How to detect "related" frames accurately?
- What's the computational cost?
- How to prevent false relationships?

---
```

---

## Template 2: Conversation Log

**Best for**: Important discussions, interviews, meetings  
**When to use**: Capture valuable conversations for future reference

```markdown
---
kf-id: "KF-CONV02-[TIMESTAMP]"
kf-title: "[Conversation with [Person/Group]]"
kf-created: "[DATE]"
kf-status: "draft"
kf-type: "conversation-log"
kf-tags: ["#[domain]#conversation#[topic]"]
kf-participants: ["[Person 1]", "[Person 2]"]
kf-duration: "[Length of conversation]"
---

# Conversation: [Title]

## Context

**Date**: [Date]  
**Participants**: [Names]  
**Topic**: [Main subject]  
**Duration**: [Length]  

## Key Insights

### Insight 1: [Topic]
[What was discussed and why it matters]

### Insight 2: [Topic]
[What was discussed and why it matters]

### Insight 3: [Topic]
[What was discussed and why it matters]

## Valuable Quotes

> "[Quote 1]" — [Person]

> "[Quote 2]" — [Person]

## Action Items

- [ ] [Action] - Owner: [Person] - Due: [Date]
- [ ] [Action] - Owner: [Person] - Due: [Date]

## Follow-up Questions

- [Question for future conversation]
- [Information needed]
- [Next steps to clarify]

## Connections

[Links to related frames, people, or topics]

---

*Captured: [DATE] | Participants: [N] | Follow-up: [DATE]*
```

**Example Usage**:
```markdown
---
kf-id: "KF-CONV02-202604110945"
kf-title: "Conversation with Alex about Knowledge Systems"
kf-created: "2026-04-11"
kf-participants: ["Sudhanshu", "Alex"]
kf-tags: ["#technology#systems#design"]
---

# Conversation: Knowledge Systems Architecture

## Context

**Date**: April 11, 2026  
**Participants**: Sudhanshu, Alex  
**Topic**: KOS v2.0 architecture and tool-agnostic approach  
**Duration**: 45 minutes

## Key Insights

### Insight 1: Tool-Agnosticism is Strategic
The key isn't building the best Claude tool—it's defining the knowledge standard 
that ANY AI can use. This positions KOS as infrastructure, not a tool.

### Insight 2: Documentation is Critical
Each version must include clear "how to use with [Tool]" guides. Users shouldn't 
need to be developers to understand their options.

## Valuable Quotes

> "You're not building a tool, you're defining a protocol" — Alex

---
```

---

## Template 3: Learning Note

**Best for**: Books, courses, talks, tutorials  
**When to use**: Capture learning and insights from educational sources

```markdown
---
kf-id: "KF-LEARN03-[TIMESTAMP]"
kf-title: "[Learning from: [Source Name]]"
kf-created: "[DATE]"
kf-type: "learning-note"
kf-source: "[Book/Course/Talk title]"
kf-source-author: "[Author/Creator]"
kf-tags: ["#[domain]#learning#[topic]"]
---

# Learning: [Source Title]

## Source Information

**Title**: [Full title]  
**Author/Creator**: [Name]  
**Type**: [Book/Video/Course/Talk]  
**Date**: [When created]  
**Time Spent**: [Hours spent learning]  

## Key Concepts

### Concept 1: [Title]
[What it means and why it matters]

### Concept 2: [Title]
[What it means and why it matters]

### Concept 3: [Title]
[What it means and why it matters]

## How I Can Apply This

**Immediately**: [What can I use right now?]

**This Month**: [What will I try soon?]

**Long Term**: [How might this change my thinking?]

## Key Takeaway

[One sentence: the most important thing you learned]

## Questions This Raised

- [Question 1]
- [Question 2]
- [Question 3]

## Rating & Recommendation

**Overall Value**: [1-10]  
**Would Recommend**: Yes / No  
**Best For**: [Who should learn this?]

---

*Learned: [DATE] | Source: [LINK if available] | Return to: [Never/6 months/1 year]*
```

---

## Template 4: Person Profile

**Best for**: People you work/collaborate with  
**When to use**: Track important relationships and their expertise

```markdown
---
kf-id: "KF-PERSON04-[TIMESTAMP]"
kf-title: "[Person Name]"
kf-created: "[DATE]"
kf-type: "person-profile"
kf-expertise: ["[Area 1]", "[Area 2]"]
kf-tags: ["#[domain]#people#[expertise]"]
---

# [Person Name]

## Quick Facts

**Role/Title**: [Current position]  
**Organization**: [Company/Institution]  
**Location**: [Where they are]  
**Contact**: [Email/Phone if shareable]  

## Expertise

- [Area 1]: [Brief description of expertise level]
- [Area 2]: [Brief description of expertise level]
- [Area 3]: [Brief description of expertise level]

## What I Know About Them

[2-3 paragraphs about their background, style, interests]

## How We're Connected

[How did you meet? What's your relationship?]

## Conversations with [Name]

- [[Conversation Log - [Date]]]
- [[Conversation Log - [Date]]]

## Collaboration Ideas

[Potential projects or partnerships]

## Important to Remember

- [Communication preference: email/phone/in-person]
- [Availability window]
- [Particular interests]
- [Things they care about]

## Last Interaction

**Date**: [When did you last talk?]  
**Topic**: [What about?]  
**Follow-up**: [Any promised follow-ups?]

---

*Profile Created: [DATE] | Last Updated: [DATE] | Last Contact: [DATE]*
```

---

## Template 5: Tool/Product Review

**Best for**: Evaluating software, apps, services  
**When to use**: Document your experience with a tool for future reference

```markdown
---
kf-id: "KF-TOOL05-[TIMESTAMP]"
kf-title: "[Tool Name] - Review"
kf-created: "[DATE]"
kf-type: "tool-review"
kf-tool-name: "[Official Tool Name]"
kf-url: "[Website or link]"
kf-tags: ["#[category]#tools#[type]"]
---

# Review: [Tool Name]

## Quick Summary

[1-2 sentences: what is this tool?]

## Best For

[Who should use this tool and why?]

## Strengths

- ✅ [Strength 1]: [Why this matters]
- ✅ [Strength 2]: [Why this matters]
- ✅ [Strength 3]: [Why this matters]

## Weaknesses

- ❌ [Weakness 1]: [How it limits use]
- ❌ [Weakness 2]: [How it limits use]
- ❌ [Weakness 3]: [How it limits use]

## Pricing & Availability

**Price**: [Free/Paid/$X/month]  
**Trial**: [Yes/No - details]  
**Platforms**: [Web/Desktop/Mobile]  

## My Experience

[How long did you use it? What for? Overall experience?]

## Comparison

| Feature | [This Tool] | [Alternative 1] | [Alternative 2] |
|---------|-----------|-----------------|-----------------|
| Cost | | | |
| Ease | | | |
| Power | | | |

## Would I Recommend?

**Rating**: [X/10]  
**Best Use Case**: [Ideal scenario]  
**Deal Breaker**: [Any major issues?]  
**Overall**: [Yes/Maybe/No]

## Alternatives Considered

- [[Tool Name]]
- [[Tool Name]]
- [[Tool Name]]

---

*Reviewed: [DATE] | Time Used: [Duration] | Return to: [Never/6 months/1 year]*
```

---

## Template 6: Process Documentation

**Best for**: Standard procedures, workflows, how-tos  
**When to use**: Document processes so they're repeatable and shareable

```markdown
---
kf-id: "KF-PROCESS06-[TIMESTAMP]"
kf-title: "Process: [Process Name]"
kf-created: "[DATE]"
kf-type: "process-doc"
kf-process-owner: "[Your name or team]"
kf-tags: ["#[domain]#processes#[category]"]
---

# Process: [Process Name]

## Overview

**Purpose**: [Why does this process exist?]  
**Owner**: [Who maintains it?]  
**Last Updated**: [Date]  
**Frequency**: [How often is it run?]  

## Quick Steps

1. [Step 1 - brief version]
2. [Step 2 - brief version]
3. [Step 3 - brief version]
4. [Step 4 - brief version]

## Detailed Steps

### Step 1: [Title]

[Detailed explanation of what to do and why]

- Subtask A
- Subtask B

### Step 2: [Title]

[Detailed explanation]

### Step 3: [Title]

[Detailed explanation]

## Decision Points

**At Step [X]**: If [condition], then [do A], else [do B]

**At Step [Y]**: If [condition], then [do A], else [do B]

## Tools Needed

- [Tool 1]: [Link or notes]
- [Tool 2]: [Link or notes]
- [Tool 3]: [Link or notes]

## Time Required

- Preparation: [X minutes/hours]
- Execution: [X minutes/hours]
- Follow-up: [X minutes/hours]

## Common Issues & Solutions

**Issue**: [Problem that sometimes occurs]  
**Solution**: [How to handle it]

**Issue**: [Problem]  
**Solution**: [How to handle it]

## Success Criteria

How do you know this process was done well?

- ✓ [Success measure 1]
- ✓ [Success measure 2]
- ✓ [Success measure 3]

## Checklist

- [ ] [Item 1]
- [ ] [Item 2]
- [ ] [Item 3]
- [ ] [Item 4]
- [ ] [Item 5]

---

*Process Version: 1.0 | Last Run: [DATE] | Next Review: [DATE]*
```

---

## Template 7: FAQ (Frequently Asked Questions)

**Best for**: Q&A on topics, products, domains  
**When to use**: Collect common questions and share knowledge

```markdown
---
kf-id: "KF-FAQ07-[TIMESTAMP]"
kf-title: "FAQ: [Topic]"
kf-created: "[DATE]"
kf-type: "faq"
kf-topic: "[What this FAQ covers]"
kf-tags: ["#[domain]#reference#faq"]
---

# FAQ: [Topic Name]

## About This FAQ

This FAQ addresses common questions about [topic]. Last updated: [DATE]

---

## Q1: [First Common Question?]

**A**: [Clear, helpful answer with examples if needed]

[More context or link to related frame if helpful]

---

## Q2: [Second Common Question?]

**A**: [Clear answer]

---

## Q3: [Third Common Question?]

**A**: [Answer]

---

## Q4: [Fourth Common Question?]

**A**: [Answer]

---

## Q5: [Fifth Common Question?]

**A**: [Answer]

---

## Q6: [Sixth Common Question?]

**A**: [Answer]

---

## Didn't Find Your Answer?

**Next Steps**:
- [[Contact Guide]]
- [[Related Documentation]]
- [[Troubleshooting Guide]]

## Version History

| Version | Updated | Changes |
|---------|---------|---------|
| 1.0 | [DATE] | Initial FAQ |
| 1.1 | [DATE] | Added Q5 |

---

*Last Updated: [DATE] | Questions: [N] | Helpful? Let us know!*
```

---

## Template 8: Resource List (Curated)

**Best for**: Curated collections of links, tools, or references  
**When to use**: Gather best resources on a topic

```markdown
---
kf-id: "KF-RESOURCE08-[TIMESTAMP]"
kf-title: "Resources: [Topic]"
kf-created: "[DATE]"
kf-type: "resource-list"
kf-category: "[Category]"
kf-tags: ["#[domain]#resources#[topic]"]
---

# Resource List: [Topic]

## Overview

A curated collection of the best resources for [topic].

**Last Updated**: [DATE]  
**Total Resources**: [Number]  
**Curator**: [Your name]

---

## Getting Started (For Beginners)

### Resource 1: [Title]
- **Type**: [Article/Video/Course/Tool]
- **Time**: [Hours/Minutes to complete]
- **Why**: [Why start with this?]
- **Link**: [URL]

### Resource 2: [Title]
- **Type**: [Format]
- **Time**: [Duration]
- **Why**: [Why this one?]
- **Link**: [URL]

---

## Deep Dives (For Intermediate Learners)

### Resource 3: [Title]
- **Type**: [Format]
- **Level**: [Intermediate]
- **Link**: [URL]

### Resource 4: [Title]
- **Type**: [Format]
- **Link**: [URL]

---

## Advanced Topics

### Resource 5: [Title]
- **Type**: [Format]
- **Level**: [Advanced]
- **Link**: [URL]

---

## Tools & Software

| Name | Purpose | Cost | Link |
|------|---------|------|------|
| [Tool 1] | [What it does] | [Free/$] | [URL] |
| [Tool 2] | [What it does] | [Free/$] | [URL] |

---

## Communities & Discussion

- [Community 1]: [Type of community] - [Link]
- [Community 2]: [Type] - [Link]

---

## My Top 3 Recommendations

1. **[Resource Name]** - [Why it's #1]
2. **[Resource Name]** - [Why it's #2]
3. **[Resource Name]** - [Why it's #3]

---

*Curated: [DATE] | Updated: [DATE] | Resources: [N]*
```

---

## Template 9: Goal Tracking

**Best for**: Personal or project goals  
**When to use**: Track progress toward objectives

```markdown
---
kf-id: "KF-GOAL09-[TIMESTAMP]"
kf-title: "Goal: [Goal Name]"
kf-created: "[DATE]"
kf-type: "goal-tracking"
kf-timeframe: "[Time period]"
kf-tags: ["#[domain]#goals#[category]"]
---

# Goal: [Goal Name]

## Goal Definition

**What**: [Clear description of the goal]  
**Why**: [Why is this goal important?]  
**Timeframe**: [By when?]  
**Owner**: [Your name]  

---

## Success Criteria

How will you know you've achieved this goal?

- [ ] [Measurable criterion 1]
- [ ] [Measurable criterion 2]
- [ ] [Measurable criterion 3]
- [ ] [Measurable criterion 4]

---

## Progress Tracking

### Q1 2026

**Status**: [On Track / At Risk / Behind]  
**Progress**: [X/Y - describe what's been done]  
**Next Steps**: [What's next?]

### Q2 2026

**Status**: [To be updated]  
**Progress**: [To be filled]  

---

## Milestones

| Milestone | Target Date | Status | Notes |
|-----------|-------------|--------|-------|
| [Milestone 1] | [Date] | [ ] | |
| [Milestone 2] | [Date] | [ ] | |
| [Milestone 3] | [Date] | [ ] | |

---

## Resources Needed

- [Resource 1]
- [Resource 2]
- [Resource 3]

## Related Goals

- [[Other Goal]]
- [[Other Goal]]

## Blockers & Challenges

- [Challenge 1]: [How to overcome?]
- [Challenge 2]: [How to overcome?]

---

*Goal Started: [DATE] | Last Updated: [DATE] | Target: [DATE]*
```

---

## Template 10: Lesson Learned

**Best for**: Reflections, post-mortems, insights from experience  
**When to use**: Capture lessons before you forget them

```markdown
---
kf-id: "KF-LESSON10-[TIMESTAMP]"
kf-title: "Lesson: [Lesson Title]"
kf-created: "[DATE]"
kf-type: "lesson-learned"
kf-context: "[Situation/Project/Experience]"
kf-tags: ["#[domain]#learning#reflection"]
---

# Lesson Learned: [Title]

## The Situation

[Describe what happened. What was the context?]

---

## What Happened

[What was the outcome? What went well? What didn't?]

---

## The Insight

**The Lesson**: [One clear statement of what you learned]

---

## Why This Matters

[Why is this lesson important? Who else should know about it?]

---

## How I'll Apply This

[What will you do differently next time?]

- [Change 1]
- [Change 2]
- [Change 3]

---

## What I'd Tell Someone Else

[Advice you'd give to someone in a similar situation]

---

## Remaining Questions

- [What don't you still understand?]
- [What would help you apply this better?]

---

## Related Lessons

- [[Another Lesson]]
- [[Another Lesson]]

---

## Reflection

**How I Feel About This**: [Grateful/Frustrated/Proud/Thoughtful?]

**Would I Do It Again?**: [Yes/No/Maybe - why?]

**Growth From This**: [How have you grown from this experience?]

---

*Experience Date: [DATE] | Reflected: [DATE] | Application Review: [DATE]*
```

---

## Summary: 10 New Templates

| # | Template | Best For | Tags |
|---|----------|----------|------|
| 1 | Idea Capture | Quick ideas and inspiration | #idea |
| 2 | Conversation Log | Important discussions | #conversation |
| 3 | Learning Note | Books, courses, talks | #learning |
| 4 | Person Profile | Relationships and contacts | #people |
| 5 | Tool Review | Evaluating software/services | #tools |
| 6 | Process Doc | Standard procedures | #processes |
| 7 | FAQ | Question & answer collections | #reference |
| 8 | Resource List | Curated collections | #resources |
| 9 | Goal Tracking | Track objectives | #goals |
| 10 | Lesson Learned | Reflections and insights | #learning |

---

## How to Use These Templates

### In Obsidian:

1. Create new file: `20_Frames/KF-IDEA01-[YOURNAME].md`
2. Copy template text from above
3. Replace [Brackets] with your information
4. Add tags matching your domain
5. Save and publish when ready

### With Claude:

1. Copy your frame content
2. Paste in Claude and ask: "Help me improve this knowledge frame"
3. Claude suggests improvements
4. Update and save

### Before Publishing:

- [ ] Replace all [Brackets] with real information
- [ ] Add at least 4 tags
- [ ] Review for clarity
- [ ] Run through Obsidian spell-check
- [ ] Make sure no personal sensitive data

---

## Copyright & Licensing

✅ **All templates are original**  
✅ **All examples are fictional**  
✅ **Licensed as CC0 (public domain)**  
✅ **Modify freely without attribution**  
✅ **Share your modifications**

---

**Status**: Ready to use in Obsidian  
**Next**: Open in Obsidian and try a template
