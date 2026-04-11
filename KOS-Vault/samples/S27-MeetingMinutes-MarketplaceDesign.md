---
kf-id: "KF-MMmkt-1003260019"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "meeting-minutes"
kf-template-version: "1.0.0"

kf-title: "Meeting: KOS Marketplace Architecture Design Session"
kf-created: "2026-03-24T14:00:00Z"
kf-published: null
kf-author: "sudhanshu"
kf-status: "draft"
kf-visibility: "shared"

kf-domain: "product"
kf-category: "design"
kf-tags:
  - "#meeting#marketplace#architecture"
  - "#design#platform#two-sided"
  - "#kos#product#decisions"
  - "#revenue#commission#sellers"

kf-links: []

kf-references:
  - "KF-PBmkt-1003260003"
  - "KF-LNpe13-1003260004"
  - "KF-RNos10-1003260001"

kf-rating: null
kf-summary: "Design session for KOS Marketplace architecture. Decisions: submission flow (GitHub PR → automated validation → curator review), commission structure (20% KOS + 4.5% Paddle), seller dashboard (Phase 2), quality standards (minimum 3 templates + documentation). Key insight: curation quality is the primary trust mechanism."

kf-properties:
  meeting-date: "2026-03-24"
  meeting-type: "design-session"
  duration-minutes: 90
  attendees:
    - name: "Sudhanshu Singh"
      role: "KOS Founder"
  location: "Remote (async notes)"
  facilitator: "Sudhanshu Singh"
  next-meeting: "2026-05-01"
  decisions-count: 5
  action-items-count: 6
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Meeting Minutes — Marketplace Architecture Design
> **Outcome:** [[S12-ProjectBrief-KOSMarketplace|📋 KOS Marketplace]] (design decisions captured here)
> **Informed by:** [[S13-LearningNote-PlatformEconomics|📖 Platform Economics]] (two-sided market theory)
> **Business model:** [[S10-ResearchNote-OpenSourceBusinessModel|🔬 Open Source Models]] (revenue context)
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Meeting Purpose

Define the architecture of the KOS Marketplace: how templates are submitted, reviewed, priced, and distributed. This session translates the platform economics theory (S13) into concrete product decisions.

**Key question:** What is the minimum viable marketplace that can launch in Phase 2 (Q3 2026) without building a custom web application?

---

## Agenda

1. Submission and review workflow
2. Commission and pricing structure
3. Quality standards and curation
4. Seller dashboard (MVP scope)
5. Buyer discovery (MVP scope)
6. Technical architecture choices

---

## Discussion Notes

### 1. Submission Workflow

**Problem:** A full custom submission portal requires significant engineering investment. We need Phase 2 to be launchable by 1–2 people.

**Option A — GitHub PR-based submission**
Sellers submit templates as Pull Requests to a dedicated `kos-marketplace` repository. Automated CI validates YAML schema compliance. Curator reviews and merges.

**Option B — Form-based submission**
Google Form → Airtable → curator reviews → manual upload.

**Option C — Dedicated marketplace portal**
Custom Next.js application with seller accounts, dashboard, payment integration.

**Discussion:** Option C is the vision but requires 3–6 months of engineering. Option A gives us a working marketplace in 2 weeks using existing GitHub infrastructure. The PKM community is deeply comfortable with GitHub — this reduces friction rather than adding it.

**Decision ✅ D-01:** Phase 2 marketplace uses GitHub PR submission (Option A). Option C is deferred to Phase 3 (post-product/market fit).

---

### 2. Commission and Pricing Structure

**Problem:** We need a commission structure that is sustainable for KOS and fair to sellers.

**Payment processor comparison:**
| Processor | Per-transaction | Monthly fee | Global reach | Payout countries |
|-----------|----------------|-------------|-------------|-----------------|
| Paddle | 5% + $0.50 | $0 | Excellent | 200+ |
| Stripe | 2.9% + $0.30 | $0 | Good | 45 |
| Gumroad | 10% | $0 | Good | Limited |
| Lemon Squeezy | 5% + $0.50 | $0 | Good | 140+ |

Paddle operates as "Merchant of Record" — handles tax compliance globally. This removes VAT/GST complexity from KOS entirely.

