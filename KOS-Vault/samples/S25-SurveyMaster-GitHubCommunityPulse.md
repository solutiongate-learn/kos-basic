---
kf-id: "KF-SVgh25-1003260015"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "survey-master"
kf-template-version: "1.0.0"

kf-title: "Survey: KOS GitHub Community Pulse — First 30 Days"
kf-created: "2026-03-26T09:00:00Z"
kf-published: null
kf-author: "sudhanshu"
kf-status: "draft"
kf-visibility: "public"

kf-domain: "product"
kf-category: "community"
kf-tags:
  - "#survey#community#github"
  - "#feedback#users#open-source"
  - "#kos#launch#pulse"
  - "#product#discovery#onboarding"

kf-links:
  - url: "https://forms.gle/"
    title: "KOS Community Survey (Google Form)"
    type: "tool"

kf-references:
  - "KF-TSK14-1003260005"
  - "KF-PBmkt-1003260003"

kf-rating: null
kf-summary: "30-day post-launch community survey for KOS GitHub users. Captures: how they discovered KOS, primary use case, template usage, friction points, and willingness to contribute. Designed to inform marketplace prioritisation and v0.2 roadmap."

kf-properties:
  survey-type: "product-discovery"
  target-respondents: "GitHub users who downloaded KOS v0.1"
  target-sample-size: 50
  collection-window-days: 30
  delivery-method: "GitHub README link + Discussions post"
  anonymised: true
  response-count: null
  question-count: 5
  estimated-completion-minutes: 4
  questions:
    - id: "S25-Q1"
      title: "Discovery Channel"
      type: "multiple-choice"
    - id: "S25-Q2"
      title: "Primary Use Case"
      type: "multiple-choice"
    - id: "S25-Q3"
      title: "Template Usage Rating"
      type: "likert-5"
    - id: "S25-Q4"
      title: "Biggest Friction Point"
      type: "open-text"
    - id: "S25-Q5"
      title: "Contribution Interest"
      type: "multiple-choice"
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Survey Master — KOS Community Pulse
> **Launch trigger:** [[S14-Task-GitHubRelease|✅ GitHub Release]] (deploy within 7 days of launch)
> **Informs:** [[S12-ProjectBrief-KOSMarketplace|📋 Marketplace Roadmap]] (template demand signals)
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Survey Purpose

Understanding who shows up in the first 30 days of KOS's GitHub launch is the highest-leverage product research activity possible at this stage. Every question maps directly to a roadmap decision.

This survey is **4 minutes**, distributed via the GitHub README and the KOS Discussions board. It is the only data collection mechanism in Phase 1.

---

## Questions

### S25-Q1 — How did you discover KOS?

*Type: Multiple choice (single select)*

**Options:**
- A. GitHub search or trending
- B. Show HN (Hacker News)
- C. Reddit (r/ObsidianMD, r/PKM, r/productivity)
- D. LinkedIn or Twitter/X
- E. A friend or colleague shared it
- F. YouTube or podcast
- G. Other

**Why this matters:** Tells us which launch channels to double down on for v0.2 announcement.

---

### S25-Q2 — What is your primary intended use case?

*Type: Multiple choice (single select)*

**Options:**
- A. Personal knowledge management (work notes, learning journal)
- B. Research or academic writing
- C. Team / organisational knowledge base
- D. Healthcare / clinical knowledge capture
- E. Education (teaching or studying)
- F. Legal, consulting, or professional services
- G. Building on KOS / developing templates or plugins
- H. Other

**Why this matters:** Confirms or challenges our sector prioritisation. If 40%+ select G, developer tooling becomes the first investment.

---

### S25-Q3 — How useful are the 30 sample Knowledge Frames?

*Type: Likert 1–5*

> 1 = Not useful at all · 5 = Immediately useful, could use today

**Sub-dimensions (optional follow-up):**
- Clarity of the YAML schema
- Quality of the sample content
- Variety of template types
- Relevance to my domain

**Why this matters:** If average < 3.5, the sample vault needs a complete rethink. If average > 4, we have a strong foundation and should expand the sample set rather than change it.

---

### S25-Q4 — What was the biggest friction point in your first hour with KOS?

*Type: Open text (max 200 words)*

**Prompt shown to user:** "Be specific — what almost made you close the tab? What took longer than it should?"

**Coding categories (for analysis):**
| Code | Label |
|------|-------|
| F01 | Obsidian setup complexity |
| F02 | YAML frontmatter unfamiliar |
| F03 | Not enough templates for my domain |
| F04 | Unclear how to start (blank vault anxiety) |
| F05 | Wikilinks/graph not working as expected |
| F99 | Other |

**Why this matters:** Top friction = top onboarding fix in v0.2.

---

### S25-Q5 — Would you like to contribute to KOS?

*Type: Multiple choice (multi-select)*

**Options:**
- A. Create and share a template for my domain
- B. Test and report bugs
- C. Write documentation or guides
- D. Translate KOS materials to another language
- E. Become a beta tester for new features
- F. Just using it — not interested in contributing

**Why this matters:** Any respondent selecting A–E is a warm lead for the marketplace and community programme.

---

## Analysis Plan

After 30 days or 50 responses (whichever comes first):

1. **Export Google Form responses** → CSV → KF-AcademicReference or new Research Note
2. **Run frequency analysis** on Q1 (discovery) and Q2 (use case)
3. **Code Q4 responses** using the F01–F99 taxonomy above
4. **Create a new DecisionLog** for any roadmap changes triggered by the data
5. **Publish summary in GitHub Discussions** — community transparency builds trust

---

## Connected Frames

| Frame | Type | Relationship |
|-------|------|-------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S14-Task-GitHubRelease\|✅ GitHub Release Task]] | Task | Deploy survey within 7 days of launch |
| [[S12-ProjectBrief-KOSMarketplace\|📋 KOS Marketplace]] | Project Brief | Survey informs template demand signals |
| [[S05-SurveyMaster-EmployeeWellbeing\|📊 Employee Wellbeing Survey]] | Survey Master | Reference format for survey architecture |

> [!tip] ➕ Add a Response Analysis Frame
> After collecting 30+ responses:
> 1. Create a new **KF-ResearchNote** frame
> 2. Set `kf-parent-id: "KF-SVgh25-1003260015"` to link to this survey
> 3. Tag with `#survey-analysis #community #github`
> 4. Reference the raw response CSV as an external `kf-link`

---
*KOS Sample 25 — Survey Master — Community Pulse — Draft 2026-03-26*
