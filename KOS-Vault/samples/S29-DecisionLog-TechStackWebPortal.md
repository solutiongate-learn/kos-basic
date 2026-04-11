---
kf-id: "KF-DLweb29-1003260021"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "decision-log"
kf-template-version: "1.0.0"

kf-title: "Decision: Technology Stack for KOS Web Portal (Phase 3)"
kf-created: "2026-03-25T16:00:00Z"
kf-published: null
kf-author: "sudhanshu"
kf-status: "draft"
kf-visibility: "shared"

kf-domain: "technology"
kf-category: "architecture"
kf-tags:
  - "#decision#tech-stack#web-portal"
  - "#nextjs#supabase#vercel"
  - "#phase3#architecture#kos"
  - "#frontend#backend#database"

kf-links:
  - url: "https://nextjs.org"
    title: "Next.js"
    type: "reference"
  - url: "https://supabase.com"
    title: "Supabase"
    type: "reference"
  - url: "https://vercel.com"
    title: "Vercel"
    type: "reference"

kf-references:
  - "KF-DL24-1003260015"
  - "KF-PBmkt-1003260003"
  - "KF-RNlf15-1003260006"

kf-rating: null
kf-summary: "Architecture decision for KOS Web Portal (kos.io) — the Phase 3 hosted platform. Decision: Next.js 14 (App Router) + Supabase (auth + Postgres + storage) + Vercel (hosting) + Meilisearch (search) + Paddle (payments). Rationale: developer-first stack, generous free tiers, strong open-source ecosystem alignment, rapid time-to-market."

kf-properties:
  decision-status: "draft"
  decision-date: null
  decided-by: "Sudhanshu Singh"
  review-date: "2026-09-01"
  options-considered: 4
  reversibility: "medium"
  impact: "high"
  stakeholders:
    - "KOS Core Team"
    - "Future contributors"
  constraints:
    - "Solo developer initially — minimal devops overhead"
    - "Open-source alignment preferred"
    - "Must handle 10K concurrent users without re-architecture"
    - "GDPR compliant (EU data residency option required)"
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Decision Log — KOS Web Portal Tech Stack
> **Builds on:** [[S17-DecisionLog-VectorSearchKOS|⚖️ Vector Search Decision]] (search stack already decided)
> **Enables:** [[S12-ProjectBrief-KOSMarketplace|📋 KOS Marketplace]] (web portal = marketplace home)
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Decision Summary

**Chosen stack:** Next.js 14 + Supabase + Vercel + Meilisearch + Paddle

This is the technology architecture for `kos.io` — the web portal that will host the KOS Marketplace, Knowledge Commons, and hosted SaaS offering in Phase 3 (Q4 2026+).

---

## Options Considered

### Option A — Next.js + Supabase + Vercel ✅ CHOSEN

| Layer | Technology | Cost (starter) | Notes |
|-------|-----------|----------------|-------|
| Frontend | Next.js 14 (App Router) | Free | React-based, SSR/SSG, excellent DX |
| Backend API | Next.js API Routes + Edge Functions | Free | Co-located with frontend |
| Database | Supabase (Postgres) | Free 500MB | Row-level security, realtime, backups |
| Auth | Supabase Auth | Free 50K MAU | Email, OAuth (GitHub, Google) |
| File storage | Supabase Storage | Free 1GB | Template file hosting |
| Search | Meilisearch (self-hosted or Cloud) | $30/mo | Already decided in S17 |
| Payments | Paddle | 5% per transaction | Already decided in S27 |
| Hosting | Vercel | Free (hobby) → $20/mo (pro) | 100GB bandwidth free |
| Email | Resend | Free 3K emails/mo | Transactional email |
| CDN | Vercel Edge Network | Included | Global distribution |

**Total Phase 3 MVP cost:** ~$50/month (Meilisearch Cloud) until revenue scales.

**Why this wins:**
- Supabase is "the open source Firebase" — reduces backend engineering by 80%
- Next.js + Vercel is the fastest path to a production web app for a solo developer
- Supabase has EU region (Frankfurt) — GDPR compliance from day 1
- Both Supabase and Next.js are open source (can self-host if pricing changes)
- Strong community support — any contributor can get started quickly

---

### Option B — Django + PostgreSQL + AWS

