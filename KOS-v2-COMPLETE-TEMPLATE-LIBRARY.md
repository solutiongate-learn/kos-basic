# KOS v2.0 - Complete Template Library with Examples

**Purpose**: Full, ready-to-use templates with quality content and immediate value  
**Version**: 2.0  
**Date**: April 11, 2026

---

## PART 1: CORE TEMPLATES (9 Essential Types)

### Template 1: Learning Note
*Capture insights from books, courses, articles, talks, workshops*

**YAML Header:**
```yaml
kf-id: "KF-[AUTO]"
kf-template: "learning-note"
kf-title: "[Source Title or Learning Topic]"
kf-source-type: "book|course|talk|article"
kf-source-author: "[Author]"
kf-status: "draft|active|archived"
kf-tags: ["#learning#[domain]#[topic]"]
```

**Content Structure:**
```markdown
## 🎯 Core Insight
[One sentence: The most valuable takeaway]

## 📚 What I Learned
### Main Concepts
- **Concept 1**: [Explanation + why it matters]
- **Concept 2**: [Explanation + why it matters]

### Key Principles
1. [Principle with practical explanation]
2. [Principle with practical explanation]

## ⚡ Immediate Application
### I Can Use This To
- [ ] [Action for tomorrow]
- [ ] [Action for this week]
- [ ] [Action for this month]

### Real-World Example
[One concrete situation where this applies]

## 🔗 Connections
- Related: [[KF-Other-Frame]]
- Contrasts with: [[KF-Opposite-Frame]]

## 📝 Quick Reference
**Remember by**: [Memorable phrase]
**Explain to others in**: [Time estimate]
```

**Immediate Value:** User captures knowledge within 24 hours, can apply tomorrow

---

### Template 2: Idea Capture
*Quick inspiration, hypothesis, potential innovation*

**YAML Header:**
```yaml
kf-id: "KF-[AUTO]"
kf-template: "idea-capture"
kf-title: "[Idea Name]"
kf-originated-from: "conversation|observation|brainstorm|research"
kf-status: "raw|developing|ready-to-test"
kf-maturity: "1-5"
kf-tags: ["#[domain]#[category]#innovation"]
```

**Content Structure:**
```markdown
## 💡 The Idea
[What is it in one sentence?]

## 🤔 Why It Matters
- [Problem it solves]
- [Opportunity it creates]
- [Gap it fills]

## 🎯 Who Benefits
- [User type 1]: [Specific benefit]
- [User type 2]: [Specific benefit]

## 🧪 How to Test It
### Quick Test (this week)
[Low-cost validation]

### Deeper Test (this month)
[More thorough validation]

## ⚠️ Risks & Challenges
- [Challenge 1]: [Mitigation]
- [Challenge 2]: [Mitigation]

## 📊 Success Metrics
- [Metric 1]: How to measure
- [Metric 2]: How to measure

## 🔗 Related Ideas
- [[KF-Similar-Idea]]
- [[KF-Prerequisite-Idea]]
```

**Immediate Value:** User has testable hypothesis within 24 hours

---

### Template 3: Decision Log
*Document important decisions with reasoning*

**YAML Header:**
```yaml
kf-id: "KF-[AUTO]"
kf-template: "decision-log"
kf-title: "[Decision Being Made]"
kf-date-decision: "[Date]"
kf-decision-maker: "[Name]"
kf-impact-scope: "personal|team|organization|strategic"
kf-reversibility: "easily-reversible|difficult-to-reverse|irreversible"
kf-urgency: "immediate|this-week|this-month"
kf-tags: ["#decisions#[domain]#[topic]"]
```

