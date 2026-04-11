---
kf-id: "KF-REFkl16-1003260007"
kf-hash: "sha256:e6a1b2c3d4f5e6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1"
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "academic-reference"
kf-template-version: "1.0.0"

kf-title: "Kleppmann et al. (2019) — Local-First Software: You Own Your Data, In Spite of the Cloud"
kf-created: "2026-03-19T09:00:00Z"
kf-published: "2026-03-19T11:00:00Z"
kf-author: "sudhanshu"
kf-status: "published"
kf-visibility: "public"

kf-domain: "technology"
kf-category: "architecture"
kf-tags:
  - "#academic#local-first#crdt"
  - "#data-sovereignty#collaboration#distributed"
  - "#kos#research#foundation"
  - "#ink-and-switch#published#2019"

kf-links:
  - url: "https://www.inkandswitch.com/local-first/"
    title: "Full paper — Ink & Switch (2019)"
    type: "primary"
  - url: "https://dl.acm.org/doi/10.1145/3359591.3359737"
    title: "ACM Digital Library listing"
    type: "doi"

kf-references:
  - "KF-RNlf15-1003260006"
  - "KF-RNx7Km-4823901765"

kf-rating: 10
kf-summary: "Kleppmann et al. define 7 ideals for local-first software and demonstrate CRDTs as the technical mechanism for conflict-free collaboration without a central server. Primary academic source validating KOS's local-first architectural commitment."

kf-properties:
  authors: ["Martin Kleppmann", "Adam Wiggins", "Peter van Hardenberg", "Mark McGranaghan"]
  year: 2019
  venue: "ACM SPLASH 2019 (Onward! Essays)"
  doi: "10.1145/3359591.3359737"
  open-access: true
  citation-count: 400
  citation-format-apa: "Kleppmann, M., Wiggins, A., van Hardenberg, P., & McGranaghan, M. (2019). Local-first software: You own your data, in spite of the cloud. In Proceedings of the 2019 ACM SIGPLAN International Symposium on New Ideas, New Paradigms, and Reflections on Programming and Software (pp. 154–178)."
  citation-format-bibtex: "@inproceedings{kleppmann2019local, title={Local-first software: You own your data, in spite of the cloud}, author={Kleppmann, Martin and Wiggins, Adam and van Hardenberg, Peter and McGranaghan, Mark}, booktitle={SPLASH 2019}, year={2019}}"
  key-arguments:
    - "The cloud has made collaboration easy but data ownership difficult"
    - "CRDTs enable conflict-free merging without central coordination"
    - "7 ideals define a spectrum from cloud-only to fully local"
    - "Automerge library implements practical CRDT for JSON documents"
  relevance-to-kos:
    - "Validates KOS Phase 1 architecture (local, offline, portable)"
    - "Provides CRDT roadmap for KOS Phase 3 real-time collaboration"
    - "Automerge is the most likely sync layer for KOS teams"
  limitations:
    - "CRDTs add significant implementation complexity"
    - "Some KOS data structures (YAML frontmatter) require careful CRDT design"
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Academic Reference — Kleppmann et al. (2019)
> **Applied in:** [[S15-ResearchNote-LocalFirstSoftware|🔬 Local-First Software Research]]
> **See also:** [[S09-AcademicReference-Nakamoto2008|📚 Nakamoto 2008]] (content addressing)
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Citation

> Kleppmann, M., Wiggins, A., van Hardenberg, P., & McGranaghan, M. (2019). **Local-first software: You own your data, in spite of the cloud.** In *Proceedings of the 2019 ACM SIGPLAN International Symposium on New Ideas, New Paradigms, and Reflections on Programming and Software* (pp. 154–178). https://doi.org/10.1145/3359591.3359737

**Open access:** https://www.inkandswitch.com/local-first/

## Core Argument

The paper argues that current cloud applications make a fundamentally bad trade: they gain collaboration and multi-device sync by surrendering data ownership, longevity, and privacy. The authors propose that CRDTs (Conflict-free Replicated Data Types) can provide the collaboration benefits without the ownership sacrifice.

## What Are CRDTs?

A CRDT is a data structure designed so that any two replicas can be merged automatically without conflicts, regardless of which changes happened in what order. Two people editing the same document offline, then merging — the CRDT resolves all conflicts deterministically, without a server arbitrating.

**KOS relevance:** In Phase 3, each Knowledge Frame could be a CRDT document. Two clinicians at the same hospital editing the same Clinical Note on different devices would see their changes merged seamlessly when they reconnect to the shared local network — no server required.

## The 7 Ideals (abbreviated)

1. **Fast** — No network round-trips for basic operations
2. **Multi-device** — Your work is everywhere you are
3. **Offline** — Works on a plane, in a basement, in a hospital with no WiFi
4. **Collaboration** — Multiple people, same document, no conflicts
5. **Longevity** — Accessible in 50 years without the original app
6. **Privacy** — You choose what to share and with whom
7. **User control** — You can see, export, and delete your data

## Key Quote

> "We want to help developers make apps that are good citizens of the local-first world: apps where the data is yours, where collaboration is seamless, and where you're not at the mercy of a company's pricing decisions or business model changes."

## Connected Frames

| Frame | Type | Relationship |
|-------|------|--------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S15-ResearchNote-LocalFirstSoftware\|🔬 Local-First Software Research]] | Research Note | KOS application of this paper's principles |
| [[S09-AcademicReference-Nakamoto2008\|📚 Nakamoto 2008]] | Academic Reference | Companion foundational reference (content addressing) |

---
*KOS Sample 16 — Academic Reference — Kleppmann 2019 — Published 2026-03-19 — IMMUTABLE*
