---
kf-id: "KF-TSK21-1003260012"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: "KF-PBedu20-1003260010"
kf-chain: ["KF-PBedu20-1003260010"]

kf-template: "task"
kf-template-version: "1.0.0"

kf-title: "Task: Education Domain Template Pack — 7 Templates"
kf-created: "2026-03-26T10:00:00Z"
kf-published: null
kf-author: "sudhanshu"
kf-status: "pending"
kf-visibility: "shared"

kf-domain: "education"
kf-category: "operations"
kf-tags:
  - "#task#templates#education"
  - "#domain-pack#marketplace#phase2"
  - "#priority#medium"
  - "#deadline#2026-06-30"

kf-links: []
kf-references:
  - "KF-PBedu20-1003260010"
  - "KF-PBmkt-1003260003"

kf-rating: null
kf-summary: "Create 7 education domain templates extending the KOS base templates. These will be the first domain pack published to the KOS Marketplace as a seed seller listing."

kf-properties:
  task-type: "creation"
  priority: "medium"
  assigned-to: "Sudhanshu Singh"
  due-date: "2026-06-30"
  estimated-hours: 14
  actual-hours: null
  blockers:
    - "Marketplace seller submission flow not yet built"
  sub-tasks:
    - id: "TSK-21-01"
      title: "E01: Course Brief template + sample"
      status: "pending"
      effort-hours: 2
    - id: "TSK-21-02"
      title: "E02: Lecture Note template + sample"
      status: "pending"
      effort-hours: 2
    - id: "TSK-21-03"
      title: "E03: Research Proposal template + sample"
      status: "pending"
      effort-hours: 2
    - id: "TSK-21-04"
      title: "E04: Thesis Chapter template + sample"
      status: "pending"
      effort-hours: 2
    - id: "TSK-21-05"
      title: "E05: Literature Review Entry template + sample"
      status: "pending"
      effort-hours: 2
    - id: "TSK-21-06"
      title: "E06: Lab Note template + sample"
      status: "pending"
      effort-hours: 2
    - id: "TSK-21-07"
      title: "E07: Case Study template + sample"
      status: "pending"
      effort-hours: 2
---

> [!info] 🗺️ You are here · Knowledge Network
> **Frame:** Task — Education Domain Template Pack
> **Parent project:** [[S20-ProjectBrief-EducationKOS|← Education KOS Project]]
> **Marketplace:** [[S12-ProjectBrief-KOSMarketplace|📋 KOS Marketplace]] (destination for these templates)
> **Full map:** [[S00-MOC-KOSPilotProject|🗺️ View all connections]]

---

## Task Description

Create 7 education-specific Knowledge Frame templates that extend the KOS base template library. These templates go beyond the generic T01–T16 base set to provide university-specific fields, workflows, and sample data.

Each template must include:
1. Full 5-layer YAML schema with education-specific `kf-properties`
2. Complete body with section headers and field guidance
3. One fully populated sample file demonstrating immediate use
4. Navigation callout pointing to this task and the Education project

**Target:** Submit as first-party seed listing to KOS Marketplace at Phase 2 launch.

## Why Education First?

- Universities are early adopters of knowledge management tools
- Students have both the technical comfort and the time to learn new tools
- Academic use cases generate highly shareable, citable content
- University licenses create institutional volume buyers

## Template Specification Highlights

### E01 — Course Brief
Extends `KF-ProjectBrief`. Key added fields:
- `course-code`, `semester`, `credits`, `prerequisite-courses[]`
- `learning-outcomes[]` (mapped to Bloom's Taxonomy levels)
- `assessment-items[]` with weights
- `reading-list[]` (links to E05 Literature Review entries)

### E02 — Lecture Note
Extends `KF-LearningNote`. Key added fields:
- `course-code`, `lecture-number`, `lecturer`, `lecture-date`
- `key-terms[]` with definitions
- `connections-to-previous[]` (links to prior lecture notes)
- `exam-relevance` rating (1–5)

### E05 — Literature Review Entry
Extends `KF-AcademicReference`. Key added fields:
- `research-question-addressed`
- `methodology-type`
- `sample-size` and `context`
- `critique` (what the paper misses)
- `relevance-to-my-research` (personal annotation)

## Connected Frames

| Frame | Type | Relationship |
|-------|------|--------------|
| [[S00-MOC-KOSPilotProject\|🗺️ KOS Pilot Project Map]] | Map of Content | Project overview |
| [[S20-ProjectBrief-EducationKOS\|📋 Education KOS Project]] | Project Brief | Parent project for these templates |
| [[S12-ProjectBrief-KOSMarketplace\|📋 KOS Marketplace]] | Project Brief | Target listing location for finished templates |
| [[S14-Task-GitHubRelease\|✅ GitHub v0.1 Release]] | Task | Base templates must ship first before domain packs |

---
*KOS Sample 21 — Task — Education Template Pack — Pending*