**Content Structure:**
```markdown
## 🎯 The Decision
[What exactly is being decided?]

## 🤔 Context
[Why is this decision needed now?]

## 📋 Options Considered
### Option A: [Option Name]
- Pros: [List benefits]
- Cons: [List drawbacks]
- Timeline: [How long to implement]
- Cost: [Resource requirement]

### Option B: [Option Name]
- Pros: [List benefits]
- Cons: [List drawbacks]
- Timeline: [How long to implement]
- Cost: [Resource requirement]

### Option C: [Option Name]
- Pros: [List benefits]
- Cons: [List drawbacks]
- Timeline: [How long to implement]
- Cost: [Resource requirement]

## ✅ Decision Made
**Chosen Option**: [Option Name]

**Key Reasoning**:
1. [Primary reason]
2. [Secondary reason]
3. [Tertiary reason]

**Trade-offs Accepted**:
- [Accepted drawback] because [justification]
- [Accepted drawback] because [justification]

## 📅 Implementation Plan
- [ ] [Action 1]: by [Date]
- [ ] [Action 2]: by [Date]
- [ ] [Action 3]: by [Date]

## 📊 How We'll Know It Was Right
- [Success metric 1]
- [Success metric 2]

## 🔄 Review Points
- Review decision: [Date + 1 month]
- Final assessment: [Date + 3 months]

## 📝 Decision Journal
[Record: What changed? What did we learn?]
```

**Immediate Value:** Team has clear decision documentation; can refer back, learn from it

---

### Template 4: Research Note
*Deep knowledge about topic, concept, or area*

**YAML Header:**
```yaml
kf-id: "KF-[AUTO]"
kf-template: "research-note"
kf-title: "[Research Topic]"
kf-research-date: "[When researched]"
kf-confidence: "high|medium|low|needs-verification"
kf-sources: "[Number of sources]"
kf-status: "preliminary|in-progress|complete|peer-reviewed"
kf-tags: ["#research#[domain]#[topic]"]
```

**Content Structure:**
```markdown
## 📖 Topic Overview
[What is this about in 2-3 sentences?]

## 🔍 Key Findings
### Finding 1: [Finding Name]
- What we know: [Details]
- Evidence: [Sources and evidence]
- Confidence: [High/Medium/Low]

### Finding 2: [Finding Name]
- What we know: [Details]
- Evidence: [Sources and evidence]
- Confidence: [High/Medium/Low]

## 📚 Sources Consulted
- [Source 1]: [Why relevant, key points]
- [Source 2]: [Why relevant, key points]
- [Source 3]: [Why relevant, key points]

## 🏗️ Synthesis
[What do these findings add up to?]

## ❓ Open Questions
1. [Question needing investigation]
2. [Question needing investigation]

## 💭 Implications
- For [domain/field]: [What does this mean?]
- For [use case]: [What does this mean?]

## 🔗 Related Research
- [[KF-Related-Research-1]]
- [[KF-Related-Research-2]]

## 📌 Quick Facts for Reference
- [Fact 1]
- [Fact 2]
- [Fact 3]
```

**Immediate Value:** User has well-researched knowledge they can use immediately, cite properly

---

### Template 5: Project Brief
*Document project scope, goals, timeline, deliverables*

**YAML Header:**
```yaml
kf-id: "KF-[AUTO]"
kf-template: "project-brief"
kf-title: "[Project Name]"
kf-project-owner: "[Name]"
kf-start-date: "[Date]"
kf-end-date: "[Target Date]"
kf-status: "planning|active|on-hold|completed"
kf-complexity: "simple|moderate|complex"
kf-tags: ["#projects#[domain]#[topic]"]
```

**Content Structure:**
```markdown
## 🎯 Project Goal
[What are we trying to achieve?]

## 📋 Success Criteria
- [ ] [Measurable outcome 1]
- [ ] [Measurable outcome 2]
- [ ] [Measurable outcome 3]

## 📦 Deliverables
1. **[Deliverable 1]**: Description | Due: [Date]
2. **[Deliverable 2]**: Description | Due: [Date]
3. **[Deliverable 3]**: Description | Due: [Date]

## 👥 Team & Roles
- **[Role]**: [Person] - [Responsibilities]
- **[Role]**: [Person] - [Responsibilities]

## 📅 Timeline
- **Phase 1** (Dates): [What happens]
- **Phase 2** (Dates): [What happens]
- **Phase 3** (Dates): [What happens]

## 📊 Resources Needed
- [Resource type]: [Quantity/Description]
- [Resource type]: [Quantity/Description]

## ⚠️ Risks & Mitigation
- **Risk**: [Description] → **Mitigation**: [Plan]
- **Risk**: [Description] → **Mitigation**: [Plan]

## 💰 Budget
- [Category]: $[Amount]
- [Category]: $[Amount]
- **Total**: $[Amount]

## 📝 Status Updates
[Record: Week of X: Progress, blockers, next steps]
```

