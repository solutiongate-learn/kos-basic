---
kf-id: KF-DLob03-1003270003
kf-hash: null
kf-version: 1.0.0
kf-parent-id: null
kf-chain: []
kf-template: decision-log
kf-template-version: 1.0.0
kf-title: 'Decision: Obsidian as KOS Frontend Application'
kf-created: '2026-03-27T00:00:00Z'
kf-published: null
kf-author: sudhanshu
kf-status: implemented
kf-visibility: public
kf-domain: technology
kf-category: architecture
kf-tags:
- '#architecture'
- '#decisions'
- '#toolselection'
- '#obsidian'
kf-links: []
kf-references:
- '[[S02-ProjectBrief-HealthcareKnowledgeBase]]'
- '[[S04-MeetingMinutes-ArchitectureReview]]'
- '[[S01-ResearchNote-BlockchainKnowledge]]'
kf-rating: null
kf-summary: Comparative analysis and decision rationale documenting why Obsidian was selected as the KOS frontend platform over Logseq, Notion, and custom Electron implementations.
---

> [!info] Decision Context
> **Related Decisions**: [[S04-MeetingMinutes-ArchitectureReview]] discusses schema design and hash mechanisms
> **Implementation**: [[S02-ProjectBrief-HealthcareKnowledgeBase]] healthcare deployment uses this decision
> **Background**: [[S01-ResearchNote-BlockchainKnowledge]] on blockchain principles that informed tool requirements

## Decision Summary

**Decision**: Adopt Obsidian as the exclusive KOS frontend and reference implementation.

**Date**: 2026-03-20

**Status**: Implemented

**Rationale**: Obsidian provides the optimal balance of local-first data control, open plugin ecosystem for extensibility, minimal learning curve for knowledge workers, and strong community support—at zero vendor lock-in cost.

---

## Options Evaluated

Four platforms were systematically evaluated against 6 weighted criteria:

### Decision Matrix

| Criterion | Weight | Obsidian | Logseq | Notion (API) | Custom Electron |
|-----------|--------|----------|--------|--------------|-----------------|
| **Local-First / Data Ownership** | 25% | 10/10 | 9/10 | 4/10 | 10/10 |
| **Open Plugin Ecosystem** | 20% | 10/10 | 8/10 | 7/10 | 0/10 (custom) |
| **Learning Curve (Knowledge Workers)** | 20% | 9/10 | 9/10 | 7/10 | 5/10 |
| **Community Size & Support** | 15% | 9/10 | 6/10 | 9/10 | 1/10 |
| **Extensibility for KOS** | 15% | 9/10 | 8/10 | 6/10 | 10/10 |
| **Total Cost of Ownership (12-month)** | 5% | 9/10 | 9/10 | 3/10 | 4/10 |
| **Weighted Score** | — | **9.3/10** | **8.1/10** | **5.9/10** | **5.5/10** |

**Winner**: Obsidian (9.3/10)

---

## Deep Dive: Why Obsidian Won

### 1. Local-First Data Ownership (25% weight)

Obsidian stores all markdown files in a local vault—a standard directory on the user's machine. This means:
- **Zero vendor lock-in**: Vault is 100% portable; users can switch tools anytime
- **HIPAA/data sovereignty**: Data never touches third-party servers (even Obsidian Sync is optional and E2E encrypted)
- **Offline-first**: Works perfectly without internet; sync happens when connection returns
- **Trust model**: "Verify the data" instead of "trust the platform"

*Why Logseq lost here*: While also local-first, Logseq's block-based model creates vendor-specific markup that's harder to migrate.

*Why Notion lost decisively*: Notion is cloud-only. For healthcare and legal domains, this violates compliance requirements and creates existential risk (if Notion changes pricing or APIs, users are locked in).

### 2. Plugin Ecosystem & Extensibility (20% weight)

Obsidian has 1000+ community plugins. For KOS, this enables:
- **Dataview plugin**: Query knowledge frames as a database (e.g., "show all decisions from Q1")
- **Templater plugin**: Enforce YAML frontmatter structure across new frames
- **Git integration**: Native commits for every edit, enabling provenance chain
- **Custom CSS**: Brand KOS with hospital-specific styling without forking codebase

*Why custom Electron lost here*: Building plugin infrastructure from scratch = 6+ months engineering effort. Obsidian's ecosystem is production-ready.

*Why Logseq/Notion lost*: Logseq plugins exist but are less mature. Notion's API doesn't support custom frontends or full markdown fidelity.

### 3. Learning Curve for Knowledge Workers (20% weight)

Obsidian's mental model = "nested folders of markdown files." This is intuitive for:
- Nurses used to paper protocols (hierarchical organization = folders)
- Academics familiar with markdown (GitHub, research notes)
- Legal teams with document management experience

Obsidian = familiar tools (cmd+F search, wikilinks like Wikipedia). Notion requires learning canvas, database views, and proprietary relation syntax. Custom Electron = completely new mental model.

### 4. Community Size & Support (15% weight)

