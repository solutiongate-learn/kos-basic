---
kf-id: "KF-LNjtbd30-1003260022"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "learning-note"
kf-template-version: "1.0.0"

kf-title: "Learning: Jobs-to-Be-Done — Why People Really Use Knowledge Tools"
kf-created: "2026-03-21T10:00:00Z"
kf-published: null
kf-author: "sudhanshu"
kf-status: "draft"
kf-visibility: "public"

kf-domain: "business"
kf-category: "learning"
kf-tags:
  - "#learning#jtbd#product-strategy"
  - "#christensen#jobs#hiring"
  - "#kos#positioning#users"
  - "#innovation#product-market-fit"

kf-links:
  - url: "https://www.christenseninstitute.org/jobs-to-be-done/"
    title: "Christensen Institute: JTBD"
    type: "source"

kf-references:
  - "KF-RNcl28-1003260020"
  - "KF-PBmkt-1003260003"
  - "KF-RNkm24-1003260014"

kf-rating: 9
kf-summary: "Jobs-to-Be-Done framework (Christensen) applied to KOS. Key insight: people don't 'buy' a PKM tool — they 'hire' it to make progress on a specific struggle. KOS addresses 5 distinct jobs: proving expertise, preserving institutional knowledge, accelerating onboarding, enabling AI assistance, and building a knowledge career asset."

kf-properties:
  source-title: "Competing Against Luck"
  source-authors: ["Clayton Christensen", "Taddy Hall", "Karen Dillon", "David Duncan"]
  source-year: 2016
  source-type: "book"
  difficulty: "intermediate"
  reading-time-hours: 6
  personal-rating: 9
  key-frameworks:
    - "The Job: the progress someone is trying to make in a particular circumstance"
    - "Functional jobs: practical tasks (find information faster)"
    - "Emotional jobs: how someone wants to feel (confident, organised)"
    - "Social jobs: how someone wants to be perceived (expert, professional)"
    - "Competing solutions: everything a user could hire instead"
    - "JTBD interview: when, where, what triggered, what else tried, what made them switch"
  immediate-actions:
    - "Run 5 JTBD interviews with early KOS users"
    - "Rewrite KOS README hero section using job language"
    - "Design marketplace templates around functional jobs, not domains"
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Learning Note — Jobs-to-Be-Done Framework
> **Applied to:** [[S28-ResearchNote-CompetitiveLandscape|🔬 Competitive Landscape]] (what job each competitor does)
> **Informs:** [[S12-ProjectBrief-KOSMarketplace|📋 KOS Marketplace]] (template design by job)
> **Evidence:** [[S24-ResearchNote-KnowledgeManagementROI|🔬 KM ROI]] (quantifies functional job value)
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## What I Learned

### The Core Insight

Clayton Christensen's JTBD theory says: **people don't buy products — they hire them to make progress in their lives.**

When someone downloads a PKM tool, they are not "looking for software." They are experiencing a struggle — and they hire the tool to resolve it. Understanding the struggle (the Job) is more powerful than understanding the user's demographics.

**Classic example:** People don't buy a quarter-inch drill. They hire a drill to get a quarter-inch hole. But what they really want is a picture hanging on the wall. And what they really, really want is their home to feel personal and beautiful.

Applied to KOS: **People don't want a structured knowledge system. They hire KOS to stop feeling like their expertise is invisible, scattered, and lost when they move on.**

---

### The 5 Jobs KOS Gets Hired For

#### Job 1: "Help me prove what I know"
**Functional:** I need my expertise to be searchable, citable, and shareable.
**Emotional:** I want to feel like my years of experience are captured and visible.
**Social:** I want to be perceived as an expert with a documented track record.
**Competing hire:** LinkedIn, a blog, a personal website, a portfolio.

**KOS answer:** A Knowledge Frame vault is a provable, timestamped record of your intellectual work. When you publish frames, the `kf-hash` proves you knew it first.

---

#### Job 2: "Help me keep knowledge alive when people leave"
**Functional:** I need to capture what senior employees know before they exit.
**Emotional:** I dread the "knowledge cliff" when a key person walks out.
**Social:** I want my team to be seen as well-documented and resilient.
**Competing hire:** Confluence, Notion wiki, SharePoint, exit interview documents.

**KOS answer:** Structured Knowledge Frames capture institutional knowledge in a format that is searchable, linkable, and updateable — without requiring ongoing maintenance from the person who wrote it.

---

