---
kf-id: "KF-DL24-1003260015"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "decision-log"
kf-template-version: "1.0.0"

kf-title: "Decision: Vector Search Implementation for KOS Knowledge Commons"
kf-created: "2026-03-26T14:00:00Z"
kf-published: null
kf-author: "sudhanshu"
kf-status: "draft"
kf-visibility: "shared"

kf-domain: "technology"
kf-category: "architecture"
kf-tags:
  - "#decision#search#vector-db"
  - "#kos#knowledge-commons#ai"
  - "#qdrant#meilisearch#embedding"
  - "#phase3#future#planned"

kf-links:
  - url: "https://qdrant.tech/documentation/"
    title: "Qdrant Vector Database Docs"
    type: "reference"
  - url: "https://www.meilisearch.com/docs"
    title: "Meilisearch Full-Text Search Docs"
    type: "reference"

kf-references:
  - "KF-RNlf15-1003260006"
  - "KF-PBr4Mw-7612038492"

kf-rating: null
kf-summary: "Decision on the search technology stack for the KOS Knowledge Commons — the opt-in anonymised search index enabling cross-vault knowledge discovery. Recommendation: Meilisearch for keyword search + Qdrant for semantic/vector search, running as a single Docker Compose stack."

kf-properties:
  decision-date: null
  decision-by: "Sudhanshu Singh (pending review)"
  decision-type: "technical"
  urgency: "low"
  risk-level: "medium"
  reversibility: "moderate"
  stakeholders:
    - "Sudhanshu Singh (decision maker)"
    - "KOS users (search experience)"
    - "Knowledge Commons contributors (privacy)"
  options-considered:
    - "Option A: Meilisearch only (keyword search)"
    - "Option B: Qdrant only (semantic search)"
    - "Option C: Meilisearch + Qdrant hybrid stack"
    - "Option D: Elasticsearch / OpenSearch"
    - "Option E: SQLite FTS5 (ultra-lightweight)"
  chosen-option: "Option C: Meilisearch + Qdrant hybrid"
  rationale: "Hybrid delivers both immediate keyword search (fast, familiar) and semantic search (find conceptually related frames even with different vocabulary). Meilisearch is simpler and faster for exact match; Qdrant handles the embedding vectors for conceptual similarity."
  implementation-owner: "Sudhanshu Singh"
  review-date: "2026-09-01"
  success-metric: "Sub-200ms search latency for keyword; sub-500ms for semantic search across 10,000 frames"
  related-decisions:
    - "KF-DLg9Pq-1290384756"
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Decision Log — Vector Search for KOS Knowledge Commons
> **Architecture context:** [[S15-ResearchNote-LocalFirstSoftware|🔬 Local-First Principles]]
> **Project context:** [[S12-ProjectBrief-KOSMarketplace|📋 KOS Marketplace]] (search powers discovery)
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Decision Summary

> **Decision (Draft):** The KOS Knowledge Commons search layer will use a dual-engine stack: **Meilisearch** for keyword and faceted search, **Qdrant** for vector/semantic search. Both run locally in Phase 1 and as a shared hosted service in Phase 3.

**Note:** This decision is currently in draft — final architecture review pending before implementation.

## Why Search Is Critical

A single vault of 500 frames is manageable with tags and folders. A shared Knowledge Commons with 50,000 frames across 1,000 vaults needs search.

The goal is to let a nurse in India find a Clinical Note written by a nurse in Kenya who faced the same case — without either knowing the other exists, and without either sharing personally identifiable information.

## Option Analysis

### Option A: Meilisearch Only
- **Pros:** Simple, fast, excellent developer experience, open-source, self-hosted, typo-tolerant keyword search
- **Cons:** Cannot find semantically similar content ("beta blocker dosage" won't find a frame tagged "antihypertensive medication management")
- **Best for:** Vault sizes under 5,000 frames with consistent tagging

### Option B: Qdrant Only
- **Pros:** State-of-the-art semantic search; finds conceptually related frames regardless of exact vocabulary; handles medical synonyms, domain jargon
- **Cons:** Requires embedding model (adds latency + complexity); exact keyword match is less precise
- **Best for:** Large cross-domain vaults where vocabulary varies

### Option C: Meilisearch + Qdrant (Recommended)
- **Pros:** Best of both — fast keyword search for known queries, semantic search for exploratory queries; results can be merged and ranked
- **Cons:** More complex to operate; two systems to maintain
- **Implementation:** Indexing pipeline writes to both simultaneously; query router decides which engine to use based on query type

### Option D: Elasticsearch / OpenSearch
- **Pros:** Industry standard, very mature
- **Cons:** Heavyweight (1–2 GB RAM minimum), complex setup, overkill for KOS Phase 1 scale
- **Verdict:** Eliminated — too heavy for community self-hosted deployments

### Option E: SQLite FTS5
- **Pros:** Zero dependencies, ships with Python, extremely fast for small datasets
- **Cons:** No semantic search, limited ranking sophistication, no faceted filtering
- **Verdict:** Already implemented in `search.py` as Phase 1 local search — not suitable for shared Knowledge Commons

## Recommended Architecture

```
User Query
    │
    ▼
Query Router (Python)
    ├─ Keyword queries → Meilisearch (typo-tolerant full-text)
    └─ Semantic queries → Qdrant (vector similarity)
                              │
                    Embedding Model
                    (sentence-transformers/
                     all-MiniLM-L6-v2)
                    Local or API call

Both results → Re-ranker → Top 10 results → User
```

## Privacy Architecture for Knowledge Commons

Before any frame is indexed:
1. `kf-author` is SHA-256 hashed (same author = same hash, but hash is irreversible)
2. NER (Named Entity Recognition) strips personal names, place names, phone numbers, emails
3. `kf-visibility` must be `public` or `knowledge-commons` — private frames are never indexed
4. `kf-id` is retained (for citation) but real file path is not exposed

## Connected Frames

| Frame | Type | Relationship |
|-------|------|--------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S15-ResearchNote-LocalFirstSoftware\|🔬 Local-First Principles]] | Research Note | Search must respect local-first constraints |
| [[S12-ProjectBrief-KOSMarketplace\|📋 KOS Marketplace Project]] | Project Brief | Search is the discovery mechanism for marketplace |
| [[S03-DecisionLog-ObsidianFrontend\|⚖️ Obsidian Decision]] | Decision Log | Related architecture decision |

---
*KOS Sample 17 — Decision Log — Vector Search — Draft 2026-03-26*
