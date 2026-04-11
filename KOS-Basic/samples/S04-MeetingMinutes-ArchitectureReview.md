---
kf-id: KF-MMar04-1003270004
kf-hash: null
kf-version: 1.0.0
kf-parent-id: null
kf-chain: []
kf-template: meeting-minutes
kf-template-version: 1.0.0
kf-title: 'Meeting: KOS Architecture Review — Schema, Hashing, and Search'
kf-created: '2026-03-27T00:00:00Z'
kf-published: null
kf-author: sudhanshu
kf-status: published
kf-visibility: public
kf-domain: technology
kf-category: design
kf-tags:
- '#architecture'
- '#meeting'
- '#decisions'
- '#schema'
kf-links: []
kf-references:
- '[[S01-ResearchNote-BlockchainKnowledge]]'
- '[[S03-DecisionLog-ObsidianFrontend]]'
- '[[S02-ProjectBrief-HealthcareKnowledgeBase]]'
- '[[S06-Task-AutomatedVaultBackup]]'
kf-rating: null
kf-summary: Architecture review meeting capturing decisions on schema design, hash mechanisms, template extensibility, and distributed search strategy. Documents institutional knowledge that would otherwise
  be lost to email threads.
---

> [!info] Meeting Context
> **Date**: 2026-03-24, 2:00 PM - 4:30 PM EST
> **Duration**: 150 minutes
> **Location**: Virtual (Zoom)
> **Agenda PDF**: Available in vault @ 04-Meetings/2026-Q1/
> **Related**: [[S03-DecisionLog-ObsidianFrontend]] (frontend) | [[S02-ProjectBrief-HealthcareKnowledgeBase]] (healthcare scope)

---

## Attendees

| Name | Role | Organization |
|------|------|--------------|
| Sudhanshu Singh | KOS Founder & Lead Architect | Independent |
| Dr. Sarah Chen | Clinical Data & AI Lead | Tech for Healthcare Initiative |
| Marcus Webb | Systems Architect | Previous: Meta infrastructure team |
| Priya Patel | Search & Indexing Specialist | Previous: Elasticsearch core team |

---

## Agenda & Discussion Notes

### Agenda Item 1: Frame Schema Design & YAML Frontmatter (50 min)

**Context**: KOS requires a 5-layer YAML frontmatter (Identity, Content, Classification, Relationship, Audit). Previous drafts were inconsistent across frame types (Research Note vs. Decision Log vs. Task).

**Discussion**:
- **Sarah Chen**: "For healthcare, we need consistent audit trails. Every frame must capture 'reviewed-by' and 'review-date' in the Audit layer. Non-negotiable for compliance."
- **Marcus Webb**: "Should we enforce YAML schema validation at the file level? I'd recommend JSONSchema embedded in the Obsidian template plugin."
- **Sudhanshu Singh**: "Agreed. Templater plugin can generate YAML boilerplate, and we use Dataview queries to flag missing required fields."
- **Priya Patel**: "One concern: if we allow custom fields in each layer, search becomes complex. Suggest we define a 'strict' core schema (15 mandatory fields) plus optional fields per frame type."

**Decision 1: YAML Schema Lock**
- Define 15 mandatory fields across 5 layers (finalized in Appendix A)
- Allow frame-type-specific optional fields (e.g., 'clinical-domain' only for healthcare frames)
- Templater enforces schema on file creation; Dataview flags violations
- Schema versioning: if we change structure in future, old frames remain valid (migration handled in separate task)

**Decision 2: KF-ID Format Standardization**
- Format: `KF-[6CHAR]-[10DIGIT]`
  - 6-char mnemonic (RNbk = Research Note blockchain, PBhc = Project Brief healthcare, etc.)
  - 10-digit timestamp (YYYYMMDDNN for uniqueness)
- Example: `KF-RNbk01-1003270001` = Research Note blockchain, created 2026-03-27, #0001
- Rationale: Cryptographically hashable, human-readable, sortable by date

**Action Item #1**: Marcus to finalize JSONSchema file and embed in Obsidian template by 2026-03-31

---

### Agenda Item 2: Hash Mechanism for Provenance Chain (45 min)