**Pros:** Mature ecosystem, Django ORM is excellent, AWS is industry standard.
**Cons:** Significant devops overhead for solo developer; AWS costs unpredictable at scale; slower development velocity; PostgreSQL setup requires DBA knowledge.
**Verdict:** Rejected — over-engineered for Phase 3 MVP. Revisit if team grows to 3+ engineers.

---

### Option C — Ruby on Rails + Heroku

**Pros:** Convention over configuration, fastest CRUD development, Heroku's simplicity.
**Cons:** Heroku removed free tier in 2022; Rails has declining mindshare; less relevant for a developer-first product targeting the Obsidian/PKM community (who expect TypeScript/Python, not Ruby).
**Verdict:** Rejected — community alignment and cost.

---

### Option D — SvelteKit + PocketBase

**Pros:** Lightweight, fast, PocketBase is a single-binary backend.
**Cons:** Smaller ecosystem, fewer contributors familiar with Svelte; PocketBase is early-stage; less mature auth and storage solutions.
**Verdict:** Rejected for Phase 3. Interesting option for a lightweight portal in Phase 4. May revisit.

---

## Architecture Diagram

```
User Browser
    │
    ▼
Vercel Edge Network (global CDN)
    │
    ▼
Next.js 14 App (App Router)
    ├── /marketplace       → Browse + search templates
    ├── /frame/{kf-id}     → Public Knowledge Frame viewer
    ├── /dashboard         → Seller/buyer analytics
    ├── /commons           → Knowledge Commons search
    └── /api               → REST + webhook endpoints
         │
         ├──── Supabase Postgres (user data, listings, transactions)
         ├──── Supabase Storage (template files, sample vaults)
         ├──── Supabase Auth (GitHub OAuth, email magic link)
         ├──── Meilisearch (full-text + semantic search)
         └──── Paddle (payment processing, subscriptions)
```

---

## Data Architecture

### Core Tables (Supabase Postgres)

```sql
-- Users
users (id, email, github_username, tier, created_at)

-- Knowledge Frame public registry
kf_registry (kf_id, kf_hash, kf_title, kf_author,
             kf_domain, kf_template, published_at, visibility)

-- Marketplace listings
marketplace_listings (id, seller_id, template_name,
                      domain, price, downloads, rating)

-- Transactions
transactions (id, buyer_id, listing_id, amount,
              kos_commission, paddle_fee, seller_net, created_at)
```

---

## Local-First Compatibility

**Critical constraint:** The KOS Web Portal must NEVER require connectivity for core knowledge work. The portal is for discovery, sharing, and purchasing — not for daily knowledge capture.

This aligns with the Local-First Software principles (S15): the vault on the user's device is always the canonical source. The portal is a window into what users choose to make public.

---

## Risk Register

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|-----------|
| Supabase pricing changes | Low | Medium | Supabase is open-source; can self-host |
| Vercel bandwidth costs at scale | Medium | Low | $20 Pro plan = 1TB bandwidth |
| Next.js breaking changes | Low | Medium | Pin to Next.js 14 until Phase 4 |
| Meilisearch self-host complexity | Medium | Low | Use Meilisearch Cloud at $30/mo |

---

## Connected Frames

| Frame | Type | Relationship |
|-------|------|-------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S17-DecisionLog-VectorSearchKOS\|⚖️ Vector Search Decision]] | Decision Log | Search layer already decided |
| [[S12-ProjectBrief-KOSMarketplace\|📋 KOS Marketplace]] | Project Brief | Web portal = marketplace infrastructure |
| [[S15-ResearchNote-LocalFirstSoftware\|🔬 Local-First Software]] | Research Note | Compatibility constraint |
| [[S03-DecisionLog-ObsidianFrontend\|⚖️ Obsidian Frontend Decision]] | Decision Log | Prior architecture decision |

> [!tip] ➕ Create a Technical RFC for Each Layer
> For each component (Supabase schema, Next.js routes, Meilisearch index config), create a dedicated **KF-ResearchNote** or **KF-DecisionLog** with:
> - `kf-parent-id: "KF-DLweb29-1003260021"`
> - `kf-template: "decision-log"`
> This builds a traceable architecture decision record (ADR) for the entire KOS platform.

---
*KOS Sample 29 — Decision Log — Web Portal Tech Stack — Draft 2026-03-25*
