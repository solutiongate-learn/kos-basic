---
kf-id: "KF-DLg9Pq-1290384756"
kf-hash: "sha256:b3e7a2c1d4f5e8a9b0c3d6e9f2a5b8c1d4e7f0a3b6c9d2e5f8a1b4c7d0e3f6"
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "decision-log"
kf-template-version: "1.0.0"

kf-title: "Decision: Obsidian as KOS Phase 1 Frontend"
kf-created: "2026-02-10T14:00:00Z"
kf-published: "2026-02-10T16:30:00Z"
kf-author: "sudhanshu"
kf-status: "implemented"
kf-visibility: "public"

kf-domain: "technology"
kf-category: "architecture"
kf-tags:
  - "#decision#technology#frontend"
  - "#kos#architecture#design"
  - "#obsidian#markdown#local-first"
  - "#risk-level#low"

kf-links:
  - url: "https://obsidian.md"
    title: "Obsidian — official site"
    type: "reference"
  - url: "https://obsidian.md/pricing"
    title: "Obsidian pricing and licence terms"
    type: "reference"

kf-references:
  - "KF-RNx7Km-4823901765"
  - "KF-PBr4Mw-7612038492"
  - "KF-TSKp3n-6701284935"

kf-rating: 9
kf-summary: "Decision to use Obsidian as the Phase 1 frontend for KOS, based on its local-first architecture, free pricing tier, cross-platform support, Markdown compatibility, and active plugin ecosystem — with a clear migration path to a custom PWA in Phase 2."

kf-properties:
  decision-date: "2026-02-10"
  decision-by: "Sudhanshu Singh (Founder)"
  decision-type: "technical"
  urgency: "routine"
  risk-level: "low"
  reversibility: "easily-reversed"
  stakeholders:
    - "Sudhanshu Singh (decision maker)"
    - "Early KOS users (informed)"
  options-considered:
    - "Option A: Build custom web application (React/Next.js)"
    - "Option B: Use Obsidian as primary interface"
    - "Option C: Use Logseq as primary interface"
    - "Option D: VS Code with Foam extension"
  chosen-option: "Option B: Obsidian"
  rationale: "Obsidian provides immediate, production-quality local-first functionality with zero development investment, allowing KOS to focus on the vault specification and template library rather than frontend engineering in Phase 1."
  implementation-owner: "Sudhanshu Singh"
  review-date: "2026-09-01"
  success-metric: "50+ active vault users by September 2026 using Obsidian as their primary KOS interface"
  related-decisions: []
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Decision Log — Obsidian as KOS Phase 1 Frontend
> **Project hub:** [[S02-ProjectBrief-HealthcareKnowledgeBase|← Healthcare Pilot Project]]
> **Informed by:** [[S01-ResearchNote-BlockchainKnowledge|🔬 Blockchain Research Note]] (local-first requirements)
> **Action item created:** [[S06-Task-AutomatedVaultBackup|✅ Vault Backup Task]] (Obsidian requires local backup strategy)
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Decision Summary

> **Decision:** Use Obsidian as the Phase 1 frontend interface for the Knowledge Operating System, replacing the need for a custom-built web application until Phase 2.

**Decision date:** 2026-02-10
**Decided by:** Sudhanshu Singh
**Status:** Implemented

## Context

KOS requires a user interface for reading, writing, and navigating Knowledge Frames. Building a custom web application (Phase 2 goal) would require 6 to 12 months of frontend development before the first user could create a Knowledge Frame. The core architectural insight — that KOS frames are plain Markdown files — enables immediate use in any Markdown-compatible application.

The question was: which existing application best aligns with KOS principles for Phase 1, and which represents an acceptable dependency?

## Problem / Question Being Decided

**Question:** Which existing application should serve as the KOS Phase 1 interface while the custom PWA is under development?

**Constraints:**
- Must be free to use for individuals
- Must be cross-platform (Windows, Mac, Linux)
- Must support YAML frontmatter natively or via plugin
- Must work fully offline
- Must allow folder-based vaults (KOS stores all frames as files)
- Must not lock data into a proprietary format

## Options Considered

### Option A: Build custom web application (React / Next.js)
- **Pros:** Full control over UX, no external dependency, tailored to KOS exactly
- **Cons:** 6-12 months minimum to reach MVP. No users until then. High risk of building wrong features.
- **Estimated effort:** 800-1200 hours of engineering