**Context**: KOS claims "immutable provenance" but must define *how* hashes work. Should we use SHA-256? Should hashes include YAML metadata or just content?

**Discussion**:
- **Priya Patel**: "Standard approach: SHA-256 of markdown content only (excluding YAML). If YAML changes but content doesn't, hash stays the same—this reflects content integrity, not metadata."
- **Marcus Webb**: "Disagree. For healthcare, we must hash content + audit layer. If someone changes 'reviewed-by' without changing clinical text, we need to detect it."
- **Sarah Chen**: "Marcus is right. Clinical provenance means: *who approved this clinical decision, not just what the text said.*"
- **Sudhanshu Singh**: "Compromise: hash content + required audit fields (reviewed-by, review-date). Optional fields like 'modification-history' don't affect hash. This preserves clinical accountability without making the hash fragile."

**Decision 3: SHA-256 Content Hashing**
- Hash function: SHA-256 (industry standard, quantum-resistant alternatives deferred to future)
- Hash scope: Markdown body + Identity.kf-id + Audit.reviewed-by + Audit.review-date
- Hash excludes: optional metadata, cosmetic edits, version numbers
- Hash storage: computed field in YAML: `content-hash: <sha256>`
- Validation: Git hooks check that `content-hash` matches actual content on commit

**Implementation Note** (Marcus): Git pre-commit hook will compute hashes automatically; developers won't manually manage them.

**Action Item #2**: Marcus to implement git pre-commit hook for SHA-256 generation by 2026-04-07

---

### Agenda Item 3: Template Extensibility & Frame Type Generalization (35 min)

**Context**: Sample release includes 6 frame types (Research Note, Project Brief, Decision Log, Meeting Minutes, Survey, Task). Organizations will want custom frame types (e.g., "clinical incident report," "vendor evaluation," "customer feedback").

**Discussion**:
- **Priya Patel**: "We should ship a frame-type registry. Organizations define new types by extending a base schema."
- **Marcus Webb**: "Concern: if every frame type has different optional fields, search becomes a nightmare. Suggest a 'registry' approach: define types in a manifest, then all Dataview queries know about them."
- **Sarah Chen**: "For healthcare, we need to flag when new frame types are created without audit approval. Can we add a 'requires-approval: true' flag to custom frame types?"
- **Sudhanshu Singh**: "Yes. Registry lives in 00-System/FrameTypeRegistry.md. New frame type definitions must be reviewed before use."

**Decision 4: Frame Type Registry & Extension Protocol**
- Create FrameTypeRegistry.md in vault root (documents all active frame types)
- New custom frame types must include: type name, mandatory fields, optional fields, use case
- Clinical/healthcare contexts: custom frame types require approval by defined authority (e.g., Chief Nursing Officer)
- Sample registry includes: Research Note, Project Brief, Decision Log, Meeting Minutes, Survey, Task
- Organizations fork and extend as needed

**Action Item #3**: Sudhanshu to create FrameTypeRegistry template and documentation by 2026-03-31

---

### Agenda Item 4: Search Strategy & Distributed Query Capability (40 min)

**Context**: Single-ward vault might have 2-3K frames. Multi-site deployment could reach 50K+ frames. How do we search across massive vaults efficiently?

**Discussion**:
- **Priya Patel**: "Local search: Obsidian's built-in search + Dataview can query YAML. For tags, wikilinks, and full-text, this handles 90% of use cases locally."
- **Marcus Webb**: "What about cross-vault search? If 5 hospitals run independent KOS vaults, searching across all 5 requires indexing."
- **Priya Patel**: "Two-tier strategy: local vault search (fast, zero latency) + optional federation index (git-based). Federated vaults commit to a central git repo; indexer builds cross-vault Dataview results."
- **Sarah Chen**: "For healthcare: federation must be opt-in and HIPAA-compliant. Never push PII to central index."
- **Sudhanshu Singh**: "Agreed. Federation Phase 2. For v1.0, design local search for 10K frames and document federation pattern for later."

**Decision 5: Multi-Tier Search Architecture**
- **Tier 1 (Local)**: Obsidian search + Dataview queries over local YAML (instant, offline)
- **Tier 2 (Optional Federation)**: Git-based index with de-identified metadata only (frame type, tags, relationships, no content)
- **Tier 3 (Future)**: Encrypted federation with split-key architecture for sensitive domains