#### Job 3: "Help me get new people up to speed faster"
**Functional:** I need new starters to reach productivity in half the time.
**Emotional:** I'm tired of repeating myself and watching competent people fail because they lack context.
**Social:** I want our onboarding to be an organisational strength, not a weakness.
**Competing hire:** Onboarding documents, Loom videos, shadowing, mentorship.

**KOS answer:** A department KOS vault is a living onboarding guide. New starters navigate the knowledge graph rather than reading dead PDFs.

---

#### Job 4: "Help me make my knowledge AI-ready"
**Functional:** I want to build a private AI assistant that knows my work.
**Emotional:** I want to feel like AI is my tool, not my replacement.
**Social:** I want to be seen as a professional who uses AI intelligently.
**Competing hire:** ChatGPT with document uploads, Notion AI, personal RAG experiments.

**KOS answer:** KOS frames are structured YAML + Markdown — the optimal input format for RAG pipelines. A KOS vault + Ollama = a private AI assistant that knows everything you've ever written, citable to the specific frame.

---

#### Job 5: "Help me build a knowledge asset that compounds"
**Functional:** I want my knowledge to be worth more every year, not scattered across apps that get shut down.
**Emotional:** I want to feel like I'm building something lasting, not just reacting.
**Social:** I want my knowledge base to be part of my professional identity.
**Competing hire:** Zettelkasten notebooks, physical filing systems, personal wikis.

**KOS answer:** Every published frame adds to a content-addressed, portable knowledge graph. The vault is an asset — not an app subscription.

---

### Mapping JTBD to KOS Template Design

| Job | Target Template | Key Custom Fields |
|-----|----------------|-------------------|
| Prove expertise | ResearchNote, AcademicReference | `kf-hash`, `kf-published`, `kf-rating` |
| Preserve knowledge | LearningNote, DecisionLog | `kf-chain`, `kf-parent-id` |
| Accelerate onboarding | ProjectBrief, MeetingMinutes | `onboarding-section`, `quick-start-steps[]` |
| AI readiness | All templates | Structured YAML + semantic section headers |
| Compound knowledge | All templates | `kf-references[]`, `kf-chain[]`, graph view |

---

### The JTBD Interview Guide (For KOS User Research)

Five questions to run a JTBD discovery interview with an early KOS user:

1. **"Take me back to the moment just before you decided to try KOS. What was happening?"** *(triggers the struggle story)*
2. **"What had you tried before? Why wasn't that working?"** *(maps competing hires)*
3. **"What made you look for a different solution in that moment?"** *(the emotional trigger)*
4. **"What would your life look like if KOS worked perfectly?"** *(functional + social job)*
5. **"What would make you tell a colleague about KOS?"** *(word-of-mouth trigger)*

---

## Application to KOS Positioning

The README hero section currently reads (draft): *"A blockchain-inspired personal knowledge operating system."*

Through a JTBD lens, this is feature language, not job language. Revised versions:

| Target Job | KOS Headline |
|-----------|-------------|
| Prove expertise | "Your knowledge, provably yours — for the next 20 years." |
| Preserve knowledge | "Stop watching institutional knowledge walk out the door." |
| AI readiness | "The knowledge vault that makes your AI assistant actually smart." |
| Compound knowledge | "Build a knowledge graph that compounds like interest." |
| Onboarding | "Onboarding in a day, not a month." |

The final README should lead with the job, not the mechanism.

---

## Connected Frames

| Frame | Type | Relationship |
|-------|------|-------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S28-ResearchNote-CompetitiveLandscape\|🔬 Competitive Landscape]] | Research Note | JTBD maps competitor choices |
| [[S24-ResearchNote-KnowledgeManagementROI\|🔬 KM ROI]] | Research Note | Quantifies functional job value |
| [[S12-ProjectBrief-KOSMarketplace\|📋 KOS Marketplace]] | Project Brief | Template design by job category |
| [[S13-LearningNote-PlatformEconomics\|📖 Platform Economics]] | Learning Note | Complementary product strategy framework |

> [!tip] ➕ Run 5 JTBD Interviews
> Create a **KF-MeetingMinutes** for each JTBD interview:
> 1. One frame per interviewee (kept `kf-visibility: "private"`)
> 2. Tag: `#jtbd #interview #user-research`
> 3. Link back: `kf-references: ["KF-LNjtbd30-1003260022"]`
> After 5 interviews, create a **KF-ResearchNote** synthesising the common jobs.

---
*KOS Sample 30 — Learning Note — Jobs-to-Be-Done — Draft 2026-03-21*