**Immediate Value:** Entire team aligned on project; can start work immediately

---

### Template 6: Meeting Minutes
*Record decisions, action items, attendees from meetings*

**YAML Header:**
```yaml
kf-id: "KF-[AUTO]"
kf-template: "meeting-minutes"
kf-title: "[Meeting Name]"
kf-date: "[Meeting Date]"
kf-attendees: "[Names]"
kf-meeting-type: "standup|planning|decision|review|brainstorm"
kf-next-meeting: "[Date]"
kf-tags: ["#meetings#[domain]#[topic]"]
```

**Content Structure:**
```markdown
## 📌 Meeting Info
- **Date**: [Date]
- **Time**: [Time]
- **Attendees**: [Names]
- **Facilitator**: [Name]

## 📖 Agenda Items Covered
1. [Item]: [Summary of discussion]
2. [Item]: [Summary of discussion]
3. [Item]: [Summary of discussion]

## ✅ Decisions Made
1. **Decision**: [What was decided]
   - **Rationale**: [Why]
   - **Owner**: [Who implements]

2. **Decision**: [What was decided]
   - **Rationale**: [Why]
   - **Owner**: [Who implements]

## 📋 Action Items
- [ ] **[Action]**: Owner [Name] | Due [Date]
- [ ] **[Action]**: Owner [Name] | Due [Date]
- [ ] **[Action]**: Owner [Name] | Due [Date]

## 💬 Key Discussions
[Anything important that doesn't fit above]

## 📊 Metrics/Status Discussed
- [Metric]: [Current value] (trend: ↑/↓/→)
- [Metric]: [Current value] (trend: ↑/↓/→)

## 🔗 Related Frames
- [[KF-Project-We-Discussed]]
- [[KF-Decision-Reference]]

## 🗓️ Next Steps
- [ ] Prepare agenda for next meeting: [Date]
- [ ] Share minutes with team
- [ ] Track action items
```

**Immediate Value:** Team has reference; action items assigned and trackable

---

### Template 7: Process Documentation
*How-to guide for recurring processes or procedures*

**YAML Header:**
```yaml
kf-id: "KF-[AUTO]"
kf-template: "process-documentation"
kf-title: "[Process Name]"
kf-owner: "[Person/Team]"
kf-frequency: "daily|weekly|monthly|as-needed"
kf-last-updated: "[Date]"
kf-version: "1.0"
kf-tags: ["#processes#[domain]#[procedure]"]
```

**Content Structure:**
```markdown
## 🎯 Process Purpose
[Why does this process exist? What does it accomplish?]

## 👥 Who Performs This
- **Primary Owner**: [Role/Name]
- **Backup**: [Role/Name]
- **Stakeholders**: [Who is affected]

## ⏱️ Time & Frequency
- **How often**: [Frequency]
- **Duration**: [Estimated time]
- **Best time to do**: [When]

## 📋 Step-by-Step Instructions

### Step 1: [Preparation]
- [ ] Gather: [Required materials]
- [ ] Check: [What to verify]
- **Time**: [Estimate]

### Step 2: [Core Action]
- Do this: [Detailed instruction]
- Then: [Next instruction]
- Check: [Verification]
- **Time**: [Estimate]

### Step 3: [Documentation]
- Record: [What to document]
- Update: [What to update]
- Store: [Where to save]
- **Time**: [Estimate]

## ⚠️ Common Issues & Solutions
| Problem | Solution | Prevention |
|---------|----------|-----------|
| [Issue] | [Fix] | [How to prevent] |
| [Issue] | [Fix] | [How to prevent] |

## 🆘 Troubleshooting
- **If [problem occurs]**: [Solution steps]
- **If [problem occurs]**: [Solution steps]
- **Who to contact**: [Name/team] if stuck

## 📊 Quality Checklist
- [ ] [Quality standard 1]
- [ ] [Quality standard 2]
- [ ] [Quality standard 3]

## 📚 Related Resources
- [[KF-Related-Process]]
- [External link]: [What it covers]

## 📝 Version History
- v1.0 (Date): [Initial creation]
- v1.1 (Date): [Update description]
```