Implemented in v1.0: Tier 1 only. Tier 2 spec documented for community contribution.

**Action Item #4**: Priya to design Dataview query library covering top 20 search patterns by 2026-04-14

---

## Decisions Summary Table

| # | Decision | Owner | Deadline | Status |
|---|----------|-------|----------|--------|
| 1 | YAML Schema Lock: 15 mandatory fields + type-specific optional | Marcus Webb | 2026-03-31 | ⏳ In Progress |
| 2 | KF-ID format: KF-[6CHAR]-[10DIGIT] standardized | Sudhanshu Singh | 2026-03-27 | ✅ Complete |
| 3 | SHA-256 hash scope: content + Identity/Audit core fields | Marcus Webb | 2026-04-07 | ⏳ In Progress |
| 4 | Frame Type Registry: managed extensibility with approval gating | Sudhanshu Singh | 2026-03-31 | ⏳ In Progress |
| 5 | Search: Local Tier 1 (v1.0) + federated Tier 2 (v2.0 spec) | Priya Patel | 2026-04-14 | ⏳ In Progress |

---

## Action Items with Owners & Due Dates

| Action | Owner | Due Date | Priority | Status |
|--------|-------|----------|----------|--------|
| **#1: Finalize JSONSchema & embed in Obsidian template** | Marcus Webb | 2026-03-31 | 🔴 High | ⏳ In Progress |
| **#2: Implement git pre-commit hook for SHA-256 generation** | Marcus Webb | 2026-04-07 | 🔴 High | ⏳ In Progress |
| **#3: Create FrameTypeRegistry template and documentation** | Sudhanshu Singh | 2026-03-31 | 🟡 Medium | ⏳ In Progress |
| **#4: Design Dataview query library (top 20 patterns)** | Priya Patel | 2026-04-14 | 🟡 Medium | ⏳ In Progress |
| **#5: Document federation pattern for v2.0** | Marcus Webb + Priya Patel | 2026-04-21 | 🟢 Low | ⏳ Not Started |

---

## Key Discussions Not Yet Decided

**Deferred to Next Meeting (2026-04-07)**:
1. **Conflict Resolution**: What happens if two people edit the same frame concurrently? CRDT-based merge vs. lock-based?
2. **Access Control**: Should frame-level permissions be built in, or delegated to OS-level file permissions?
3. **Visualization**: Knowledge graph rendering—how to visualize 10K+ frame relationships?
4. **Performance**: Dataview query benchmarks—what's the load limit before we need indexing?

---

## Next Meeting

**Date**: 2026-04-07, 2:00 PM EST
**Duration**: 150 minutes
**Topic**: Design Patterns Review (conflict resolution, access control, knowledge graph)
**Pre-work**: Attendees review competition landscape (Obsidian graph plugin, Athens Research, Logseq graph) and submit notes to Sudhanshu by 2026-04-05

---

## Connected Frames

| Frame ID | Title | Relationship |
|----------|-------|--------------|
| [[S01-ResearchNote-BlockchainKnowledge]] | Blockchain KM concepts | Hash mechanism design discussion rooted in blockchain principles |
| [[S03-DecisionLog-ObsidianFrontend]] | Obsidian frontend choice | Search strategy assumes Obsidian's Dataview capabilities |
| [[S02-ProjectBrief-HealthcareKnowledgeBase]] | Healthcare deployment | Clinical audit requirements drove hash design decisions |
| [[S06-Task-AutomatedVaultBackup]] | Backup automation | Git hooks enable provenance chain validation |

> [!tip] How to Use This Frame
> - **Extract decisions**: Link to specific decision paragraphs when designing features
> - **Track action items**: Reference action items table to check implementation progress
> - **Schedule follow-ups**: Use "Next Meeting" section to prepare for 2026-04-07 session
> - **Document trade-offs**: When future decisions contradict these, explain "Decision 2 drove this, but we've learned X—recommend revision"
> - **Onboard new team members**: Share full meeting minutes to understand KOS architecture rationale without re-discussing
