# Domain Knowledge in KOS

*How the Knowledge Operating System organises subject-domain learning*

---

## What Is Domain Knowledge?

The KOS vault serves two purposes simultaneously. First, it is a personal knowledge management system — a place to capture your own thinking, decisions, and research. Second, it is a sharable knowledge library — a structured body of subject-domain knowledge that any user can download, extend, and learn from.

Domain knowledge frames are the second type. They are curated, original, and structured to teach — not just to record. Any subject area (Business Analytics, Data Science, Healthcare, Finance, Law, Engineering) can be organised using the same architecture described in this document.

---

## The Knowledge Frame Hierarchy

Every piece of domain knowledge is an atomic **Knowledge Frame (KF)** — a single markdown file with a structured YAML header. Frames are connected by explicit relationships, forming a knowledge graph rather than a flat list of documents.

### Depth Levels

Every domain knowledge frame carries a `kf-level` field (1–5) indicating how deep into the subject it goes:

| Level | Name | Description |
|-------|------|-------------|
| 1 | Foundation | First principles — concepts that everything else builds on |
| 2 | Beginner | Core techniques and tools, no prior domain knowledge needed |
| 3 | Intermediate | Applied methods, assumes Level 1–2 knowledge |
| 4 | Advanced | Specialist depth, assumes domain experience |
| 5 | Expert | Research-grade, assumes academic or professional mastery |

**Always build Level 1 first.** Every Level 2 frame must be traceable back to Level 1 frames via `kf-prerequisites`.

### Knowledge Branches

Within a subject domain, frames are organised into branches that serve different purposes:

| Branch | Template | Purpose |
|--------|----------|---------|
| `concept` | KF-ConceptExplainer | What something IS — definitions, principles |
| `theory` | KF-TechniqueGuide | HOW to do something — methodology, procedure |
| `python` | KF-Implementation | Python code implementation of a technique |
| `r` | KF-Implementation | R code implementation of a technique |
| `sql` | KF-Implementation | SQL implementation of a technique |
| `comparison` | KF-Comparison | A vs B — trade-offs and decision rules |
| `case-study` | KF-ResearchNote | Real-world application of techniques |
| `glossary` | KF-GlossaryTerm | Precise definition of a domain term |
| `path` | KF-LearningPath | Curated sequence of frames for an audience |

---

## The Prerequisites Graph

The most important structural feature of domain knowledge in KOS is the **prerequisite graph** — a directed acyclic graph connecting frames from foundation to advanced.

Every frame carries a `kf-prerequisites` field listing the KF-IDs of frames the reader should understand first. This creates a network of dependencies:

```
KF-WhatIsData (Level 1, concept)
    └── KF-TypesOfData (Level 1, concept)
            ├── KF-DescriptiveStats (Level 2, theory)
            │       ├── KF-DescriptiveStats-Python (Level 2, python)
            │       └── KF-DescriptiveStats-R (Level 2, r)
            └── KF-DataDistributions (Level 2, concept)
                    └── KF-NormalDistribution (Level 2, concept)
```

**Why this matters:** A learner can enter the graph at any frame and the system tells them exactly what they need to know first. A researcher can enter at Level 4 and follow prerequisites backwards to validate their foundations.

---

## Subject Domain Organisation

Each subject domain gets its own folder under `frames/`. Within it, frames are organised by branch:

```
frames/
  {domain}/                     # e.g. business-analytics/
    foundations/                # Level 1 concept frames
    concepts/                   # Level 2+ concept and theory frames
    techniques/                 # Technique guides (language-agnostic)
    implementations/            # Language-specific code frames
    comparisons/                # A vs B frames
    case-studies/               # Real-world application frames
    glossary/                   # Term definition frames
    MOC-{DomainName}.md         # Master Map of Content (index frame)
    LP-{DomainName}-*.md        # Learning Path frames
```

### The MOC Frame

Every subject domain has one **Map of Content (MOC)** frame — a master index that links to all other frames in the domain and shows the recommended learning sequence. The MOC is the entry point for anyone new to the domain.

The MOC uses the `KF-LearningPath` template.

---

## Fundamentals-First Philosophy

