---
# ── IDENTITY ──────────────────────────────────────────────
kf-id: "KF-FNDATN-0000000002"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

# ── TEMPLATE ─────────────────────────────────────────────
kf-template: "concept-explainer"
kf-template-version: "1.0.0"

# ── CONTENT METADATA ─────────────────────────────────────
kf-title: "Types of Data: Categorical and Numeric"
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
kf-prerequisites:
  - "KF-FNDATN-0000000001"              # What Is Data?

# ── CLASSIFICATION ────────────────────────────────────────
kf-domain: "foundations"
kf-category: "concept"
kf-tags:
  - "#foundations#concept#data-types"
  - "#level#foundation"
  - "#branch#concept"
  - "#status#draft"

# ── RELATIONSHIPS ─────────────────────────────────────────
kf-links: []

kf-references:
  - "KF-FNDATN-0000000001"              # What Is Data?

# ── INTERACTION ──────────────────────────────────────────
kf-rating: null
kf-summary: "Data divides into two fundamental types: categorical (data that describes groups or labels) and numeric (data that represents measured quantities). This distinction determines which analytical techniques can be applied, how data is stored, and how results are interpreted."

# ── PROPERTIES ───────────────────────────────────────────
kf-properties:
  subject-domain: "Universal Foundations"
  concept-type: "framework"
  first-principles: true
  real-world-relevance: "Every dataset analysis begins with identifying what type each variable is. Use the wrong technique for the data type and your results will be meaningless or misleading."
  common-misconceptions:
    - "Numbers are always numeric data (ZIP codes, phone numbers, and ID numbers are categorical)"
    - "Categorical and qualitative are the same thing (ordinal data has order but no equal spacing)"
    - "You can calculate an average of any number"
  related-concepts:
    - "Variable"
    - "Measurement Scales (Nominal, Ordinal, Interval, Ratio)"
    - "Descriptive Statistics"
    - "Data Visualisation"
  further-reading:
    - "What Is a Variable?"
    - "Measurement Scales"
    - "Choosing the Right Chart for Your Data Type"
---

## What Is It?

Every piece of data belongs to one of two fundamental types: **categorical** or **numeric**. This classification is the first and most important question to ask about any dataset, because the type of data determines everything that follows — how you summarise it, how you visualise it, and which statistical techniques are valid.

**Categorical data** describes group membership or identity. It answers the question "what kind?" rather than "how much?" Examples: a customer's country, a product category, a survey response of "agree/disagree/neutral", a patient's blood type. The values in categorical data are labels or names — they sort things into groups.

Categorical data has an important sub-division. **Nominal** categorical data has no natural order — "red, blue, green" has no inherent ranking. **Ordinal** categorical data has a natural order — "small, medium, large" or "1 star, 2 stars, 3 stars" — but the gaps between categories are not guaranteed to be equal.

**Numeric data** represents measured quantities. It answers the question "how much?" or "how many?" Examples: temperature, revenue, age, number of website visits, test scores. Numeric data can be meaningfully added, subtracted, compared, and averaged (with important exceptions noted below).

Numeric data also has a sub-division. **Discrete** numeric data represents counts — whole numbers that cannot be subdivided (you cannot have 2.3 customers). **Continuous** numeric data represents measurements that can, in principle, take any value within a range (temperature of 23.47°C is perfectly valid).

## Why Does It Matter?

The data type governs which operations are valid. You can calculate the average temperature across 50 cities (numeric). You cannot calculate the "average" country of origin (categorical). You *can* find the most common country of origin — that operation (the mode) is appropriate for categorical data.

Violating this rule — applying numeric operations to categorical data, or treating numeric data as if it were categorical — is one of the most common errors in data analysis. A classic example: ZIP codes are stored as numbers, but calculating the "average ZIP code" is meaningless. ZIP codes are categorical identifiers that happen to be written with digits.

Recognising data types also shapes how you collect data. A survey question asking "Rate your satisfaction from 1 to 5" produces ordinal data — not truly numeric, because the difference between 4 and 5 is not necessarily equal to the difference between 1 and 2. Many analysts treat this as numeric anyway; understanding the trade-off requires knowing the distinction.

## The Core Idea (One Sentence)

> Categorical data labels things into groups; numeric data measures quantities — and the distinction determines which analytical tools are valid.

## A Concrete Example

A retail company maintains a customer table with these columns:

| Column | Example value | Data type |
|--------|--------------|-----------|
| Customer ID | 10482 | Categorical (nominal) — it's an identifier |
| Country | "India" | Categorical (nominal) |
| Membership tier | "Gold" | Categorical (ordinal — Bronze < Silver < Gold) |
| Age | 34 | Numeric (discrete — counted in whole years) |
| Annual spend | 4,820.50 | Numeric (continuous) |
| Satisfaction rating | 4 | Ordinal (debated — often treated as numeric) |
| Active account | true | Categorical (nominal — binary) |

Notice that Customer ID is stored as a number but is categorical — you would never average customer IDs. This is the most important column to get right.

## How It Relates to Other Concepts

- **What Is Data?** ← This frame builds directly on the definition of data as recorded observation
- **Measurement Scales (Nominal/Ordinal/Interval/Ratio)** → The four-level measurement scale is a finer-grained version of this two-level classification
- **Descriptive Statistics** → Different summary statistics apply to different data types (mean for numeric, mode for categorical)
- **Data Visualisation** ↔ Chart selection is driven by data type: bar charts for categorical, histograms for numeric, scatter plots for two numeric variables

## Common Misconceptions

**Misconception:** If it's a number, it's numeric data.
**Reality:** ZIP codes, phone numbers, customer IDs, and year codes are numbers used as labels — they are categorical (nominal) data. The test is: would calculating an average make sense? If no, it's categorical.

**Misconception:** Ordinal and numeric data are equivalent because ordinal data has order.
**Reality:** Ordinal data has a ranked order but the spacing between ranks is not equal or even known. The gap between "satisfied" and "very satisfied" is not the same as the gap between 7°C and 8°C. Using numeric operations on ordinal data without acknowledging this assumption produces results that must be interpreted carefully.

**Misconception:** Binary data (yes/no, 0/1) is numeric.
**Reality:** Binary data is categorical — it describes group membership (yes group vs no group). It can be *encoded* as 0/1 for computational convenience, but it remains categorical in nature.

## Open Questions

- [ ] At what point does ordinal data have enough levels (e.g. a 100-point scale) that treating it as numeric becomes defensible?
- [ ] How do you handle data types in mixed datasets where the same column contains different types across rows?

## Author Notes

The ZIP code / customer ID examples are among the most effective teaching tools for the "numbers aren't always numeric" misconception. Keep this in the frame even as it evolves. The satisfaction rating debate (ordinal vs numeric) is genuinely contested in statistics — acknowledge the debate rather than pretending it's settled.

---
*Knowledge Frame — Types of Data: Categorical and Numeric — KOS v1.0 | Level 1 | foundations*