### Option B: Use Obsidian as primary interface
- **Pros:** Free, local-first, cross-platform, Markdown + YAML native, excellent graph view, 1000+ plugins including Datacore and Templater, huge community, mobile apps available, active development
- **Cons:** Obsidian is a commercial company (not open source). Free tier has all features; sync/publish are paid add-ons. Commercial use requires a licence.
- **Estimated effort:** 1-2 hours to configure

### Option C: Use Logseq as primary interface
- **Pros:** Open source, local-first, strong graph view, active community
- **Cons:** Block-based mental model differs from KOS page-based frames. YAML frontmatter handling is non-standard. Smaller plugin ecosystem.
- **Estimated effort:** 4-8 hours to adapt KOS templates to Logseq conventions

### Option D: VS Code with Foam extension
- **Pros:** Open source, widely installed by developers, full Markdown support
- **Cons:** Not suitable for non-technical users. No mobile app. Foam is less maintained than Obsidian.
- **Estimated effort:** 2-4 hours to configure

## Decision and Rationale

**Chosen option:** Option B — Obsidian

**Primary reason:** Obsidian requires zero development effort to make KOS immediately functional. Every KOS feature — templates, search, graph view, queries, linking — has a mature Obsidian equivalent. KOS can launch in weeks, not months.

**Supporting reasons:**
1. KOS data is never trapped in Obsidian. All files are plain Markdown on disk. If Obsidian closes tomorrow, all data remains accessible in VS Code, Logseq, or any text editor.
2. The Obsidian Importer, Datacore, and Templater plugins directly implement three critical KOS workflows: CSV ingestion, scalable queries, and template-based frame creation.
3. Obsidian's free tier covers all KOS requirements. No user ever needs to pay for Obsidian to use KOS.
4. The migration path to a custom PWA in Phase 2 is well-defined: the KOS vault format does not change. The PWA simply reads the same Markdown files.

**What we are NOT doing and why:** We are not building a custom application in Phase 1 because doing so would delay the first user by 6-12 months and risk building features nobody needs. Starting with Obsidian reveals real user needs through real usage.

## Risks and Mitigations

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|-----------|
| Obsidian changes pricing, blocks free commercial use | Low | High | All data is in open Markdown. Migration to alternative is 1 day of work. |
| Obsidian deprecates a critical plugin (Datacore, Templater) | Low | Medium | Core KOS functionality works without plugins. Plugins are enhancements. |
| Users find Obsidian too complex | Medium | Medium | Provide a pre-configured vault with all settings optimised. |

## Implementation

**Owner:** Sudhanshu Singh
**Completed:** 2026-02-15
**Actions taken:**
- Created pre-configured .obsidian/ folder in KOS vault (settings, hotkeys, enabled plugins)
- Tested all 10 core templates in Obsidian
- Verified Datacore queries work on vault index
- Documented 10-step Quick Start guide

**Review date:** 2026-09-01 — Assess whether Phase 2 custom PWA development should begin.

## Connected Frames

| Frame | Type | Relationship |
|-------|------|--------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S02-ProjectBrief-HealthcareKnowledgeBase\|📋 Healthcare KB Project Brief]] | Project Brief | This decision was made for this project |
| [[S01-ResearchNote-BlockchainKnowledge\|🔬 Blockchain Research Note]] | Research Note | Provided local-first architecture principles underpinning this decision |
| [[S04-MeetingMinutes-ArchitectureReview\|📝 Architecture Review Meeting]] | Meeting Minutes | Datacore vs Dataview decision confirmed at this meeting |
| [[S06-Task-AutomatedVaultBackup\|✅ Task: Vault Backup Setup]] | Task | Action item created as a consequence of choosing a local-only system |

> [!tip] ➕ Add a Frame Relating to This Decision
> 1. Duplicate **KF-DecisionLog.md** from `templates/core/` for a follow-on decision, or **KF-ResearchNote.md** for supporting research
> 2. Set `kf-parent-id: "KF-DLg9Pq-1290384756"` in the YAML front-matter
> 3. Add `[[S03-DecisionLog-ObsidianFrontend|← Back to: Obsidian Decision]]` at the top of your frame
> 4. Add your frame's link in **Connected Frames** above

---
*KOS Sample 03 — Decision Log — Published 2026-02-10 — IMMUTABLE*
