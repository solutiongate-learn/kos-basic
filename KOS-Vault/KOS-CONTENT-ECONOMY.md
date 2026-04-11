# KOS Content Economy

*How knowledge creators buy, sell, share, like, follow, and subscribe within the Knowledge Operating System*

Version 1.0.0 — March 2026

---

## The Creator-First Principle

KOS is built on a single conviction: **the people who create knowledge should benefit from it**. Not just through reputation — though that matters — but economically, proportionally, and verifiably. Every architectural decision in the content economy flows from this principle.

Consultants, teachers, researchers, practitioners, and domain experts are not secondary users of KOS. They are the production engine. The platform exists to give them infrastructure, audience, and compensation so they can focus on what they do best: creating high-quality domain knowledge.

---

## Part 1: What Creators Can Do

### Select and Use Available Content

Every creator can browse the KOS frame graph and select any publicly licensed frame as a foundation for their own work. This means:

- Taking a concept frame and adding a domain-specific worked example
- Combining a technique guide with original code, a real dataset, and a case study
- Assembling existing Foundation frames into a new Learning Path for a specific audience
- Translating a frame into another language or adapting it for a different cultural context
- Extending a frame with new evidence, updated methods, or contemporary case studies

**Lineage is tracked.** When a creator builds on existing frames, the `kf-chain` field records the ancestor frame IDs. The `kf-contributors` field records every contributor's role and Shapley weight. Attribution is automatic and permanent — it cannot be removed or forged.

### Create Original Content

Creators can build entirely from scratch using KOS templates:

| Content type | Template | Examples |
|-------------|----------|---------|
| Concept | KF-ConceptExplainer | Original definition, principle, framework |
| Technique | KF-TechniqueGuide | Method, algorithm, procedure, heuristic |
| Code | KF-Implementation | Python/R/SQL notebook, working code with data |
| Comparison | KF-Comparison | Tool A vs Tool B, Method X vs Method Y |
| Case study | KF-TechniqueGuide (branch: case-study) | Real-world application with data and outcome |
| Glossary | KF-GlossaryTerm | Precise domain vocabulary |
| Learning Path | KF-LearningPath | Curated curriculum for a specific audience and goal |
| Dataset | (attachment to Implementation frame) | Open-licensed or original data |
| Notebook | (attachment to Implementation frame) | Jupyter/RMarkdown/Quarto |
| Tool | (attachment, kf-tool-use: true) | Reusable function, script, or app |

### Compose and Remix

The most powerful creative act in KOS is **composition**: combining existing frames, original frames, external data, code, and other outputs into a new product.

A consultant might:
1. Take 5 Foundation frames (free, shared from KOS Commons)
2. Add 3 original technique guides (their proprietary methodology)
3. Add 2 implementation notebooks (working code with client-anonymised data)
4. Add a case study from their own practice
5. Package all of this as a Learning Path: "Operational Analytics for Manufacturing"
6. Offer it as a premium subscription to manufacturing professionals

The result is a composite product. The 5 foundation frames retain their original `cc-by-4.0` license and attribution. The consultant's 3 technique guides carry their own license. The notebooks can be `mit` (code) or `kos-premium` (premium content). The Learning Path is the creator's product — they set the price, the subscription terms, and the audience.

---

## Part 2: Commerce Modes

### Buy

One-time purchase of a specific content item. The buyer gets permanent access to that item at the version they purchased. If the creator publishes a new version, the buyer can upgrade (optional, may have an upgrade price).

**What can be purchased:**
- Individual premium frames (technique guides, implementations, case studies)
- Dataset packages (curated, clean, documented data with usage rights)
- Code libraries and tool packages (reusable, tested implementations)
- Learning Path bundles (full curriculum as a single purchase)
- Certification assessments (one-time fee for credentialling)

**Revenue split:** 70% creator / 30% platform (same as premium content — this is the standard split)

### Sell

Creators list their content in the KOS Marketplace. The platform handles:
- Discovery (search, recommendations, related content)
- Payment processing
- License delivery and access control
- Revenue distribution (automatic, within 30 days)
- Refund policy enforcement

