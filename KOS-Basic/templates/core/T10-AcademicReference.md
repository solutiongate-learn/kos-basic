---
# ═══════════════════════════════════════════════════════════════
# KOS TEMPLATE 10 — Academic Reference Frame
# Version: 1.0.0
#
# USAGE:
#   One frame per paper, book, report, or other reference source.
#   Use citation-key as a stable identifier (e.g. Smith2024KM).
#   kf-links[0] should always be the DOI or primary URL.
#   For Zotero users: Zotero Integration plugin can auto-populate
#   many fields from Zotero library entries.
#
# NAMING: KF-Ref-[AuthorYear]-[ShortTitle].md
#   e.g. KF-Ref-Nakamoto2008-Bitcoin.md
# ═══════════════════════════════════════════════════════════════

kf-id: "KF-XXXXXX-0000000000"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null           # Set if this is a note on a note (meta-reference)
kf-chain: []

kf-template: "academic-reference"
kf-template-version: "1.0.0"

kf-title: "Ref: [Author Year] — [Short Title]"
kf-created: null
kf-author: "your-username"
kf-status: "draft"           # draft | verified | published | retracted

kf-visibility: "private"     # References with personal notes are usually private

kf-domain: "research"
kf-category: "references"
kf-tags:
  - "#reference#type#topic"   # e.g. #reference#journal#machine-learning
  - "#author#lastname"
  - "#year#YYYY"
  - "#status#draft"

kf-links:
  - url: null                 # DOI link: https://doi.org/10.XXXX/xxxxx
    title: "DOI"
    type: "source"
  # - url: null               # PDF location (local path or URL)
  #   title: "Full Text PDF"
  #   type: "reference"

kf-references: []            # KF-IDs of frames that cite or are informed by this reference
kf-rating: null              # 1-10: your assessment of this source's quality and relevance
kf-summary: null

kf-properties:
  # Bibliographic fields
  citation-key: null          # e.g. Smith2024KM — used for in-text citation
  reference-type: null        # journal-article | book | book-chapter | conference-paper |
                              # report | thesis | website | preprint | dataset | standard
  authors: []                 # List: ["Last, First", "Last, First"]
  year: null                  # Publication year (integer)
  title: null                 # Full title of the paper/book/article
  journal-or-publisher: null  # Journal name or publisher name
  volume: null                # Journal volume number
  issue: null                 # Journal issue number
  pages: null                 # e.g. "123-145"
  doi: null                   # DOI without https://doi.org/ prefix
  isbn-or-issn: null
  edition: null               # For books
  conference: null            # For conference papers

  # Access and status
  open-access: null           # true | false
  pdf-local: null             # Local path to PDF in /attachments/
  language: "English"
  peer-reviewed: null         # true | false | unknown
  retracted: false            # true if the paper has been retracted

  # Research relevance
  relevance-score: null       # 1-5: how relevant is this to your current research?
  key-contribution: null      # One sentence: what is the main contribution of this work?
  methodology: null           # Research method used in this paper
  sample-size: null           # For empirical studies
  study-type: null            # RCT | meta-analysis | observational | theoretical | review | case-study

  # Citation tracking
  times-cited: null           # From Google Scholar or similar (approximate)
  cited-by: []                # KF-IDs of your own frames that cite this reference
  cites: []                   # KF-IDs of references that this paper cites (if in your vault)
  zotero-key: null            # Zotero item key for Zotero Integration plugin sync
---

## Citation

<!-- Full citation in your preferred style. Pandoc can auto-generate from the fields above. -->

[Author(s)]. ([Year]). *[Title]*. [Journal/Publisher]. [DOI/URL]

## Abstract

<!-- Paste the abstract here or write a condensed version in your own words. -->

[Abstract or summary of the paper's content]

## Key Contribution

> [One sentence: what is the single most important thing this paper contributes to knowledge?]

## Methodology Summary

[How was the research conducted? What data, methods, or framework was used?]

## Key Findings

- [Finding 1 — use your own words, do not reproduce large passages verbatim]
- [Finding 2]
- [Finding 3]

## Relevance to My Work

<!-- Why are you reading this? How does it connect to your current frames? -->

[How this reference informs your research, project, or knowledge base]

## Critical Assessment

**Strengths:** [What this paper does well]

**Limitations:** [Weaknesses, gaps, or areas where the findings may not generalise]

**Reliability:** [Is the methodology sound? Is the journal reputable? Any conflicts of interest?]

## Key Quotes

<!-- Maximum one short quote (under 15 words) per reference. Copyright rules apply. -->

> "[Short quote]" — p. [page number]

## Application Notes

[Specific ways you plan to use or cite this reference in your own work]

## Connected Frames

<!-- Obsidian wikilinks to related frames in your vault -->

- Related research: [[]]
- Applied in project: [[]]
- Contradicted by: [[]]

---
*KOS Template 10 — Academic Reference — v1.0.0*
