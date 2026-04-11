---
kf-id: "KF-TSK26-1003260016"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: "KF-TSK14-1003260005"
kf-chain: ["KF-TSK14-1003260005"]

kf-template: "task"
kf-template-version: "1.0.0"

kf-title: "Task: KOS Community Building Plan — First 90 Days Post-Launch"
kf-created: "2026-03-26T11:00:00Z"
kf-published: null
kf-author: "sudhanshu"
kf-status: "pending"
kf-visibility: "shared"

kf-domain: "product"
kf-category: "operations"
kf-tags:
  - "#task#community#launch"
  - "#github#obsidian#open-source"
  - "#growth#contributors#advocates"
  - "#priority#high#90days"

kf-links:
  - url: "https://github.com/discussions"
    title: "GitHub Discussions (KOS community hub)"
    type: "tool"
  - url: "https://discord.com"
    title: "KOS Discord (Phase 2)"
    type: "future"

kf-references:
  - "KF-TSK14-1003260005"
  - "KF-PBmkt-1003260003"
  - "KF-SVgh25-1003260015"

kf-rating: null
kf-summary: "90-day community building plan for KOS post-GitHub launch. Three phases: Seed (days 1–14, establish presence), Grow (days 15–45, first contributors), Scale (days 46–90, advocate programme). Target: 100 GitHub stars, 10 active contributors, 3 domain template submissions."

kf-properties:
  task-type: "programme"
  priority: "high"
  assigned-to: "Sudhanshu Singh"
  due-date: "2026-07-15"
  estimated-hours: 40
  actual-hours: null
  blockers: []
  sub-tasks:
    - id: "TSK-26-01"
      title: "Phase 1: Launch day — post Show HN and Reddit PKM"
      status: "pending"
      effort-hours: 3
      due-date: "2026-04-15"
    - id: "TSK-26-02"
      title: "Phase 1: Pin welcome post in GitHub Discussions"
      status: "pending"
      effort-hours: 1
      due-date: "2026-04-16"
    - id: "TSK-26-03"
      title: "Phase 1: Create CONTRIBUTING.md guide"
      status: "pending"
      effort-hours: 2
      due-date: "2026-04-17"
    - id: "TSK-26-04"
      title: "Phase 1: Deploy 30-day community survey (S25)"
      status: "pending"
      effort-hours: 1
      due-date: "2026-04-18"
    - id: "TSK-26-05"
      title: "Phase 2: Respond personally to first 20 GitHub issues"
      status: "pending"
      effort-hours: 5
      due-date: "2026-05-01"
    - id: "TSK-26-06"
      title: "Phase 2: Identify and contact 5 potential template contributors"
      status: "pending"
      effort-hours: 3
      due-date: "2026-05-15"
    - id: "TSK-26-07"
      title: "Phase 2: Publish first community template (Education Pack preview)"
      status: "pending"
      effort-hours: 4
      due-date: "2026-05-30"
    - id: "TSK-26-08"
      title: "Phase 3: Launch KOS Advocate Programme (top contributors)"
      status: "pending"
      effort-hours: 5
      due-date: "2026-06-30"
    - id: "TSK-26-09"
      title: "Phase 3: Analyse 30-day survey results → publish findings"
      status: "pending"
      effort-hours: 3
      due-date: "2026-05-20"
    - id: "TSK-26-10"
      title: "Phase 3: 90-day retrospective post (GitHub Discussions + LinkedIn)"
      status: "pending"
      effort-hours: 2
      due-date: "2026-07-15"
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Task — Community Building Plan (90 Days)
> **Parent task:** [[S14-Task-GitHubRelease|✅ GitHub Release]] (community building starts on launch day)
> **Survey:** [[S25-SurveyMaster-GitHubCommunityPulse|📊 Community Pulse Survey]] (deploy Day 7)
> **Marketplace:** [[S12-ProjectBrief-KOSMarketplace|📋 KOS Marketplace]] (community contributors become sellers)
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Why Community is the Moat

For an open-source project, the community IS the product. Templates created by the community are more valuable than templates created by a single maintainer, because they:

1. Cover more domains than one person can know
2. Are tested in real-world contexts
3. Create social proof for new users
4. Convert contributors into advocates who bring in more users

The 90-day plan is structured around one principle: **lower the barrier to the first contribution as far as possible.**

---

## Phase 1 — Seed (Days 1–14)

