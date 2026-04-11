---
kf-id: "KF-RNos11-1003260002"
kf-hash: "sha256:c4e9f3a2b1d6e7f8a9b0c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4"
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "decision-log"
kf-template-version: "1.0.0"

kf-title: "Decision: KOS Pricing Strategy — Free to Freemium"
kf-created: "2026-03-24T11:00:00Z"
kf-published: "2026-03-24T15:00:00Z"
kf-author: "sudhanshu"
kf-status: "implemented"
kf-visibility: "public"

kf-domain: "business"
kf-category: "strategy"
kf-tags:
  - "#decision#pricing#freemium"
  - "#kos#business#strategy"
  - "#open-source#community#growth"
  - "#risk-level#low"

kf-links:
  - url: "https://www.paddle.com/blog/freemium-vs-free-trial"
    title: "Paddle: Freemium vs Free Trial Analysis"
    type: "reference"

kf-references:
  - "KF-RNos10-1003260001"
  - "KF-PBmkt-1003260003"
  - "KF-PBr4Mw-7612038492"

kf-rating: 9
kf-summary: "Decision to launch KOS as permanently free and open-source, with a freemium transition tied to specific paid tiers (Marketplace seller account, Enterprise team features, Hosted SaaS). The free tier never restricts core functionality."

kf-properties:
  decision-date: "2026-03-24"
  decision-by: "Sudhanshu Singh (Founder)"
  decision-type: "commercial"
  urgency: "routine"
  risk-level: "low"
  reversibility: "partially-reversible"
  stakeholders:
    - "Sudhanshu Singh (decision maker)"
    - "Future KOS community (affected)"
    - "Template sellers (affected)"
  options-considered:
    - "Option A: Permanently free, no commercial model"
    - "Option B: Free core + paid templates (marketplace only)"
    - "Option C: Free core + paid SaaS + marketplace commission"
    - "Option D: Dual licence (free for personal, paid for commercial)"
  chosen-option: "Option C: Free core + paid SaaS + marketplace commission"
  rationale: "Option C mirrors the most successful developer-tool companies and keeps the trust of the open-source community while creating sustainable revenue. Option D (dual-licence) historically creates community resentment and fork risk."
  implementation-owner: "Sudhanshu Singh"
  review-date: "2026-12-01"
  success-metric: "1,000 GitHub stars and first paid template sale by December 2026"
  related-decisions:
    - "KF-DLg9Pq-1290384756"
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Decision Log — KOS Pricing Strategy
> **Research basis:** [[S10-ResearchNote-OpenSourceBusinessModel|🔬 Open Source Business Model Research]]
> **Implements in:** [[S12-ProjectBrief-KOSMarketplace|📋 KOS Marketplace Project Brief]]
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Decision Summary

> **Decision:** KOS is permanently free and open-source at its core. Revenue comes from three paid layers added progressively as the community grows: Marketplace commissions (Phase 2), Hosted SaaS (Phase 3), and Enterprise features (Phase 4).

**Decision date:** 2026-03-24
**Status:** Implemented

## The Pricing Architecture

### Tier 0 — Always Free (Forever)
| What's included | Why it's free |
|----------------|---------------|
| Full KOS vault specification | Core IP that must be open |
| All 16 base templates (T01–T16) | Community must trust the foundation |
| Python tooling scripts | Developer goodwill |
| Obsidian pre-configuration | Removes setup friction |
| Unlimited frames, unlimited vaults | Usage-based limits destroy trust |
| All documentation | Education is marketing |

**GitHub licence:** MIT. Anyone can fork, extend, and use commercially without restriction.

### Tier 1 — Marketplace Seller (Phase 2, 2027)
| Feature | Price |
|---------|-------|
| Publish templates to KOS Marketplace | Free |
| Sell templates (KOS takes 20% commission) | Per-transaction |
| Seller analytics dashboard | Included with seller account |
| Studio Name identity protection | Included |
| KYC verification (via Paddle) | One-time, free |

**Why sellers pay:** They earn. The commission only triggers when they make money.

### Tier 2 — Hosted KOS (Phase 3, 2027–2028)
| Plan | Price | For |
|------|-------|-----|
| Solo | Free | Personal, offline only |
| Team | $12/user/month | Teams needing sync + web access |
| Organisation | $30/user/month | Full admin, SSO, audit logs |
| Enterprise | Custom | Custom deployment, SLA, dedicated support |

**PPP adjustment:** Prices scaled to Bands A–D (30%–100% of base price) by detected region at checkout.

### Tier 3 — Consulting / Implementation (Phase 1+, Now)
| Service | Price |
|---------|-------|
| Domain Template Pack (10 custom templates) | $1,500–$5,000 |
| Full Vault Implementation (setup + training) | $3,000–$15,000 |
| Ongoing support retainer | $500–$2,000/month |
| Custom KOS extension development | $150–$300/hour |

## Rationale Deep Dive

**Why not charge for the base templates?**

The base templates ARE the product in the eyes of users evaluating KOS. Charging for them creates a paywall before a user can assess value. Every successful developer tool that tried this (early Atlassian, LogMeIn) eventually had to make the basic tier free anyway. Better to do it upfront and build trust.

**Why 20% marketplace commission, not 30%?**

Apple and Google charge 30% on digital goods and face constant developer resentment. Paddle (our merchant of record) charges ~5% + £0.50 per transaction. At 20% gross, sellers keep 75%+ of revenue after fees. This is materially better than alternatives and eliminates the resentment dynamic.

**Why start with consulting revenue before marketplace?**

Consulting revenue is available now, requires no software development, and funds Phase 2 development. It also generates real-world template requirements that make the marketplace more valuable when it launches.

## Risk Register

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|-----------|
| Community forks free tier to compete | Low | Medium | Build network effects (marketplace, hosted, community) that are hard to replicate |
| Marketplace never reaches critical mass | Medium | High | Seed with 20 high-quality first-party templates before opening to sellers |
| Enterprise SaaS requires more engineering than expected | Medium | High | Phase 3 is optional — Phase 1 + 2 are sufficient for sustainable operation |
| Pricing seen as exploitative | Low | High | Publish pricing rationale publicly; this decision log will be public |

## Connected Frames

| Frame | Type | Relationship |
|-------|------|--------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S10-ResearchNote-OpenSourceBusinessModel\|🔬 Open Source Business Model]] | Research Note | Evidence base for this decision |
| [[S12-ProjectBrief-KOSMarketplace\|📋 KOS Marketplace Project]] | Project Brief | Implements this pricing decision |
| [[S29-MeetingMinutes-MarketplaceDesign\|📝 Marketplace Design Meeting]] | Meeting Minutes | Stakeholder review of this pricing model |

---
*KOS Sample 11 — Decision Log — KOS Pricing Strategy — Published 2026-03-24 — IMMUTABLE*
