---
# ═══════════════════════════════════════════════════════════════
# KOS TEMPLATE 06 — Survey Question Frame
# Version: 1.0.0
#
# USAGE:
#   One Survey Question frame per question in a survey.
#   Set kf-parent-id to the Survey Master frame's KF-ID.
#   Questions are reusable: the same question frame can be
#   referenced by multiple Survey Master frames.
#   Each response is a child frame of the question frame.
# ═══════════════════════════════════════════════════════════════

kf-id: "KF-XXXXXX-0000000000"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null           # SET THIS: KF-ID of the parent Survey Master frame
kf-chain: []

kf-template: "survey-question"
kf-template-version: "1.0.0"

kf-title: "Q[NUMBER]: [Question Text — short label]"
kf-created: null
kf-author: "your-username"
kf-status: "draft"           # draft | active | retired

kf-visibility: "public"      # Questions are usually public

kf-domain: "data-collection"
kf-category: "survey-questions"
kf-tags:
  - "#survey#question#topic"
  - "#question-type#rating"   # rating | multiple-choice | open | yes-no | likert | ranking | checkbox
  - "#status#draft"
  - "#reusable#true"           # true if this question can be reused in other surveys

kf-links: []
kf-references: []
kf-rating: null
kf-summary: null

kf-properties:
  question-number: null        # Integer: position in the survey (e.g. 1, 2, 3)
  question-text: null          # Full question text as shown to respondents
  question-type: null          # rating | multiple-choice | open | yes-no | likert | ranking | checkbox
  required: true               # true | false
  character-limit: null        # For open text: max characters (null = unlimited)

  # For rating questions:
  scale-min: null              # e.g. 1
  scale-max: null              # e.g. 10
  scale-min-label: null        # e.g. "Not at all"
  scale-max-label: null        # e.g. "Extremely"

  # For multiple choice / checkbox questions:
  options: []                  # List of answer options
  allow-multiple: false        # true for checkbox (select many), false for radio (select one)
  include-other: false         # true if "Other: ___" option is available

  # For Likert scale:
  likert-scale: []             # e.g. ["Strongly Agree", "Agree", "Neutral", "Disagree", "Strongly Disagree"]

  # For ranking:
  items-to-rank: []            # List of items respondents rank by preference

  # Conditional logic:
  show-if-question: null       # Question number whose answer triggers this question
  show-if-answer: null         # The answer value that triggers display of this question

  # Response data (populated as responses arrive):
  response-count: 0
  response-summary: {}         # Auto-populated: {option: count} or {avg: N, min: N, max: N}
  last-updated: null
---

## Question

> **[Write the full question text here as it will appear to respondents]**

## Answer Format

**Type:** [rating | multiple choice | open text | yes/no | Likert | ranking]

<!-- Fill in the appropriate section below and delete the others -->

### If Rating:
Scale: [MIN] to [MAX]
[MIN] = [what lowest score means]
[MAX] = [what highest score means]

### If Multiple Choice / Checkbox:
- [ ] Option A
- [ ] Option B
- [ ] Option C
- [ ] Option D
- [ ] Other: _______________

### If Open Text:
Prompt: [Placeholder text shown in the text box]
Character limit: [N or "unlimited"]

### If Yes / No:
- [ ] Yes → [follow-up question number if applicable]
- [ ] No → [follow-up question number if applicable]

### If Likert:
- [ ] Strongly Agree
- [ ] Agree
- [ ] Neither Agree nor Disagree
- [ ] Disagree
- [ ] Strongly Disagree

## Design Notes

<!-- Why this question is asked. What insight it provides. How to interpret responses. -->

[Notes for the survey designer and analyst]

## Response Summary

<!-- Updated after survey closes. Or use Datacore query to aggregate from response frames. -->

| Metric | Value |
|--------|-------|
| Total responses | 0 |
| [Key metric] | — |

---
*KOS Template 06 — Survey Question — v1.0.0*
