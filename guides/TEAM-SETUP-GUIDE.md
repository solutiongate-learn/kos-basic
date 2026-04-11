# Team Setup Guide: Using KOS in Your Organization

**Goal**: Set up KOS for your team so everyone captures, links, and shares knowledge together.

**Time**: 30 minutes initial setup + 5 min per team member onboarding  
**Audience**: Team leads, knowledge managers, project managers

---

## Why KOS for Teams?

### The Problem Teams Face

- 📝 Knowledge scattered (emails, Slack, documents, people's heads)
- 🔄 Information repeating (same questions asked by different people)
- 🚪 Onboarding slow (new members recreate knowledge older members have)
- ❌ Decisions lost (why did we choose this? Forgotten.)
- 🤝 Collaboration hard (where do we work together on ideas?)

### What KOS Solves

✅ **Centralized** — One place for team knowledge (still private to you)  
✅ **Linked** — Ideas connect, so patterns emerge  
✅ **Versioned** — See how decisions evolved  
✅ **Distributed** — Works with any tool team uses  
✅ **Shareable** — Easy to share frames with each other  
✅ **Attributed** — Credit who created/contributed what

---

## Step 1: Decide on Your Knowledge Strategy (5 minutes)

### Question 1: What Knowledge Should the Team Capture?

Choose your focus:
- **Option A**: Everything (decisions, processes, learnings, meetings)
- **Option B**: Core only (decisions, processes)
- **Option C**: Decisions only

**Recommendation**: Start with Option B (decisions + processes), expand later.

### Question 2: Where Will the KOS Repository Live?

**Option A**: GitHub (public/private)
- Pros: Visible to everyone, version history, collaborative
- Cons: Requires GitHub account

**Option B**: Shared folder (OneDrive, Google Drive, Dropbox)
- Pros: Simple, everyone has access
- Cons: Not version-controlled, collaboration harder

**Option C**: GitLab/Gitea (private GitHub alternative)
- Pros: Private, version-controlled, self-hosted
- Cons: More setup

**Recommendation**: GitHub (free private repos available).

### Question 3: Who Will Write Frames?

**Option A**: Everyone (democratic)
- Pros: Multiple perspectives, more knowledge captured
- Cons: Quality varies, takes more facilitation

**Option B**: Designated people (structured)
- Pros: High quality, consistent standards
- Cons: Bottleneck, misses some knowledge

**Option C**: Hybrid (designated primary, others contribute)
- Pros: Balance of quality and coverage
- Cons: Requires clear roles

**Recommendation**: Start hybrid, evolve to everyone as practice develops.

---

## Step 2: Create Your Team KOS Repository (10 minutes)

### On GitHub

1. Create new repository: `[team-name]-kos`
2. Set to **Private** (team only) or **Public** (transparent)
3. Initialize with README
4. Add your team members as collaborators

### Folder Structure for Teams

```
team-kos/
├── README.md                           (Start here)
├── TEAM-PRINCIPLES.md                  (How we use KOS)
├── GOVERNANCE.md                       (Who decides what?)
│
├── decisions/                          (Decision Log frames)
│   ├── 2026-Q2-technology-stack.md
│   ├── 2026-remote-work-policy.md
│   └── index.md                        (Links all decisions)
│
├── processes/                          (Process Documentation frames)
│   ├── code-review-process.md
│   ├── onboarding-process.md
│   ├── meeting-protocols.md
│   └── index.md
│
├── meetings/                           (Meeting Minutes frames)
│   ├── 2026-04-11-all-hands.md
│   ├── 2026-04-13-product-sync.md
│   └── index.md
│
├── learning/                           (Learning Note frames)
│   ├── [team-member]-learning-notes.md (or subdirs per person)
│   └── index.md
│
├── templates/                          (Customized team templates)
│   ├── KF-Decision-Log-TEAM.md         (Decision template with your fields)
│   ├── KF-Process-TEAM.md              (Process template)
│   └── KF-Meeting-Minutes-TEAM.md
│
└── federation/                         (External knowledge)
    ├── industry-awesome-lists/
    ├── vendor-documentation/
    └── index.md
```

---

## Step 3: Customize Your Templates (10 minutes)

### Team-Specific Decision Template

```yaml
---
kf-template: decision-team
kf-decision-owner: [name]
kf-decision-date: 2026-04-11
kf-affected-teams: [Team A], [Team B]
kf-review-date: 2026-07-11            (When to revisit)
kf-status: approved                    (proposed/approved/implemented/reviewed)
---

# Decision: [What did we decide?]

## Context
[Why did we need to decide this?]

## Options Considered
1. [Option A]
2. [Option B]
3. [Option C]

## Decision
[What we chose and why]

## Implementation
- [ ] Task 1 (Owner: Name)
- [ ] Task 2 (Owner: Name)

## Review
[Schedule for reviewing if this decision is working]
```

### Team-Specific Process Template

```yaml
---
kf-template: process-team
kf-process-owner: [name]
kf-last-updated: 2026-04-11
kf-frequency: [daily/weekly/monthly/ad-hoc]
---

# Process: [What process is this?]

## Purpose
Why do we have this process?

## Steps
1. [Clear step]
2. [Clear step]
3. [Clear step]

## Responsible Parties
- Owner: [Name]
- Reviewer: [Name]

## Inputs
What do you need to start this?

## Outputs
What gets completed?

## Review Cycle
When do we review if this is working?
```

---

## Step 4: Establish Governance (5 minutes)

Create a GOVERNANCE.md file in your repo:

```markdown
# How Our Team Uses KOS

## What We Capture
- [x] Major decisions
- [x] Core processes
- [x] Team learnings
- [ ] Daily notes (optional)

## Roles

### Decision Owner
- Creates Decision Log frames
- Responsible for implementation tracking
- Schedules review meetings

### Process Owner
- Creates/updates Process Documentation
- Trains new team members on processes
- Organizes annual process review

### Team Member
- Can propose frames (improvements, decisions, learnings)
- Can add to linked frames
- Reviews decisions that affect them

## Contribution Process

1. **Propose**: Create a frame (draft status)
2. **Discuss**: Share in team meeting or Slack
3. **Refine**: Update based on feedback
4. **Approve**: Owner marks as "approved"
5. **Implement**: Execute (if decision)
6. **Review**: Schedule follow-up check-in

## Tools
- Repository: https://github.com/[team]/[team-kos]
- Frequency: New frames added weekly minimum
- Review: Monthly governance check-in
```

---

## Step 5: Onboard Your Team (5 minutes per person)

### Onboarding Script (5 minutes per person)

1. **Intro** (1 min)
   - "We're using KOS to capture team knowledge"
   - "Makes decisions clear, processes documented, onboarding faster"

2. **Show** (2 min)
   - Open repository on GitHub
   - Show graph view (if using Obsidian)
   - Show an example decision and process

3. **Try** (2 min)
   - Have them create their first learning note (from today's meeting)
   - Push it to GitHub
   - See their name in commit history (they own it!)

4. **Assign** (optional)
   - If they're an owner: show their template
   - If they're a contributor: show how to propose

---

## Step 6: Establish Team Rituals (Ongoing)

### Weekly Team Ritual (30 minutes)

**Monday Morning**:
- Review new frames created (5 min)
- Discuss emerging patterns (10 min)
- Propose new frames needed (10 min)
- Celebrate good documentation (5 min)

### Monthly Ritual (60 minutes)

**First Friday of month**:
- Review all decisions from month
- Check: Are we implementing what we decided?
- Review all processes: Still accurate?
- Learn: What should we capture more of?

### Annual Review (Half day)

- Complete audit of all frames
- Remove outdated decisions/processes
- Refresh governance
- Plan next year's knowledge goals

---

## Common Team Scenarios

### Scenario 1: Distributed Team

**Problem**: Team is across time zones, can't do sync meetings

**Solution**:
- Use Slack for async discussion
- Frames capture the resolved decisions
- Video recording of decisions shared in frame

**Template addition**:
```yaml
kf-discussion-channel: slack-channel-name
kf-discussion-video: [link]
kf-timezone-friendly: true
```

### Scenario 2: High Turnover (Onboarding Nightmare)

**Problem**: New team members recreate knowledge, take weeks to ramp

**Solution**:
- Create index frame: "Onboarding Knowledge"
- Link all processes, decisions, learning paths
- New hire reads in order during first week

**Example index**:
```markdown
# New Team Member: Week 1 Learning Path

## Essential (Must understand immediately)
- [[team-mission-statement]]
- [[code-of-conduct]]
- [[technical-onboarding-process]]

## Week 1 Deep-Dives
- [[architecture-decisions]]
- [[deployment-process]]
- [[testing-standards]]

## Ongoing Learning
- [[team-learning-notes]]
- [[industry-resources]]
```

### Scenario 3: Subteams with Different Needs

**Problem**: Engineering team uses KOS differently than Design team

**Solution**:
- Each subteam has their own folder
- Cross-team index shows connections
- Shared core processes (like meetings)

**Structure**:
```
team-kos/
├── shared/           (everyone)
├── engineering/      (just eng)
├── design/           (just design)
├── product/          (just product)
└── federation/       (external)
```

---

## Success Metrics for Teams

### Month 1
- [ ] All team members have created 1+ frame
- [ ] All major decisions documented
- [ ] All core processes documented
- [ ] Team ritual established (weekly meeting)

### Month 3
- [ ] New team member can onboard 30% faster (using KOS)
- [ ] Decision review meetings show understanding/agreement
- [ ] Team references frames in discussions ("remember, see [[decision]]")
- [ ] Process improvements identified from documentation

### Month 6
- [ ] New team member fully ramped using KOS as reference
- [ ] Decisions are actually being reviewed (see [[review-date]])
- [ ] Processes updated when implemented differently
- [ ] Team says "I should create a frame" proactively

---

## Troubleshooting

### "Nobody is creating frames"

**Solution**: Start smaller
- Pick ONE decision a week (you create it)
- Ask: "Should we document this?"
- Make it part of meeting: "Let's create the frame together"

### "Frames become outdated"

**Solution**: Add review dates
- Every frame has `kf-review-date`
- Monthly: Check which frames need updating
- Archive outdated frames (don't delete)

### "People don't read the frames"

**Solution**: Make frames findable
- Create index frames (link everything)
- Reference frames in Slack/meetings
- Start meetings: "See [[frame]] for context"

---

## Next Steps

1. **This week**: Create repository, invite team
2. **Next week**: Create team principles, customize templates
3. **Week 3**: Have first team ritual
4. **Month 2**: First full cycle (capture, discuss, implement)

---

## Related Resources

- [QUICK-START-5MIN](QUICK-START-5MIN.md) — If team members are new to KOS
- [OBSIDIAN-SETUP](OBSIDIAN-SETUP-GUIDE.md) — For visual interface
- [CONTRIBUTING.md](CONTRIBUTING.md) — How to improve KOS itself
- [Governance Ideas](https://github.com/search?q=decision-log) — See how others do it

---

**Your team's knowledge is now captured, linked, and shareable. Let's build something amazing together.** 🚀