**Pricing options available to creators:**
- Fixed price (e.g., $29 for a Learning Path bundle)
- Pay-what-you-want with a minimum floor (e.g., $0–$49, minimum $5)
- Subscription (monthly or annual — see below)
- Free with optional tip (community-supported content)
- Institutional licence (bulk pricing for organisations — negotiated via platform)

### Share

Sharing is the growth engine. Every piece of shared content expands the KOS network and the creator's audience.

**Share modes:**
- **Public share:** Frame is visible to anyone with the URL; included in search results
- **Link share:** Frame is visible to anyone with the specific link (not in public search)
- **Community share:** Frame is visible to all members of a specific Cluster or Organisation
- **Private share:** Frame is shared with a specific named person (by email or username)

**What travels with a shared frame:**
- `kf-id` and `kf-hash` — so the recipient can verify integrity
- Author attribution — always preserved
- License terms — always visible
- A "Follow Author" and "Subscribe" prompt — the social hook that converts viewers to followers

### Subscribe

Subscriptions create recurring revenue for creators and committed ongoing relationships with learners.

**Creator subscription types:**

| Type | What learners get | Creator benefit |
|------|------------------|-----------------|
| **Author channel subscription** | All new frames published by this creator | Recurring revenue; committed audience |
| **Domain subscription** | All new frames in a specific domain (from any creator) | Platform-managed; revenue pooled to domain contributors |
| **Learning Path subscription** | Ongoing access + updates to a Living Learning Path | Creator can evolve the path; subscribers receive updates |
| **Cohort subscription** | Time-bounded live learning experience with a creator | Highest-value; creator acts as facilitator + KOS as curriculum |
| **Tool/data subscription** | Ongoing access to maintained code libraries or datasets | SaaS-like for knowledge tools |

**Platform subscription tiers** (access to all creator content within tier):

| Tier | Price | Included |
|------|-------|---------|
| Free | $0 | All public Level 1–2 frames; like, follow, bookmark |
| Learner Pro | ~$19/mo | All premium Learning Paths; AI Tutor; certifications |
| Creator | ~$9/mo | Publishing tools; Author-Assistant AI; analytics; marketplace listing |
| Professional | ~$99/mo | Everything + API access; advanced analytics; bulk export |
| Team | ~$79/mo (up to 10) | Shared workspace; team paths; collaborative authoring |
| Enterprise | Custom | Private vault; SSO; white-label; dedicated support |
| Private Cloud | Custom | On-premise full stack; air-gapped option; custom models |

---

## Part 3: The Social Layer

Social signals are the nervous system of the content economy. They route attention, build reputation, and convert browsers into buyers.

### Like / Upvote

The lightest-weight signal. A single click on any frame.

- Feeds the `utility-score` (U) in the value formula V = αE + βU + γR + δO
- Surfaces popular content in discovery feeds
- Does NOT equal quality — popularity and epistemic quality are deliberately separate signals
- Available to all users including free tier

### Helpful

A stronger signal than a like. "This frame helped me understand X" or "I applied this technique and it worked."

- Higher weight in `utility-score` than a plain like
- Can include a brief text note (shown on the frame as a testimonial, with consent)
- Creates social proof for premium content
- Used by the Tutor agent to calibrate which explanations work best for which learner profiles

### Follow Author

A user follows a creator to see their new publications.

- Creator sees their follower count — a reputation and reach signal
- Followers receive notifications when the creator publishes new frames
- Following is free and public (by default; can be made private by the follower)
- High follower counts are surfaced in search results and creator profiles
- Follower count feeds the creator's `kf-author-id` reputation score

### Follow Domain

A user subscribes to updates in a subject domain.

- Notified when new frames are added to that domain
- Can filter by level, branch, or specific creator
- Platform uses domain follower counts to prioritise content commission and gap-filling

### Subscribe to Learning Path

A user enrols in a Learning Path to receive updates as it evolves.

