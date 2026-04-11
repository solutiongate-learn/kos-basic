# KOS Ecosystem Architecture

> Version 1.0 | March 2026

---

## The Four Layers

```
LAYER 0 — Open Source Core (GitHub)
  KF schema · 5 base templates · Scripts · Docs
  Free forever. No account. No internet.
        │
        ▼
LAYER 1 — Local Vault (User's Machine)
  Obsidian / VS Code / any text editor
  All knowledge stays on device.
        │
        ▼ (optional — user choice)
LAYER 2 — Marketplace Portal (Web)
  Template store · Seller Studio · Buyer Dashboard
  Commission-based. Paddle payments. Regional pricing.
        │
        ▼ (opt-in only)
LAYER 3 — Knowledge Commons (Global)
  Anonymised search index of published frames worldwide.
  No authorship exposed. No PII transmitted.
```

---

## Template Distribution Model

### Free (GitHub — no account required)
- T01 Research Note
- T02 Project Brief
- T03 Decision Log
- T04 Meeting Minutes
- T05 Task

### Freemium (Portal — registration required)
- T06 Survey Master + T07 Survey Question
- T08 Learning Note
- T09 Daily Journal
- T10 Academic Reference

### Paid — Official KOS Templates
- Domain Packs: Healthcare, Legal, Education, Agritech, NGO/Development
- Vertical Bundles: Clinical Researcher, Contract Lawyer, PhD Research

### Paid — Seller Templates
- Any KOS-registered seller may publish templates derived from base templates
- Priced by seller. KOS earns 15–30% commission per sale.
- Seller identity is never revealed to buyers.

---

## Two-Sided Marketplace

```
BUYER                          KOS PORTAL                    SELLER
──────                         ──────────                    ──────
Browse templates       →       Template Store         ←      Upload template
                                    │
Preview YAML fields    →       Validation Engine       ←      YAML + sample file
                                    │
Purchase via Paddle    →       Commission split               Human review
                                    │
Download .zip          ←       Fulfillment                   Seller earns 70–85%
                                    │
Rate (anonymous)       →       Ratings aggregated     →      Seller sees avg. rating only
```

No buyer-seller contact. All communication through KOS. Both sides are anonymous to each other.

---

## Seller Anonymity System

Sellers register with:
- Real legal name + tax ID (held by Paddle, never in KOS database)
- A **Studio Name** (public pseudonym — e.g., "MedKnow Templates", "LexFrame Studio")

Buyers see:
- Studio Name
- Template name, version, rating, download count
- Base template ancestry (e.g., "Derived from KF-ResearchNote v1.0")

Buyers **never** see:
- Seller's real name or contact details
- Which other buyers purchased the same template
- Seller's country, background, or credentials (only Studio Name)

---

## Commission Structure

| Seller Tier | Seller Gets | KOS Gets | Qualification |
|-------------|-------------|----------|---------------|
| New seller | 70% | 30% | First 12 months or <$2,000 revenue |
| Established | 75% | 25% | >$2,000 lifetime or >12 months active |
| Volume | 80% | 20% | >$5,000 in any rolling 3 months |
| KOS Certified | 77% | 23% | Passed KOS Certification ($199/year) |
| Institutional | 85% | 15% | Signed partner agreement, 10+ templates |

---

## Knowledge Commons — Opt-In Search

When a user opts in a frame:

1. `kf-author` → replaced with `SHA-256(user-id + device-salt + frame-id)`
2. Any names/emails in body → replaced with `[REDACTED]` by local NER model
3. Anonymised frame → encrypted in transit (TLS 1.3) and at rest (AES-256)
4. Indexed for: full-text search, semantic search, citation graph traversal
5. User may withdraw any frame from the Commons at any time

Search capabilities (Phase 4+):
- Full-text search (Meilisearch)
- Semantic / meaning-based search (Qdrant + sentence-transformers)
- Citation graph: "find all frames citing Nakamoto 2008"
- Domain-filtered, tag-faceted results
- "Similar frames" given a user's own frame

---

## Additional Ecosystem Features (Roadmap)

| Feature | What it does |
|---------|-------------|
| Template Bounty Board | Organisations post requirements; sellers compete to build; KOS earns 10% of bounty |
| Workflow Packs | Multi-template bundles encoding end-to-end processes (e.g., Clinical Admission Workflow) |
| AI Template Generator | Plain-language description → draft YAML schema → seller reviews → publishes |
| Knowledge Grants | 5% of commission revenue funds free templates for underserved domains |
| Federated Vault Network | Trusted organisations share published frames within a controlled federation |
| Template Rental / Trial | 30-day trial at 20% of price; credited on purchase |
| Affiliate Programme | Referrers earn 15% of referred sales |
| Sector Certification | Domain-expert-reviewed quality mark ($99/template) |

---

## Privacy Levels

| Level | Name | What leaves the device |
|-------|------|----------------------|
| 0 | Fully private | Nothing |
| 1 | Portal registered | Email (held by Paddle) |
| 2 | Anonymous contributor | Anonymised frame content |
| 3 | Attributed contributor | Content + chosen display name |
| 4 | Seller | Templates + Studio Name |

Default is Level 0. Users explicitly opt up — never down involuntarily.

---

## Phase Roadmap

| Phase | Timeline | Key Milestone |
|-------|----------|--------------|
| 1 | Now – Month 6 | GitHub launch + Gumroad store. First paying customer. |
| 2 | Month 6–18 | Portal live. 10 sellers. 1,000 registered users. $10K GMV. |
| 3 | Month 18–30 | Mobile app (capture-only). iOS + Android. 5,000 installs. |
| 4 | Month 30–42 | Knowledge Commons search live. First federation. $100K GMV run rate. |
| 5 | Month 42+ | Hosted sync tier. Enterprise contracts. Financially self-sustaining. |

---

*ECOSYSTEM.md — KOS Foundation — Version 1.0 — March 2026*