**Immediate Value:** New team members can follow process independently; consistency improved

---

### Template 8: Goal Tracking
*Monitor progress toward specific objectives*

**YAML Header:**
```yaml
kf-id: "KF-[AUTO]"
kf-template: "goal-tracking"
kf-title: "[Goal Name]"
kf-goal-owner: "[Name]"
kf-start-date: "[Date]"
kf-target-date: "[Date]"
kf-goal-type: "personal|team|organizational"
kf-status: "active|on-track|at-risk|blocked|completed"
kf-tags: ["#goals#[domain]#[category]"]
```

**Content Structure:**
```markdown
## 🎯 The Goal
[What are we trying to achieve?]

## 📏 How Success Is Measured
- **Primary metric**: [Metric] | Target: [Target value]
- **Secondary metric**: [Metric] | Target: [Target value]
- **Tertiary metric**: [Metric] | Target: [Target value]

## 🗓️ Timeline
- **Start**: [Date]
- **Milestones**:
  - [Date]: [Milestone]
  - [Date]: [Milestone]
  - [Date]: [Milestone]
- **Target completion**: [Date]

## 📋 Key Results (OKR Format)
**Objective**: [Goal name]

**Key Result 1**: [Measurable outcome] ← Progress: 0%
**Key Result 2**: [Measurable outcome] ← Progress: 0%
**Key Result 3**: [Measurable outcome] ← Progress: 0%

## 🛠️ Actions & Initiatives
- [ ] [Action 1]: Responsible [Name] | Due [Date]
- [ ] [Action 2]: Responsible [Name] | Due [Date]
- [ ] [Action 3]: Responsible [Name] | Due [Date]

## 📊 Progress Tracking
| Date | Metric 1 | Metric 2 | Status | Notes |
|------|----------|----------|--------|-------|
| [Date] | [Value] | [Value] | On track | [Update] |
| [Date] | [Value] | [Value] | On track | [Update] |

## 🚧 Blockers & Challenges
- **Blocker**: [Description]
  - **Impact**: [How it affects progress]
  - **Solution**: [Plan to resolve]

## 🔄 Adjustments Made
- [Date]: [What changed and why]
- [Date]: [What changed and why]

## 📝 Lessons Learned
[As the goal progresses, what are we learning?]
```

**Immediate Value:** User has clear progress tracking; can adjust quickly if needed

---

### Template 9: Daily Journal
*Reflective journal for daily learning and growth*

**YAML Header:**
```yaml
kf-id: "KF-[AUTO]"
kf-template: "daily-journal"
kf-title: "[Date] - Daily Reflection"
kf-date: "[YYYY-MM-DD]"
kf-mood: "energized|neutral|tired|frustrated|excited"
kf-focus-area: "[What was I focused on?]"
kf-tags: ["#journal#[date]#[theme]"]
```

**Content Structure:**
```markdown
## 🌅 Today's Highlight
[What went well today? One positive thing]

## 🎯 What I Focused On
- [Task/Project 1]: [What I did]
- [Task/Project 2]: [What I did]
- [Task/Project 3]: [What I did]

## 💭 Key Learning
[What did I learn or realize today?]

## 🧠 Thought of the Day
[One insight, realization, or interesting thought]

## 📊 Progress on Current Goals
- [Goal 1]: [Progress made]
- [Goal 2]: [Progress made]

## 🤝 Interactions
[Anyone I worked with? What did we accomplish?]

## 🚧 Challenges Faced
[What was difficult? How did I handle it?]

## 🔮 Tomorrow's Focus
- [ ] Priority 1: [Task]
- [ ] Priority 2: [Task]
- [ ] Priority 3: [Task]

## 📝 Notes for Future Self
[Anything you want to remember? Any warnings?]

## 💪 Gratitude
[One thing I'm grateful for today]

## 📊 Daily Stats (Optional)
- **Meetings**: [Number]
- **Deep work hours**: [Number]
- **Energy level**: [1-10]
- **Sleep quality**: [1-10]
```

**Immediate Value:** User has daily practice for reflection; improves over time

---

## PART 2: DOMAIN TEMPLATES (Specialized for Different Fields)

### Domain Template 1: Concept Explainer
*Clear explanation of complex concept*