- Learning Paths are living documents (`kf-status: active`, not `published`)
- When the creator adds frames or updates the path, subscribers are notified
- Free paths = free subscription; premium paths require payment
- Subscriber count is visible on the path — social proof for quality

### Subscribe to Creator

A user pays a monthly fee to access everything a creator publishes.

- Creator sets the monthly price (platform suggests benchmarks based on comparable creators)
- Subscriber gets all current frames + all future frames as long as subscription is active
- Creator receives 70% of subscription revenue
- Platform manages billing, access control, and churn analytics

### Bookmark

Private save. No network effect, but feeds the learner's personal knowledge graph.

- Bookmarks are local (Obsidian vault) and/or platform-synced
- Bookmark lists are private by default; shareable by the user
- High bookmark counts (anonymised) feed the `utility-score`

### Share

Distributing a frame or path to others.

- Share count is visible on frames (social proof)
- Sharing includes attribution and a link back to the original — organic growth mechanism
- "Shared via KOS" attribution creates brand awareness

---

## Part 4: Creator Profiles and Reputation

Every creator in KOS builds a public profile over time:

| Profile element | How it's built | What it unlocks |
|-----------------|---------------|-----------------|
| **Author ID** | Verified on first publish | Permanent attribution on all frames; revenue eligibility |
| **Follower count** | Users follow the author | Discovery ranking; platform promotion |
| **Frame count** | Total published frames | Visible expertise signal |
| **Domain expertise** | Frames published per domain | Domain-specific credibility |
| **Validation score** | % of frames validated by peers | Trust signal; unlocks higher visibility |
| **Shapley reputation** | Contribution to high-usage frames | Economic weight in value distribution |
| **Certification** | Certified Consultant / Educator badge | Platform verification of real-world credentials |

Creator profiles are portable. Because they are built on `kf-author-id` (hash-based), a creator's reputation travels with them across any KOS deployment.

---

## Part 5: Organisational and Private Deployment

### Internal Marketplace (GCC / Enterprise)

Within a private KOS deployment, the buy/sell/share economy operates internally:

- Business units can purchase knowledge products from internal R&D teams
- Individual experts can sell specialist knowledge to other teams
- Internal subscriptions route budget from knowledge consumers to producers
- The platform tracks internal value flows — R&D can demonstrate economic impact of knowledge creation

### R&D Lab Knowledge Commercialisation

R&D labs often produce knowledge that has value beyond the lab — to business partners, regulators, or the public. KOS enables staged release:

1. Frame is created with `kf-visibility: private` (internal only)
2. After IP clearance, visibility changes to `kf-visibility: institutional` (partners only)
3. After publication embargo, visibility changes to `kf-visibility: premium` or `public`
4. The `kf-hash` anchors the content at each stage — proving the internal version predated any external publication

### Federated Marketplace

In Phase 4, independent KOS deployments can optionally federate their marketplaces — a GCC in India and a university in the UK can exchange frames, share revenue, and build cross-institutional learning paths, all without either party surrendering their data sovereignty. The `kf-hash` and `kf-author-id` are the cross-federation trust anchors.

---

## Part 6: Content License Framework

| License | Applies to | What it allows |
|---------|-----------|---------------|
| `cc-by-4.0` | Default for concept, theory, and educational frames | Free use with attribution; derivatives allowed |
| `cc-by-nc-4.0` | Non-commercial educational content | Free for personal/educational use; no commercial use without permission |
| `mit` | Code implementations | Full reuse, modification, and commercial use with attribution |
| `cc0` | Datasets and reference materials | Fully public domain; no restrictions |
| `kos-premium` | Premium paid content | Access only via purchase or subscription; no redistribution |
| `proprietary` | Private enterprise / R&D content | No external distribution; internal use only |
| `custom` | Any non-standard arrangement | Terms specified in frame body and linked agreement |

Mixed-license composites are supported. A Learning Path can contain cc-by frames, mit code frames, and kos-premium case studies — each frame carries its own license; the path-level license describes the composite terms.

---

*KOS-CONTENT-ECONOMY.md — KOS v1.0.0 — March 2026*
*Part of the Knowledge Operating System open project*
