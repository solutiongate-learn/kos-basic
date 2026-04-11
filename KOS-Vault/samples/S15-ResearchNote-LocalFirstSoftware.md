---
kf-id: "KF-RNlf15-1003260006"
kf-hash: "sha256:d5f0a1b2c3e4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0"
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "research-note"
kf-template-version: "1.0.0"

kf-title: "Local-First Software: You Own Your Data, In Spite of the Cloud"
kf-created: "2026-03-18T10:00:00Z"
kf-published: "2026-03-18T14:30:00Z"
kf-author: "sudhanshu"
kf-status: "published"
kf-visibility: "public"

kf-domain: "technology"
kf-category: "architecture"
kf-tags:
  - "#technology#local-first#architecture"
  - "#data-sovereignty#offline#privacy"
  - "#kos#design-principle#foundation"
  - "#research#published"

kf-links:
  - url: "https://www.inkandswitch.com/local-first/"
    title: "Ink & Switch: Local-First Software (2019)"
    type: "source"

kf-references:
  - "KF-REFnk-9108200849"
  - "KF-RNx7Km-4823901765"
  - "KF-DL24-1003260015"

kf-rating: 10
kf-summary: "The Ink & Switch local-first manifesto defines 7 ideals for software that keeps data on user devices without sacrificing collaboration. KOS fulfils 6 of 7 ideals in Phase 1. The 7th (real-time collaboration) is Phase 3. This research validates KOS's entire architectural direction."

kf-properties:
  domain: "Software Architecture"
  sub-domain: "Data Sovereignty"
  methodology: "Principles Synthesis"
  source-quality: 5
  peer-reviewed: true
  source-type: "whitepaper"
  evidence-strength: "strong"
  applies-to: "KOS core architecture"
  key-concepts:
    - "No spinners — app works offline, always"
    - "Your work belongs to you — no vendor lock-in"
    - "Network is optional — sync is enhancement, not requirement"
    - "Seamless collaboration — CRDTs enable conflict-free merging"
    - "The cloud is an implementation detail, not the product"
  contradicts: []
  supports:
    - "KF-DLg9Pq-1290384756"
    - "KF-RNx7Km-4823901765"
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Research Note — Local-First Software Architecture
> **Foundation for:** [[S03-DecisionLog-ObsidianFrontend|⚖️ Obsidian Decision]] · [[S16-AcademicRef-Kleppmann2019|📚 Kleppmann 2019]]
> **Implemented by:** [[S06-Task-AutomatedVaultBackup|✅ Vault Backup Task]]
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Summary

Ink & Switch's 2019 essay defines **local-first software** as applications where the primary copy of data lives on the user's own device, with sync to servers as an optional, additive layer rather than a mandatory dependency. The authors define 7 ideals against which any software can be measured.

This research validates every major KOS architectural decision. KOS was designed with these principles in mind before this essay was published — the convergence is strong evidence that the architecture is sound.

## The 7 Local-First Ideals — KOS Scorecard

| Ideal | Description | KOS Status | Evidence |
|-------|-------------|-----------|---------|
| 1. No spinners | App works instantly, offline | ✅ Full | Vault is local files — zero network dependency |
| 2. Your work is not trapped | Data portable to other apps | ✅ Full | Plain Markdown — works in any text editor |
| 3. The network is optional | Sync is enhancement | ✅ Full | No cloud required in Phase 1 |
| 4. Seamless collaboration | Multiple users, no conflicts | ⚠️ Partial | Manual merge via kf-version + kf-parent-id; no real-time CRDTs |
| 5. The Long Now | Data readable in 20+ years | ✅ Full | Markdown + YAML = plain text, always readable |
| 6. Security and privacy | Encrypted by default | ⚠️ Partial | Vault-level encryption optional; per-frame encryption in roadmap |
| 7. User in control | No lock-in to vendor | ✅ Full | MIT licence, standard formats, no vendor |

**Score: 5 full + 2 partial = Strong local-first compliant**

## Key Insight

> "The cloud is not a place. The cloud is someone else's computer. Your data should live on your computer first, and someone else's computer second — as a convenience, not a requirement."

KOS applies this insight to knowledge management. The vault is YOUR knowledge, on YOUR device, in YOUR file format. If KOS disappears tomorrow, your knowledge remains perfectly intact in Markdown files that any text editor can open in the year 2050.

This is fundamentally different from Notion, Roam, Obsidian Publish, and Confluence — all of which require a server somewhere to function.

## Why This Matters for Healthcare and High-Privacy Sectors

The local-first architecture is not just a philosophical preference — it is a legal and operational requirement for the sectors KOS targets:

- **Healthcare:** Patient data cannot leave hospital premises without compliance review. KOS never needs data to leave.
- **Legal:** Client files are legally privileged. A law firm using KOS keeps all data air-gapped.
- **Government:** Sensitive policy work cannot be in US-owned cloud infrastructure in many countries.
- **Education:** Student records are legally protected in most jurisdictions.

This makes KOS uniquely positioned in sectors where Notion, Roam, and Confluence are explicitly prohibited by compliance teams.

## Implications for KOS Roadmap

1. **Phase 1** (current): Full offline, zero-cloud compliance — 5/7 ideals met
2. **Phase 2** (Marketplace): Add opt-in cloud search index for template discovery only — not vault data
3. **Phase 3** (Hosted SaaS): Optional sync via CRDTs (Automerge or Yjs) — only for teams that explicitly opt in
4. **Never**: Require cloud for any core functionality

## Connected Frames

| Frame | Type | Relationship |
|-------|------|--------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S03-DecisionLog-ObsidianFrontend\|⚖️ Obsidian Decision]] | Decision Log | Obsidian chosen partly for local-first compliance |
| [[S16-AcademicRef-Kleppmann2019\|📚 Kleppmann et al. (2019)]] | Academic Reference | CRDT research enabling future collaboration layer |
| [[S09-AcademicReference-Nakamoto2008\|📚 Nakamoto (2008)]] | Academic Reference | Content addressing — parallel local-first principle |
| [[S06-Task-AutomatedVaultBackup\|✅ Vault Backup Task]] | Task | Backup strategy required by local-first architecture |

---
*KOS Sample 15 — Research Note — Local-First Software — Published 2026-03-18*
