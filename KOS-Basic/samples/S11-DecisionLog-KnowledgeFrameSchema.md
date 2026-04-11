---
kf-id: "KF-DLks11-1003270014"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []
kf-template: "decision-log"
kf-template-version: "1.0.0"
kf-title: "Decision: Knowledge Frame 5-Layer YAML Schema Design"
kf-created: "2026-03-27T00:00:00Z"
kf-published: null
kf-author: "sudhanshu"
kf-status: "decided"
kf-visibility: "public"
kf-domain: "technology"
kf-category: "architecture"
kf-tags:
  - "#decision#schema#yaml"
  - "#architecture#frontmatter#metadata"
  - "#kos#design#standards"
  - "#knowledge-frame#structure"
kf-links:
  - url: "https://yaml.org/spec/1.2.2/"
    title: "YAML 1.2 Specification"
    type: "reference"
  - url: "https://semver.org"
    title: "Semantic Versioning"
    type: "reference"
kf-references:
  - "KF-RNbk01-1003270001"
  - "KF-DLob03-1003270003"
kf-rating: null
kf-summary: "Architecture decision documenting why KOS uses a 5-layer YAML frontmatter schema (Identity, Content, Classification, Relationships, Audit) over alternatives like JSON-LD, Dublin Core, or flat key-value metadata. Decided after evaluating 4 options against 6 criteria."
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Decision Log — Knowledge Frame Schema Design
> **Related decision:** [[S03-DecisionLog-ObsidianFrontend|⚖️ Obsidian Frontend]] (frontend choice constrains schema format)
> **Foundation:** [[S01-ResearchNote-BlockchainKnowledge|🔬 Blockchain + Knowledge]] (provenance requirements drove Layer 1)
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Decision Summary

**Chosen approach:** 5-layer YAML frontmatter with standardised field naming (`kf-` prefix).

**Date decided:** 2026-03-15
**Decision by:** Sudhanshu Singh
**Status:** Decided and implemented across all 16 core templates.

---

## Context

The Knowledge Frame schema is the most consequential architectural decision in KOS. Every frame, every template, every future tool and integration will depend on this schema. Getting it wrong is expensive — changing it after hundreds of frames exist would require mass migration.

**Requirements:**
- Human-readable without specialised tools
- Machine-parseable for automation, search, and AI retrieval
- Extensible without breaking existing frames
- Compatible with Obsidian's frontmatter rendering
- Capable of expressing provenance (hashes, version chains, authorship)

---

## Options Considered

### Option A — Flat YAML key-value pairs
Simple flat metadata with no layered structure.

```yaml
id: "KF-001"
title: "My note"
author: "sudhanshu"
created: "2026-03-15"
tags: ["research"]
```

**Pros:** Minimal, easy to understand, fast to write.
**Cons:** No namespace separation — as fields grow, it becomes impossible to tell which are identity fields, which are content fields, which are audit fields. No provenance support. Collisions with Obsidian's built-in fields.

### Option B — JSON-LD (Linked Data)
W3C standard for structured metadata, used in web semantic markup.

```json
{
  "@context": "https://schema.org",
  "@type": "ScholarlyArticle",
  "name": "My note",
  "author": {"@type": "Person", "name": "sudhanshu"}
}
```

**Pros:** Standards-compliant, rich type system, interoperable with web tools.
**Cons:** JSON is less human-readable than YAML. Obsidian doesn't render JSON frontmatter. Overkill for personal knowledge management. Steep learning curve.

### Option C — Dublin Core metadata
ISO 15836 standard for document metadata (15 elements: title, creator, subject, description, etc.).

**Pros:** Established academic standard, widely understood.
**Cons:** Only 15 elements — far too restrictive for KOS needs (no provenance, no versioning, no hash support). Designed for library cataloguing, not living knowledge systems.

### Option D — 5-Layer YAML with `kf-` prefix ✅ CHOSEN

```yaml
# Layer 1: Identity
kf-id: "KF-RNex01-2603260001"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

# Layer 2: Content
kf-template: "research-note"
kf-title: "Example Research Note"
kf-status: "draft"

# Layer 3: Classification
kf-domain: "technology"
kf-tags: ["#research#example"]

# Layer 4: Relationships
kf-references: ["KF-ID-1"]

# Layer 5: Audit
kf-created: "2026-03-15T00:00:00Z"
kf-author: "sudhanshu"
kf-summary: "One-paragraph description"
```

---

## Decision Matrix

| Criteria (weight) | Flat YAML | JSON-LD | Dublin Core | **5-Layer YAML** |
|-------------------|-----------|---------|-------------|------------------|
| Human readability (25%) | ⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ | **⭐⭐⭐⭐** |
| Machine parseability (20%) | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | **⭐⭐⭐⭐** |
| Extensibility (20%) | ⭐⭐ | ⭐⭐⭐⭐ | ⭐ | **⭐⭐⭐⭐⭐** |
| Obsidian compatibility (15%) | ⭐⭐⭐⭐ | ⭐ | ⭐⭐⭐ | **⭐⭐⭐⭐⭐** |
| Provenance support (15%) | ⭐ | ⭐⭐⭐ | ⭐ | **⭐⭐⭐⭐⭐** |
| Learning curve (5%) | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐ | **⭐⭐⭐⭐** |
| **Weighted score** | **2.85** | **2.90** | **2.30** | **4.45** |

---

## Rationale

The `kf-` prefix was the key design decision. It:
- Prevents collisions with Obsidian's built-in YAML fields (`tags`, `aliases`, etc.)
- Makes KOS fields immediately identifiable in any context
- Enables automated validation (any field starting with `kf-` must follow KOS schema)
- Creates a namespace that can coexist with other metadata systems

The 5-layer structure provides clear conceptual organisation:
1. **Identity** — who is this frame? (immutable after creation)
2. **Content** — what type of knowledge is this?
3. **Classification** — how do I find it?
4. **Relationships** — what does it connect to?
5. **Audit** — when, by whom, and why?

---

## Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|-----------|
| YAML syntax errors from manual editing | Medium | Provide Templater auto-fill scripts |
| Schema grows too complex over time | Low | Core fields are fixed; extensions go in `kf-properties` |
| Incompatibility with future Obsidian updates | Low | `kf-` prefix avoids Obsidian namespace collisions |
| New users overwhelmed by 20+ fields | Medium | Templates pre-fill defaults; only 5 fields are truly mandatory |

---

## Connected Frames

| Frame | Type | Relationship |
|-------|------|-------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S01-ResearchNote-BlockchainKnowledge\|🔬 Blockchain + Knowledge]] | Research Note | Provenance requirements drove Layer 1 |
| [[S03-DecisionLog-ObsidianFrontend\|⚖️ Obsidian Frontend]] | Decision Log | Frontend choice constrains schema format |
| [[S04-MeetingMinutes-ArchitectureReview\|📋 Architecture Review]] | Meeting Minutes | Schema was agenda item #1 |

> [!tip] ➕ Extend the Schema
> Need custom fields for your domain? Add them to `kf-properties`:
> ```yaml
> kf-properties:
>   clinical-specialty: "cardiology"
>   evidence-level: "Level I"
> ```
> This keeps core fields standard while allowing unlimited domain customisation.

---
*KOS Sample 11 — Decision Log — Knowledge Frame Schema Design — Decided 2026-03-15*