```markdown
---
kf-id: "KF-[AUTO]"
kf-template: "concept-explainer"
kf-title: "[Concept Name]"
kf-complexity: "beginner|intermediate|advanced"
kf-tags: ["#concepts#[domain]#[topic]"]
---

## What It Is (Simple Version)
[Explain to a 10-year-old]

## What It Is (Detailed Version)
[Technical explanation]

## Why It Matters
- [Reason 1]
- [Reason 2]

## Real-World Examples
- **Example 1**: [Concrete instance]
- **Example 2**: [Concrete instance]

## Visual Representation
[Diagram/description or link]

## Common Misconceptions
- **Misconception**: [Wrong idea] → **Reality**: [Correct understanding]
- **Misconception**: [Wrong idea] → **Reality**: [Correct understanding]

## How It Connects
- [[KF-Related-1]]
- [[KF-Related-2]]
```

---

### Domain Template 2: Comparison Framework
*Compare and contrast two or more things*

```markdown
---
kf-id: "KF-[AUTO]"
kf-template: "comparison"
kf-title: "Comparing [Thing A] vs [Thing B]"
kf-tags: ["#comparisons#[domain]#analysis"]
---

## Quick Summary
| Aspect | [Thing A] | [Thing B] | Winner |
|--------|-----------|-----------|--------|
| Cost | | | |
| Speed | | | |
| Quality | | | |
| Ease of use | | | |

## Detailed Comparison

### Cost
- **[Thing A]**: [Details]
- **[Thing B]**: [Details]

### Performance
- **[Thing A]**: [Details]
- **[Thing B]**: [Details]

## When to Use Each
- **Use [Thing A] when**: [Specific conditions]
- **Use [Thing B] when**: [Specific conditions]

## Recommendation
[Situations where one is better]
```

---

### Domain Template 3: Technique/Skill Guide
*How to learn and master a technique*

```markdown
---
kf-id: "KF-[AUTO]"
kf-template: "technique-guide"
kf-title: "How to: [Technique Name]"
kf-difficulty: "beginner|intermediate|advanced"
kf-time-to-learn: "[Hours/Days/Weeks]"
kf-tags: ["#skills#[domain]#[technique]"]
---

## What You'll Be Able To Do
[Concrete outcome after learning]

## Prerequisites
- [Skill 1]
- [Skill 2]

## Learning Path (Step-by-Step)

### Stage 1: Fundamentals (Days 1-3)
- [ ] Learn concept: [What]
- [ ] Practice: [How]
- [ ] Verify: [How you know you got it]

### Stage 2: Application (Days 4-7)
- [ ] Apply to: [Real scenario]
- [ ] Practice variations: [Different approaches]
- [ ] Get feedback: [From whom]

### Stage 3: Mastery (Weeks 2+)
- [ ] Teach someone else
- [ ] Apply to complex scenarios
- [ ] Optimize your approach

## Common Mistakes to Avoid
1. [Mistake]: [How to avoid]
2. [Mistake]: [How to avoid]

## Resources
- [Resource 1]: [Why useful]
- [Resource 2]: [Why useful]

## Practice Plan
- **Week 1**: [Practice goals]
- **Week 2**: [Practice goals]
- **Week 3**: [Practice goals]
```

---

### Domain Template 4: Learning Path
*Structured curriculum for learning area*

```markdown
---
kf-id: "KF-[AUTO]"
kf-template: "learning-path"
kf-title: "Learning Path: [Field/Topic]"
kf-total-duration: "[Weeks/Months]"
kf-difficulty: "beginner→intermediate→advanced"
kf-tags: ["#learning-paths#[domain]#curriculum"]
---

## Learning Outcomes
After completing this path, you can:
- [Skill 1]
- [Skill 2]
- [Skill 3]

## Prerequisite Knowledge
- [Assumed knowledge]

## Course Outline

### Module 1: [Foundation Concepts] (Week 1)
- **Topic 1**: [Learning]
- **Topic 2**: [Learning]
- **Project**: [Practical application]

### Module 2: [Core Skills] (Weeks 2-3)
- **Topic 1**: [Learning]
- **Topic 2**: [Learning]
- **Project**: [Practical application]

### Module 3: [Advanced Techniques] (Weeks 4+)
- **Topic 1**: [Learning]
- **Topic 2**: [Learning]
- **Project**: [Practical application]

## Resources
- [Course/Book]: [Why useful, which modules]
- [Course/Book]: [Why useful, which modules]

## Projects & Assessments
1. **Project 1**: [Description]
2. **Project 2**: [Description]
3. **Capstone**: [Final project]
```