**Goal:** Establish KOS's presence in the right communities. Get the first 25 stars and first 5 contributors.

### Launch Channels (Day 1)

| Channel | Post Type | Target Audience |
|---------|-----------|-----------------|
| Show HN (Hacker News) | "Show HN: KOS — A blockchain-inspired knowledge OS in Obsidian" | Developers and PKM enthusiasts |
| r/ObsidianMD | "I built a structured knowledge graph template system — 30 sample frames" | Obsidian power users |
| r/PKM | "KOS: open-source structured knowledge management with blockchain-style provenance" | Knowledge management community |
| LinkedIn | Launch post (S31 LinkedIn draft) | Domain experts, consultants |
| Twitter/X | Thread with screenshot of Mermaid graph | Tech audience |

### GitHub Setup Checklist

- [ ] `README.md` — clear hero section with Mermaid graph screenshot
- [ ] `CONTRIBUTING.md` — "Your first PR in 10 minutes" guide
- [ ] `CODE_OF_CONDUCT.md` — Contributor Covenant (standard)
- [ ] Issue templates: Bug Report, Template Request, Question
- [ ] GitHub Discussions enabled: Categories = "Announcements", "Q&A", "Show & Tell", "Ideas"
- [ ] Pinned Discussion: "Welcome to KOS — introduce yourself here"
- [ ] Topics/tags: `obsidian`, `knowledge-management`, `zettelkasten`, `pkm`, `markdown`, `yaml`

---

## Phase 2 — Grow (Days 15–45)

**Goal:** First 10 external contributors. First community-created template.

### Contributor Funnel

```
New visitor
    │
    ▼
README → "contribute a template for your domain"
    │
    ▼
CONTRIBUTING.md → "copy this template, fill in your domain's fields"
    │
    ▼
GitHub Issue → "Template Request: [Domain]" (labelled good-first-issue)
    │
    ▼
PR submitted → review → merged → contributor listed in README
    │
    ▼
Advocate candidate → invite to Marketplace Seller Programme
```

### Template Contribution Targets (Phase 2)

| Domain | Contributor Source | Template Name |
|--------|--------------------|---------------|
| Legal | Law student community | Case Brief |
| Finance | r/personalfinance | Investment Decision Log |
| Engineering | Developer community | Architecture Decision Record |
| Nutrition | Health community | Food & Supplement Journal |
| Creative Writing | Writing communities | Story Beat template |

---

## Phase 3 — Scale (Days 46–90)

**Goal:** 100 GitHub stars, 5 marketplace-ready domain packs, KOS Advocate Programme launched.

### Advocate Programme Design

KOS Advocates are contributors who have:
- Submitted ≥ 1 merged template
- Participated in ≥ 3 GitHub Discussions
- Agreed to be listed on the KOS website as a domain expert

**Advocate benefits:**
- Listed on `kos.io/advocates` with profile link
- Early access to marketplace beta
- 0% commission on first 50 template sales
- Direct input on KOS v0.2 roadmap priorities

---

## Success Metrics

| Metric | Day 30 target | Day 60 target | Day 90 target |
|--------|--------------|--------------|--------------|
| GitHub stars | 100 | 250 | 500 |
| GitHub forks | 20 | 50 | 100 |
| Survey responses | 30 | — | — |
| External contributors | 3 | 7 | 15 |
| Community templates | 0 | 2 | 5 |
| GitHub Discussions posts | 20 | 50 | 100 |

---

## Connected Frames

| Frame | Type | Relationship |
|-------|------|-------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S14-Task-GitHubRelease\|✅ GitHub Release Task]] | Task | Parent — community starts at launch |
| [[S25-SurveyMaster-GitHubCommunityPulse\|📊 Community Pulse Survey]] | Survey Master | Primary feedback mechanism |
| [[S12-ProjectBrief-KOSMarketplace\|📋 KOS Marketplace]] | Project Brief | Contributors graduate to marketplace sellers |
| [[S21-Task-EducationTemplatePack\|✅ Education Template Pack]] | Task | First community domain pack |

> [!tip] ➕ Track Weekly Community Metrics
> Create a **KF-DailyJournal** each Friday with a "Community" section:
> - Stars this week
> - New issues opened / closed
> - New contributors
> - Highlight: best community post
> Link back to `kf-parent-id: "KF-TSK26-1003260016"`

---
*KOS Sample 26 — Task — Community Building Plan — Pending*
