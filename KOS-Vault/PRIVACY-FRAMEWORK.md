# KOS Privacy Framework

> Version 1.0 | March 2026 | Binding design specification

---

## Foundational Principle

**Local first. Share by choice. Never identified without consent.**

Every piece of knowledge in a KOS vault belongs to the person who created it. The default state is complete privacy: no network connections, no telemetry, no analytics. Users move up the privacy ladder only through explicit, informed, revocable choices.

---

## The Five Privacy Levels

```
LEVEL 0 — Fully Private (default)
  ┌─────────────────────────────────────────────┐
  │  Local vault. GitHub scripts. No network.   │
  │  Zero data leaves the device. Ever.         │
  └─────────────────────────────────────────────┘

LEVEL 1 — Portal Registered
  ┌─────────────────────────────────────────────┐
  │  User creates a portal account.             │
  │  Email → held by Paddle (payment processor) │
  │  Not in KOS application database.           │
  │  Vault content: still 100% local.           │
  └─────────────────────────────────────────────┘

LEVEL 2 — Anonymous Commons Contributor
  ┌─────────────────────────────────────────────┐
  │  User opts individual frames into Commons.  │
  │  kf-author → SHA-256 hash (pseudonymous)    │
  │  Body text → NER-based PII redaction        │
  │  Frame content searchable. Author unknown.  │
  └─────────────────────────────────────────────┘

LEVEL 3 — Attributed Contributor
  ┌─────────────────────────────────────────────┐
  │  User chooses a display name.               │
  │  Selected frames show display name only.    │
  │  Email / real identity never exposed.       │
  └─────────────────────────────────────────────┘

LEVEL 4 — Seller
  ┌─────────────────────────────────────────────┐
  │  Full KYC held by Paddle (not KOS DB).      │
  │  Studio Name shown publicly.                │
  │  Real identity: KOS Finance only.           │
  │  Buyers never know who the seller is.       │
  └─────────────────────────────────────────────┘
```

Users may move from Level 0 to Level 4 and back. Moving back to Level 0 deactivates portal account and removes all frames from the Commons (within 24 hours).

---

## Anonymisation Pipeline (Level 2)

When a user opts a frame into the Knowledge Commons, the following transformation runs **locally on the user's device** before any data is transmitted:

### Step 1 — Author hash
```
kf-author-hash = SHA-256( user_id + device_salt + frame_id )
```
The original `kf-author` field is removed from the transmitted copy. The hash is reproducible (so the same author's frames are linkable in the citation graph) but not reversible (the real user_id cannot be reconstructed without the device_salt, which never leaves the device).

### Step 2 — Body PII redaction
A local Named Entity Recognition (NER) model identifies and replaces:
- Personal names → `[PERSON]`
- Email addresses → `[EMAIL]`
- Phone numbers → `[PHONE]`
- Physical addresses → `[ADDRESS]`
- Organisation names → `[ORG]` (if the user chose to redact)

The NER model runs offline. No body text is transmitted before redaction is complete.

### Step 3 — Metadata stripping
The following fields are stripped entirely before transmission:
- `kf-author` (replaced by hash)
- Any field under `kf-properties` that contains a value matching a PII pattern

### Step 4 — Transmission
- TLS 1.3 in transit
- AES-256 at rest on KOS servers
- Frame stored in anonymised index only — the original is never transmitted

### Step 5 — Indexing
Indexed fields: `kf-title`, `kf-summary`, `kf-tags`, `kf-domain`, `kf-category`, `kf-template`, `kf-references[]`, body text (post-redaction).

Not indexed: `kf-author-hash` (used for graph traversal only, never in search results), `kf-hash`, `kf-id` (used internally, not exposed in search).

---

## Seller Identity Protection

### What Paddle holds (payment processor — not KOS)
- Legal name
- Tax ID / VAT number
- Bank account details for payouts
- Country of residence

### What KOS holds internally (encrypted, access-controlled)
- Mapping: Paddle seller ID ↔ Studio Name
- Studio Name registration date
- Commission tier

### What KOS holds publicly (on the portal)
- Studio Name
- Templates published
- Aggregate ratings and download counts

### Access controls on private seller data
| Who | Can access | Purpose |
|-----|-----------|---------|
| KOS Finance team | Paddle seller ID | Commission calculation |
| KOS Support | Studio Name only | Dispute resolution |
| KOS Legal | Full Paddle record | Legal compliance only — with written justification |
| KOS Engineering | Nothing | No access to seller identity |
| Buyers | Studio Name only | Template attribution |
| Other sellers | Nothing | |

Access to seller identity data requires approval from two senior KOS staff and is logged in an immutable audit trail.

---

## Buyer Privacy

### What KOS never does
- Track which templates a buyer has downloaded beyond what is needed for re-download support
- Show a buyer's purchase history to sellers
- Sell, share, or rent buyer email addresses to any third party
- Use buyer behaviour data to train commercial AI models without explicit opt-in
- Retain payment card details (all card data held by Paddle)
- Log search queries beyond the current session
- Use tracking pixels, browser fingerprinting, or cross-site cookies

### What KOS does (minimum necessary)
- Record purchase completion (template ID, timestamp, Paddle transaction ID) for re-download support and refund processing
- Store the buyer's email in Paddle for receipt delivery
- Send one post-purchase rating prompt 30 days after purchase (one-time; not a marketing list)

---

## Rating System Anonymity

Both buyer and seller ratings are anonymous to each other:

- **Buyer anonymity from seller**: The seller sees aggregate rating distribution (e.g., "4.7/5 from 83 ratings") but never sees individual buyer identities or their specific rating.
- **Review text moderation**: Any written review text is moderated by KOS before display. Reviews are shown on the template page without any buyer identifier.
- **Seller anonymity from buyer context**: The buyer may leave a comment. The seller never knows which of their buyers left which comment.

---

## Data Retention & Deletion

| Data type | Retention period | Deletion on user request |
|-----------|-----------------|-------------------------|
| Portal account email | Active account + 90 days | Within 7 days |
| Purchase records | 7 years (tax compliance) | Cannot delete — legal hold; can anonymise on request |
| Commons frames | Until user withdraws | Within 24 hours of withdrawal |
| Search query logs | Not retained (session only) | N/A |
| Seller identity (Paddle) | Seller active period + 7 years | Per Paddle's policy |
| Audit logs (admin actions) | 5 years | Cannot delete — security requirement |

---

## Commitment to AI Training

KOS commits explicitly:

> **KOS will not use any user frame content, purchase history, or search queries to train, fine-tune, or improve any AI or machine learning model without explicit per-user, per-dataset, revocable written consent.**

This applies to both KOS's own AI features and to any third-party AI services KOS may use for infrastructure (e.g., spam detection, moderation). Third-party AI vendors are contractually prohibited from training on KOS user data.

---

## Open-Source Auditability

The anonymisation pipeline code — Steps 1 through 4 above — is open-source and published in the KOS GitHub repository. Any user or security researcher may audit the code that runs on their device before opting frames into the Commons. This is the technical proof of the privacy promises made in this document.

---

*PRIVACY-FRAMEWORK.md — KOS Foundation — Version 1.0 — March 2026 — Binding design specification*