---

## PART 3: IMMEDIATE-VALUE QUICK STARTS

### Example 1: Learning Note - Real Instance
```markdown
---
kf-id: "KF-LRN01-202604111300"
kf-template: "learning-note"
kf-title: "Spaced Repetition for Better Memory"
kf-source-type: "article"
kf-source-title: "The Science of Forgetting"
kf-status: "active"
kf-tags: ["#learning#cognition#memory-techniques"]
---

## 🎯 Core Insight
Reviewing information at increasing intervals dramatically improves long-term retention and makes learning more efficient.

## 📚 What I Learned

### Main Concepts
- **Spacing Effect**: Our brain encodes information better when study sessions are spread apart
- **Forgetting Curve**: We naturally forget ~50% of new information within 1 hour
- **Optimal Intervals**: Review at 1 day, 3 days, 1 week, 1 month intervals

## ⚡ Immediate Application

### I Can Use This To
- [ ] Update my learning routine this week (switch from cramming to spacing)
- [ ] Apply to KOS learning captures (review in 1 week, 1 month, 3 months)
- [ ] Teach team about better study habits

### Real-World Example
Instead of reviewing my learning notes once, I'll review them at 1 day, 3 days, 1 week, and 1 month. This takes slightly more time but dramatically improves what I actually remember.

## 📝 Quick Reference
**Remember as**: "Review at 1, 3, 7, 30" (days)

---

This frame was created using the Learning Note template above. User can immediately apply spaced repetition!
```

---

### Example 2: Idea Capture - Real Instance
```markdown
---
kf-id: "KF-IDEA01-202604111320"
kf-template: "idea-capture"
kf-title: "AI-Powered Knowledge Frame Suggestions"
kf-originated-from: "brainstorm"
kf-status: "developing"
kf-maturity: "3/5"
kf-tags: ["#innovation#KOS#automation"]
---

## 💡 The Idea
When a user saves a Knowledge Frame, Claude automatically suggests related frames to link, new frames to create, and potential connections. Like "smart linking" for knowledge networks.

## 🤔 Why It Matters
- **Problem**: Users don't always see all connections between their knowledge frames
- **Opportunity**: Could create emergent knowledge networks (Compounding Effect)
- **Gap**: Most note-taking apps require manual linking

## 🧪 How to Test It

### Quick Test (This Week)
Manually try it: After saving a KF, ask Claude "What frames should I create or link to this?"

### Deeper Test (This Month)
Build a small script that analyzes frame content and suggests connections

## 📊 Success Metrics
- Users create 50% more connections
- Users report better knowledge discovery
- Time to find related knowledge decreases

---

User can test this idea immediately!
```

---

## PART 4: HOW EACH TEMPLATE DELIVERS IMMEDIATE VALUE

| Template | What User Gets Immediately | Long-term Value |
|----------|--------------------------|-----------------|
| **Learning Note** | Captured knowledge within 24h | Knowledge network grows; easy review |
| **Idea Capture** | Testable hypothesis today | Innovation pipeline documented |
| **Decision Log** | Documented decision + reasoning | Can reference when similar decisions arise |
| **Research Note** | Well-organized research | Source for writing, references |
| **Project Brief** | Team alignment day 1 | Clear accountability + tracking |
| **Meeting Minutes** | Action items assigned | Searchable history + accountability |
| **Process Doc** | New person can do it independently | Consistent, scalable processes |
| **Goal Tracking** | Clear progress visibility | Data-driven goal adjustment |
| **Daily Journal** | Reflection practice | Pattern recognition over time |

---

## IMPLEMENTATION NOTES

All templates can be:
1. **Copied** from this library
2. **Customized** for your domain
3. **Enhanced** with Claude (paste + ask for improvement)
4. **Linked** to other frames
5. **Exported** as reports, blog posts, etc. (v2.1+)

**Pro Tip**: Start with one template type. Master it. Add others gradually.

