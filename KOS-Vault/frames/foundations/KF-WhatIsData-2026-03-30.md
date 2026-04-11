---
# ── IDENTITY ──────────────────────────────────────────────
kf-id: "KF-FNDATN-0000000001"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

# ── TEMPLATE ─────────────────────────────────────────────
kf-template: "concept-explainer"
kf-template-version: "1.0.0"

# ── CONTENT METADATA ─────────────────────────────────────
kf-title: "What Is Data?"
kf-created: "2026-03-30T00:00:00Z"
kf-author: "sudhanshu-singh"
kf-status: "draft"

# ── VISIBILITY ───────────────────────────────────────────
kf-visibility: "public"

# ── LEARNING METADATA ────────────────────────────────────
kf-level: 1
kf-audience:
  - "learner"
  - "practitioner"
  - "educator"
kf-branch: "concept"
kf-prerequisites: []

# ── CLASSIFICATION ────────────────────────────────────────
kf-domain: "foundations"
kf-category: "concept"
kf-tags:
  - "#foundations#concept#data"
  - "#level#foundation"
  - "#branch#concept"
  - "#status#draft"

# ── RELATIONSHIPS ─────────────────────────────────────────
kf-links:
  - url: "https://data.gov/"
    title: "US Government Open Data Portal"
    type: "reference"
    description: "Open-licensed public datasets — illustrates data in the real world"
  - url: "https://ourworldindata.org/"
    title: "Our World in Data"
    type: "reference"
    description: "CC BY licensed data and visualisations across global topics"

kf-references: []

# ── INTERACTION ──────────────────────────────────────────
kf-rating: null
kf-summary: "Data is raw, unprocessed facts recorded about the world — numbers, text, images, or any other observation before meaning has been assigned to it. Understanding what data is, and what it is not, is the first step in any analytical or knowledge work."

# ── PROPERTIES ───────────────────────────────────────────
kf-properties:
  subject-domain: "Universal Foundations"
  concept-type: "definition"
  first-principles: true
  real-world-relevance: "Every analytical system, machine learning model, business decision tool, and scientific study begins with data. Without clarity on what data is, everything built on top is on unstable ground."
  common-misconceptions:
    - "Data and information are the same thing"
    - "More data is always better"
    - "Data is objective — it has no bias"
  related-concepts:
    - "Information"
    - "Knowledge"
    - "Signal vs Noise"
    - "Variable"
    - "Observation"
  further-reading:
    - "Types of Data"
    - "What Is a Variable?"
    - "The DIKW Hierarchy (Data → Information → Knowledge → Wisdom)"
---

## What Is It?

Data is recorded observations about the world. A temperature reading. A survey response. A photograph. A timestamp. A transaction amount. Each of these is a piece of data — a raw fact, captured before any meaning has been applied to it.

The word *data* comes from the Latin *datum*, meaning "something given." That etymology is precise: data is what is given to us by the world, before we interpret it. It is the raw material of all analytical and knowledge work.

Data can take many forms. Numbers (like 23.5, or 1,400,000). Text (like a customer complaint or a news headline). Categorical labels (like "red", "medium", or "approved"). Binary signals (like yes/no, on/off, 1/0). Images, audio, and video are also data — structured collections of numeric values representing pixels or waveforms. The form matters less than the fundamental nature: data is a record of something that happened or was observed.

What data is *not* is equally important. Data is not information — not yet. Information arises when data is interpreted in context. A number like "37.2" is data. "The patient's temperature is 37.2°C, which is normal" is information. The act of giving data meaning — by combining it with context, comparison, and reasoning — is the step that turns data into something useful.

## Why Does It Matter?

Every analytical, scientific, and business system is built on data. If you cannot define what data is with precision, you cannot ask the right questions about where it came from, what it represents, or how reliable it is.

Understanding that data is a *representation* of reality — not reality itself — is critical. Data is always collected through some instrument (a thermometer, a survey, a sensor, a database form), and that instrument introduces limitations. The thermometer has precision limits. The survey question has interpretation bias. The sensor has a detection threshold. Recognising these limitations is what separates careful analysis from careless analysis.

Data also drives decisions, and bad data drives bad decisions. Knowing what data is, how it is collected, and what biases it might carry is not an optional technical detail — it is the foundation of intellectual honesty in any field.

## The Core Idea (One Sentence)

> Data is a recorded observation of the world — raw, uninterpreted fact that becomes useful only when given context and meaning.

## A Concrete Example

A hospital records the following about a patient visit:

- Arrival time: 14:32
- Age: 47
- Presenting complaint: "chest pain"
- Blood pressure: 128/84
- Outcome: discharged

Each of these values is *data* — a recorded observation. Together, they begin to tell a story, but the story only emerges when a clinician interprets them in the context of medical knowledge. The data does not say "this patient is healthy" or "this patient needs urgent care" — that is information, derived by applying knowledge to data.

## How It Relates to Other Concepts

- **Information** ← Data becomes information when interpreted in context and given meaning
- **Types of Data** → Understanding what data is leads to classifying data by its structure and measurement type
- **Variable** → Each column in a dataset represents a variable — a specific attribute being observed
- **Signal vs Noise** ↔ Not all data is equally useful; distinguishing signal from noise is a core skill built on this foundation

## Common Misconceptions

**Misconception:** Data and information are the same thing.
**Reality:** Data is raw observation; information is data interpreted in context. The number 23 is data. "23 customers abandoned their cart today, up from 11 yesterday" is information.

**Misconception:** More data is always better.
**Reality:** Volume does not compensate for poor quality, irrelevance, or measurement error. A small, clean, relevant dataset almost always outperforms a large, noisy, poorly-collected one.

**Misconception:** Data is objective — numbers don't lie.
**Reality:** Data is collected by humans using instruments designed by humans to measure things chosen by humans. Every stage introduces choices and potential bias. Data reflects the perspective and priorities of whoever collected it.

## Open Questions

- [ ] How do we measure data quality? What makes a dataset "good"?
- [ ] How does the DIKW hierarchy (Data → Information → Knowledge → Wisdom) apply to KOS frame design?
- [ ] What is the minimum viable data needed to answer a question reliably?

## Author Notes

Foundation 0 frame — no prerequisites. This is the true starting point for all domain knowledge in KOS. The misconceptions section is the most important part of this frame — address these early and learners will make fewer errors downstream.

---
*Knowledge Frame — What Is Data? — KOS v1.0 | Level 1 | foundations*
