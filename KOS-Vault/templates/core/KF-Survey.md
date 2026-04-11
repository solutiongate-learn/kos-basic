---
# ═══════════════════════════════════════════════════════
# KNOWLEDGE OPERATING SYSTEM — Survey / Form Template
# Version: 1.0.0 | Domain: Data Collection / Any
# ═══════════════════════════════════════════════════════
#
# SURVEY TYPES:
#   - CSAT: Customer Satisfaction (1-5 or 1-10 scale)
#   - NPS: Net Promoter Score (0-10 recommendation likelihood)
#   - Likert: Agreement scale (Strongly Disagree to Strongly Agree)
#   - Poll: Quick single-question with defined options
#   - Open: Qualitative open-ended questions
#   - Mixed: Combination of above types
#
# REUSABILITY:
#   Set kf-properties.reusable: true to allow this survey to be
#   forked and reused. Others create a Reference Frame pointing here.

# ── IDENTITY (REQUIRED) ──────────────────────────────────
kf-id: "KF-XXXXXX-0000000000"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

# ── TEMPLATE ─────────────────────────────────────────────
kf-template: "survey"
kf-template-version: "1.0.0"

# ── CONTENT METADATA (REQUIRED) ──────────────────────────
kf-title: "Survey: [Survey Name]"
kf-created: null
kf-author: "your-username"
kf-status: "draft"                      # draft | active | paused | closed | analysed

# ── VISIBILITY ───────────────────────────────────────────
kf-visibility: "public"                 # Surveys are typically public

# ── CLASSIFICATION (REQUIRED: minimum 4 tags) ────────────
kf-domain: "data-collection"
kf-category: "surveys"
kf-tags:
  - "#survey#type#topic"
  - "#audience#segment"
  - "#frequency#once"                   # once | weekly | monthly | quarterly
  - "#status#draft"
  # Add more tags up to 50

# ── RELATIONSHIPS ─────────────────────────────────────────
kf-links: []
kf-references: []                       # Link to project frames, customer insight frames

# ── INTERACTION ──────────────────────────────────────────
kf-rating: null
kf-summary: null

# ── TEMPLATE-SPECIFIC PROPERTIES ─────────────────────────
kf-properties:
  survey-type: null                     # CSAT | NPS | Likert | Poll | Open | Mixed
  target-audience: null                 # Who should answer this survey
  expected-responses: null              # Target number of responses
  question-count: null                  # Total number of questions
  estimated-completion-mins: null       # Time to complete (in minutes)
  reusable: false                       # true: others can fork this survey template
  anonymous: true                       # true: responses don't record respondent identity
  active-from: null                     # YYYY-MM-DD
  active-until: null                    # YYYY-MM-DD (null = no end date)
  response-collection: null             # link | email | embedded | api
  export-format: []                     # csv | excel | json | pdf
  analysis-frame: null                  # KF-ID of the Analysis frame (created after survey closes)
  context: null                         # Why this survey is being conducted

# ── STATUS WORKFLOW ───────────────────────────────────────
# draft → active → paused | closed → analysed
---

## Survey Purpose

<!--
  What decision or action will this survey inform?
  Who is the audience? What will happen with the results?
-->

**Purpose:** [Why this survey exists and what it will be used for]

**Audience:** [Who should complete this — be specific]

**Estimated time:** [X] minutes

---

## Questions

<!--
  QUESTION TYPES:
  - [RATING 1-N]: Numeric scale. Always specify the scale.
  - [MULTIPLE CHOICE]: Fixed options. List all options.
  - [CHECKBOXES]: Multiple selections allowed.
  - [OPEN TEXT]: Free text response.
  - [YES/NO]: Binary choice.
  - [RANKING]: Rank items in order of preference.

  REQUIRED vs OPTIONAL:
  Mark each question *(Required)* or *(Optional)*.
-->

### Section 1: [Section Name] *(optional: remove sections if not needed)*

**Q1.** [Question text] *(Required)*

> Type: [RATING 1-5]
> Scale: 1 = [Label] | 5 = [Label]

---

**Q2.** [Question text] *(Required)*

> Type: [MULTIPLE CHOICE]
> Options:
> - [ ] Option A
> - [ ] Option B
> - [ ] Option C
> - [ ] Other: _______________

---

**Q3.** [Question text] *(Optional)*

> Type: [OPEN TEXT]
> Character limit: 500
> Placeholder: "Please share your thoughts..."

---

### Section 2: [Section Name]

**Q4.** [Question text] *(Required)*

> Type: [YES/NO]
> Follow-up if No: "Q5"

---

**Q5.** [Follow-up question] *(Optional — shown only if Q4 = No)*

> Type: [OPEN TEXT]
> Placeholder: "Please tell us more..."

---

**Q6.** [Closing question — often NPS or overall rating] *(Required)*

> Type: [RATING 0-10]
> Scale: 0 = Not at all likely | 10 = Extremely likely

---

## Response Options Reference

| Type | Options |
|------|---------|
| 5-Point Satisfaction | Very Satisfied / Satisfied / Neutral / Dissatisfied / Very Dissatisfied |
| 5-Point Agreement | Strongly Agree / Agree / Neutral / Disagree / Strongly Disagree |
| 3-Point Simple | Yes / Sometimes / No |
| NPS | 0–10 (0 = would not recommend, 10 = would definitely recommend) |
| Priority | High / Medium / Low |

---

## Analysis Plan

<!--
  When this survey closes, what analysis will be performed?
  Create a new KF-ResearchNote frame with kf-parent-id = this frame's ID
  to document the findings.
-->

**Key questions the analysis will answer:**
1. [Analysis question 1]
2. [Analysis question 2]

**Success threshold:** [What response rate / score indicates success]

**Who will analyse:** [Name / Role]

**Analysis due date:** YYYY-MM-DD

---
*Knowledge Frame — [kf-title] — KOS v1.0*