- **Obsidian**: 1M+ users, active forums, 3+ YouTube creators focus on Obsidian workflows
- **Logseq**: ~100K users, smaller community, fewer external resources
- **Notion**: Large community but focused on personal productivity, not technical knowledge bases
- **Custom**: Zero community; all support burden falls on KOS team

For healthcare and enterprise, community = ecosystem of plugins, templates, and troubleshooting help.

### 5. Extensibility for KOS (15% weight)

KOS requires:
- Custom YAML frontmatter validation (Identity, Content, Classification, Relationship, Audit layers)
- Hash chain generation for provenance
- Query capability ("show all frames touching 'sepsis' with status='implemented'")
- Sync with git repositories for backup

Obsidian's Templater + Dataview + Git plugins cover 90% of this. Custom Electron could do 100%, but costs 6-8 months engineering.

### 6. Total Cost of Ownership (5% weight)

**12-month costs (12 users):**
- **Obsidian**: $0 (core) + $12/month optional Sync = $144/year
- **Logseq**: $0
- **Notion**: $1,200-2,400/year (Pro/Team) + custom development
- **Custom Electron**: $120K+ engineering + $5K/month hosting/support

Obsidian is cost-effective for pilot. If proven, scale to 100 users still costs <$2K/year.

---

## Risks & Mitigation

| Risk | Likelihood | Mitigation |
|------|-----------|-----------|
| Obsidian raises prices or goes closed-source | Low (venture-backed, public roadmap committed to local-first) | Vault is standard markdown; could migrate to Logseq in 1 week if needed |
| Plugin ecosystem fragmentation | Low (Obsidian provides official plugin API) | Stick to 10 core, vetted plugins; document dependency versions |
| Mobile experience (iPad ward rounds) | Medium | Obsidian Mobile exists but has plugin limitations; design workflows for desktop-first, iPad read-only |
| Community support gaps for healthcare domain | Medium | Build healthcare-specific plugins; contribute back to community |

---

## Alternative Paths Not Taken

**Why not Logseq?**
Logseq's block-based structure (every note is a block) makes hierarchical navigation harder. For healthcare protocols (surgery → step 1, step 2, substeps), markdown headers (Obsidian) feel more natural than block-nesting.

**Why not custom Electron?**
Build cost: 6-8 months, $80K+. Maintenance cost: ongoing bug fixes, security patches. Risk: if lead engineer leaves, knowledge walks out. Benefit: full control. Trade-off doesn't justify risk for a pilot project.

**Why not Notion API?**
Notion moved away from public API development; focused on consumer features. No markdown support in API responses (returns JSON blocks). Would require custom parser, defeating the purpose.

---

## Implementation Notes

**Assumption**: Users have laptops or desktops. Mobile support (iPad) deferred to Phase 2.

**Plugin Dependency Lock**:
```yaml
obsidian-version: 1.5.0+
plugins:
  - Dataview: 0.5.60+
  - Templater: 1.15.0+
  - Obsidian Git: 2.25.0+
  - Commander: 1.2.0+
```

**Vault Structure** (enforced by template):
```
KOS-Vault/
├── 00-Inbox/ (unsorted captures)
├── 01-Research/ (S01, S02, S03...)
├── 02-Projects/ (project briefs)
├── 03-Decisions/ (decision logs)
├── 04-Meetings/ (meeting minutes)
├── 05-Tasks/ (task frames)
└── 10-Archive/ (completed, archived frames)
```

---

## Decision Checklist

- ✅ All stakeholders consulted (clinical team, IT, community experts)
- ✅ Evaluation criteria weighted and documented
- ✅ Risk register created and mitigation planned
- ✅ Prototype tested with real use case (healthcare handover)
- ✅ Proof-of-concept vault created with 5 sample frames
- ✅ Licensing verified (Obsidian Personal: $50 one-time per user)
- ✅ Rollback path defined (vault is standard markdown, no lock-in)

**Decision Authority**: Sudhanshu Singh, KOS Founder
**Approval Date**: 2026-03-20
**Implementation Start**: 2026-03-27

---

## Connected Frames

| Frame ID | Title | Relationship |
|----------|-------|--------------|
| [[S02-ProjectBrief-HealthcareKnowledgeBase]] | Healthcare implementation | Uses Obsidian per this decision |
| [[S04-MeetingMinutes-ArchitectureReview]] | Architecture review | Discussed frontend options and design implications |
| [[S06-Task-AutomatedVaultBackup]] | Backup automation | Git sync relies on Obsidian vault structure |

> [!tip] How to Extend This Frame
> - **Document Obsidian customizations** (CSS theme, hotkeys, layout config) in a new Setup Guide frame
> - **Create plugin dependency matrix** (which KOS features require which plugins?)
> - **Build migration playbook** (if switching tools later, what's the checklist?)
> - **Log user feedback quarterly** (track whether Obsidian remains the best choice as KOS evolves)
> - **Compare with Obsidian competitor releases** (revisit decision annually as tools mature)
