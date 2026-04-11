---
kf-id: "KF-PBmkt-1003260003"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "project-brief"
kf-template-version: "1.0.0"

kf-title: "Project: KOS Template Marketplace — Phase 1 Design"
kf-created: "2026-03-25T09:00:00Z"
kf-published: null
kf-author: "sudhanshu"
kf-status: "approved"
kf-visibility: "public"

kf-domain: "business"
kf-category: "projects"
kf-tags:
  - "#project#marketplace#templates"
  - "#kos#ecosystem#revenue"
  - "#priority#high#phase2"
  - "#two-sided#platform#sellers"

kf-links:
  - url: "https://paddle.com/sell/marketplace/"
    title: "Paddle Marketplace Payments"
    type: "reference"

kf-references:
  - "KF-RNos10-1003260001"
  - "KF-RNos11-1003260002"
  - "KF-LNpe13-1003260004"
  - "KF-PBr4Mw-7612038492"
  - "KF-TSK27-1003260018"

kf-rating: null
kf-summary: "Design and launch of the KOS Template Marketplace — a two-sided platform where expert practitioners sell domain-specific Knowledge Frame templates. KOS earns 20% commission. Sellers are anonymous via Studio Name system. Buyers pay with card via Paddle."

kf-properties:
  project-code: "PRJ-2026-MKT-001"
  project-type: "internal"
  start-date: "2026-07-01"
  end-date: "2027-03-31"
  planned-duration-weeks: 39
  priority: "high"
  owner: "Sudhanshu Singh"
  sponsor: "Sudhanshu Singh"
  team-size: 2
  budget-range: "low (<10K)"
  budget-currency: "USD"
  primary-stakeholders:
    - "Sudhanshu Singh (Platform Owner)"
    - "Template Sellers (Supply side)"
    - "KOS Users (Demand side)"
    - "Paddle (Payment processor / MoR)"
  success-criteria:
    - "20 high-quality templates listed by launch date (2027-01-01)"
    - "First seller payout within 30 days of launch"
    - "50 templates listed by end of Phase 1"
    - "Monthly GMV of $500+ by Month 3 post-launch"
  constraints:
    - "Must not require custom payment infrastructure — Paddle handles all KYC and payouts"
    - "Seller real identity must never be in KOS application database"
    - "All templates must pass quality review before listing"
    - "Base templates (T01–T16) remain permanently free"
  deliverables:
    - "Seller onboarding flow (Studio Name creation, T11-TemplateManifest submission)"
    - "Quality review checklist for submitted templates"
    - "Buyer discovery interface (search, filter by domain, preview)"
    - "Commission accounting and seller payout automation via Paddle"
    - "20 first-party seed templates across 4 domains"
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Project Brief — KOS Template Marketplace Phase 1
> **Strategy basis:** [[S10-ResearchNote-OpenSourceBusinessModel|🔬 Open Source Model]] · [[S11-DecisionLog-FreemiumPricing|⚖️ Pricing Decision]]
> **Theory:** [[S13-LearningNote-PlatformEconomics|📖 Platform Economics]]
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Project Overview

The KOS Template Marketplace is a two-sided platform where:
- **Sellers** (domain experts, consultants, practitioners) create and list specialised Knowledge Frame templates
- **Buyers** (organisations and individuals using KOS) purchase templates tailored to their domain
- **KOS** earns 20% commission on each transaction, with Paddle handling all payment processing, tax, and seller KYC

The marketplace solves a critical problem: the 16 base templates cover general use cases, but a hospital needs clinical-specific templates, a law firm needs legal-specific ones, and a university needs academic-specific ones. Domain experts know what fields these templates need. The marketplace lets them profit from that knowledge.

## The Two-Sided Model

```
SUPPLY SIDE                    KOS PLATFORM               DEMAND SIDE
─────────────────              ─────────────────          ──────────────────
Domain experts                 Template quality           Organisations
Consultants         →  LIST →  review & index    → BUY → Individuals
Practitioners                  Commission layer           Domain teams
```

**The flywheel:** More sellers → more domain variety → more buyers → more revenue for sellers → more sellers.

## Seller Economics

| Revenue Element | Amount |
|----------------|--------|
| Template sale price (set by seller) | $5–$200 |
| Paddle processing fee (~5% + £0.50) | ~$0.75–$10.50 |
| KOS commission (20% of sale price) | $1–$40 |
| **Seller net** | **~75% of sale price** |

A seller with 3 popular domain templates at $25 each, selling 10 copies/month across all three, earns ~$560/month passive income.

## Quality Standards

All templates submitted via T11-TemplateManifest must meet:
1. All 5 YAML layers fully populated (Identity, Content, Classification, Relationship, Audit)
2. Minimum 3 domain-specific `kf-properties` fields beyond base template
3. One fully populated sample file demonstrating immediate usable value
4. No third-party intellectual property without licence
5. Pass the KOS automated validator (`python .kos/scripts/validate-template.py`)

## Phase Roadmap

| Phase | Timeline | Milestone |
|-------|----------|-----------|
| 0 — Seed | 2026-07–09 | Create 20 first-party templates across healthcare, legal, education, finance |
| 1 — Soft Launch | 2026-10–12 | Invite 10 beta sellers; first transactions |
| 2 — Public Launch | 2027-01 | Open to all sellers; full search and discovery |
| 3 — Scale | 2027-04+ | Seller analytics, rating system, featured listings |

## Domain Priorities for Seed Templates

| Domain | Templates | Target Buyer |
|--------|-----------|-------------|
| Healthcare | Clinical Note, Protocol Reference, Incident Report, Drug Interaction | District hospitals, clinics |
| Legal | Matter Brief, Court Ruling Summary, Contract Review | Small law firms |
| Education | Lesson Plan, Student Research Note, Course Brief | Schools, universities |
| Finance | Investment Thesis, Risk Log, Due Diligence Checklist | Family offices, VCs |

## Connected Frames

| Frame | Type | Relationship |
|-------|------|--------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S10-ResearchNote-OpenSourceBusinessModel\|🔬 Open Source Business Research]] | Research Note | Strategic justification |
| [[S11-DecisionLog-FreemiumPricing\|⚖️ Pricing Strategy Decision]] | Decision Log | Pricing architecture this project implements |
| [[S13-LearningNote-PlatformEconomics\|📖 Platform Economics]] | Learning Note | Two-sided market theory applied here |
| [[S27-Task-CommunityBuilding\|✅ Community Building Task]] | Task | Community growth needed before marketplace scales |
| [[S29-MeetingMinutes-MarketplaceDesign\|📝 Marketplace Design Meeting]] | Meeting Minutes | Design session for this project |

> [!tip] ➕ Add a Domain Template Pack Brief
> 1. Duplicate **KF-ProjectBrief.md** from `templates/core/`
> 2. Name it e.g. `S32-ProjectBrief-LegalTemplatePack.md`
> 3. Set `kf-parent-id: "KF-PBmkt-1003260003"` in YAML
> 4. Add `[[S12-ProjectBrief-KOSMarketplace|← Back to: KOS Marketplace]]` at the top
> 5. Add your frame's link in **Connected Frames** above

---
*KOS Sample 12 — Project Brief — KOS Marketplace Phase 1 — Approved 2026-03-25*