KOS domain knowledge is built ground-up, not top-down. This means:

1. **No advanced frame is published until its foundations are in place.** A frame explaining linear regression (Level 3) must have prerequisite frames covering data types, descriptive statistics, probability, and correlation (Levels 1–2).

2. **Foundation frames are timeless.** Level 1 concepts change slowly or never. Build them with care — they are the most used frames in the vault.

3. **Techniques reference concepts; implementations reference techniques.** No implementation frame should explain the underlying concept — it should link to the concept frame. This avoids duplication and keeps each frame focused.

4. **Glossary terms are the smallest unit.** Any technical term that appears in 3 or more frames should have a dedicated KF-GlossaryTerm frame. This creates a precise, citable vocabulary for the domain.

---

## The Foundation 0 Layer (Universal)

Before any subject-specific knowledge, every domain builds on a common **Foundation 0** layer — the most basic concepts that apply across all analytical and knowledge work:

| Frame | Topic | Purpose |
|-------|-------|---------|
| KF-WhatIsData | What is data? | The definition of data, not information |
| KF-TypesOfData | Categorical vs numeric data | The fundamental data taxonomy |
| KF-WhatIsAVariable | Variables and observations | The unit of analysis |
| KF-MeasurementScales | Nominal, ordinal, interval, ratio | How data is measured |
| KF-WhatIsAPopulation | Population vs sample | The inferential statistics foundation |

These frames are domain-agnostic — a Business Analytics learner and a Healthcare researcher both need them. They live in `frames/foundations/` (not inside any subject domain folder) and are shared across all domains via `kf-prerequisites`.

---

## Content Integrity and Copyright

All domain knowledge frames in KOS must be **original content** — written from the author's own understanding, not reproduced from copyrighted sources. See `COPYRIGHT-POLICY.md` for the full contributor guidelines.

The key principles:
- Write definitions and explanations in your own words
- Use open-licensed datasets for code examples
- Cite sources in `kf-links` — do not reproduce their content
- Original code only — never copy from proprietary courses or textbooks

---

## Adding a New Subject Domain

To add a new subject domain to KOS:

1. Create the folder structure under `frames/{domain}/`
2. Create the MOC frame using the KF-LearningPath template
3. Build Foundation 0 frames first (or link to shared foundations in `frames/foundations/`)
4. Build Level 1 concept frames before Level 2 techniques
5. Build technique guides before language-specific implementations
6. When you have 5+ published frames, update the MOC learning path

---

## Future Directions

The domain knowledge architecture is designed to be portable, interoperable, and natively consumable by AI agents. The current Obsidian implementation is the **local-first reference** — but the YAML frontmatter schema, the KF-ID system, the prerequisite graph, and the branch taxonomy are all designed to be consumed by:

- Web portals and learning platforms
- API-driven search and recommendation systems
- Mobile applications
- Third-party Obsidian plugins and tools
- **AI agents via MCP server** — any MCP-compatible AI system can call KOS as a structured tool suite, retrieving frames by semantic query or direct `kf-id`
- **RAG and reasoning pipelines** — the `kf-summary`, `kf-level`, `kf-epistemic-state`, and `kf-hash` fields make each frame directly usable as a grounded retrieval unit with cryptographic citation anchors
- **Process mining tools** — `kf-status` transitions and `kf-validation-history` form a natural event log (caseId = `kf-id`, activity = status, resource = author/validators) exportable to XES/CSV format for ProM, Celonis, or Disco
- **Analytical reasoning systems** — the prerequisite DAG is a causal graph; MCDM tools (AHP, TOPSIS, VIKOR) can rank frames and learning paths using the `kf-impact` criteria; fuzzy and grey relational approaches handle uncertainty in partial knowledge states; heuristic and metaheuristic search can optimise learning path construction through the graph

Every architectural decision has been made with portability in mind. See `ARCHITECTURE.md` for the full technical specification. For the complete Intelligence Layer design including agent roles, MCP server, process mining, and analytical reasoning integration, see `KOS-INTELLIGENCE-LAYER.md`.

---

*DOMAIN-KNOWLEDGE.md — KOS v1.0.0 — March 2026*
*Part of the Knowledge Operating System open project*