**Commission analysis:**
- Paddle fee: ~5% (avg blended)
- KOS commission: 20% of seller price
- Seller receives: ~75% net

Comparator: Notion template marketplaces charge 30–50%; Gumroad charges 10%. At 20%, KOS is competitive while sustainable.

**Decision ✅ D-02:** Commission = 20% KOS + ~5% Paddle blended. Sellers net ~75%. Implement via Paddle. Free listings permitted with attribution requirement.

---

### 3. Quality Standards and Curation

**Problem:** A marketplace filled with low-quality templates damages KOS brand and buyer trust.

**Proposed minimum quality bar for Marketplace listing:**
1. Template includes minimum 3 sample frames demonstrating real use
2. YAML schema passes automated kf-schema-validator
3. README explains the template purpose and target user
4. At least one Obsidian screenshot showing the template in use
5. No duplicate of an existing published template (similarity check)

**Curation workflow:**
```
PR submitted
    │
    ▼
Automated CI: schema validation (pass/fail)
    │
    ▼
Curator review: content quality, completeness, domain fit
    │
    ▼
Feedback to seller (if revisions needed)
    │
    ▼
Merge to marketplace → listing live
```

**Decision ✅ D-03:** Curation is mandatory. No auto-approve workflow. Target turnaround = 5 business days.

---

### 4. Seller Dashboard (MVP Scope)

**Decision ✅ D-04:** Phase 2 seller dashboard = GitHub repository analytics + Paddle seller portal. No custom dashboard until Phase 3.

Sellers can see:
- Download count (GitHub traffic)
- Revenue (Paddle dashboard)
- Review comments (GitHub Issues on their template repo)

---

### 5. Buyer Discovery

The challenge: buyers need to find relevant templates without a custom search portal.

**Phase 2 solution:** `kos-marketplace` GitHub repository with a structured `CATALOG.md` file:
```markdown
| Template | Domain | Author | Price | Downloads |
|----------|--------|--------|-------|-----------|
| Healthcare Ward Round | Healthcare | @sudhanshu | Free | 142 |
| PhD Research Kit | Education | @ananya | $9 | 87 |
```

**Decision ✅ D-05:** Phase 2 buyer discovery = curated `CATALOG.md` in GitHub + README search. Phase 3 = dedicated `kos.io/marketplace` with faceted search.

---

## Action Items

| # | Action | Owner | Due |
|---|--------|-------|-----|
| A-01 | Create `kos-marketplace` GitHub repository with PR template | Sudhanshu | 2026-04-20 |
| A-02 | Build `kf-schema-validator` GitHub Action (YAML schema check) | Sudhanshu | 2026-05-01 |
| A-03 | Draft CONTRIBUTING guide for marketplace sellers | Sudhanshu | 2026-04-25 |
| A-04 | Set up Paddle account and test payment flow | Sudhanshu | 2026-05-15 |
| A-05 | Create CATALOG.md template with first 3 seed listings | Sudhanshu | 2026-06-01 |
| A-06 | Define kf-schema-validator rules document | Sudhanshu | 2026-04-22 |

---

## Connected Frames

| Frame | Type | Relationship |
|-------|------|-------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S12-ProjectBrief-KOSMarketplace\|📋 KOS Marketplace Brief]] | Project Brief | Project this meeting feeds into |
| [[S13-LearningNote-PlatformEconomics\|📖 Platform Economics]] | Learning Note | Theory informing these decisions |
| [[S11-DecisionLog-FreemiumPricing\|⚖️ Pricing Decision]] | Decision Log | Commission structure aligns with this |
| [[S04-MeetingMinutes-ArchitectureReview\|📋 Architecture Review]] | Meeting Minutes | Reference format for meeting notes |

> [!tip] ➕ Schedule the Follow-Up Meeting
> Next design session target: **2026-05-01** — focus on Phase 2 technical build planning.
> 1. Duplicate **KF-MeetingMinutes** template
> 2. Set `kf-parent-id: "KF-MMmkt-1003260019"`
> 3. Link back: `[[S27-MeetingMinutes-MarketplaceDesign|← Marketplace Design Session]]`

---
*KOS Sample 27 — Meeting Minutes — Marketplace Design Session — Draft 2026-03-24*
