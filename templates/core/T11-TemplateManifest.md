---
kf-id: "KF-MANIFEST-TEMPLATE"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "template-manifest"
kf-template-version: "1.0.0"

kf-title: "Template Manifest — [Your Template Name]"
kf-created: null
kf-published: null
kf-author: "[contributor-name]"
kf-status: "draft"
kf-visibility: "public"

kf-domain: "[domain]"
kf-category: "community-template"
kf-tags:
  - "#community#template#[domain]"
  - "#contributor#[contributor-name]"
  - "#base#[base-template-name]"
  - "#kos-template#v1"

kf-links: []
kf-references: []
kf-rating: null
kf-summary: "[One sentence: what this template is for and who it is designed for.]"

# ══════════════════════════════════════════════════════════════════════════
# KOS COMMUNITY SHARING BLOCK — Metadata for packaging and sharing templates
# All fields are optional unless marked (mandatory).
# ══════════════════════════════════════════════════════════════════════════
kf-sharing:
  # ── Identity ─────────────────────────────────────────────────────────
  sharing-id: null                 # Assigned by KOS community registry (if applicable)
  contributor: "[Your Name]"       # Your name or GitHub handle for community credit
  template-version: "1.0.0"        # Your semantic version — increment on updates

  # ── Derivation — MANDATORY ────────────────────────────────────────────
  base-template: "[kf-template-value]"  # e.g., "research-note" — must match a KOS official template
  base-version: "1.0.0"                  # Version of the KOS base template this derives from
  compatibility: "KOS-v1.0+"            # Minimum KOS version required

  # ── What this template adds / removes vs base ─────────────────────────
  fields-added:                     # List every new kf-properties field you add
    - "example-field-1"
    - "example-field-2"
  fields-removed:                   # List any base fields your template omits
    - null                          # (null if none removed)
  fields-modified:                  # List base fields whose purpose you've changed
    - null                          # (null if none modified)

  # ── Domain & Audience ────────────────────────────────────────────────
  domain: "[domain]"                # e.g., healthcare, legal, education, agritech, hr, research
  target-profession: "[role]"       # e.g., "Clinical nurse, ward sister, nurse educator"
  target-org-size: "[size]"         # individual | small-team | community | any
  language: "en"                    # ISO 639-1 language code

  # ── Community Links (optional) ──────────────────────────────────────────
  repository-url: null              # (optional) GitHub or other repo URL for this template
  documentation-url: null           # (optional) URL to your own docs for this template
  license: "MIT"                    # Template license (MIT, CC-BY, CC-BY-SA, etc.)

  # ── Help & Feedback ────────────────────────────────────────────────────
  community-channel: "KOS Discord"  # Where community members can discuss/ask questions
  report-issues-url: null           # (optional) GitHub issues or feedback form URL

# ══════════════════════════════════════════════════════════════════════════
# YOUR TEMPLATE'S DOMAIN-SPECIFIC PROPERTIES
# Below this line: define the fields specific to your template.
# These must be listed in kf-sharing.fields-added above.
# ══════════════════════════════════════════════════════════════════════════
kf-properties:
  # Inherit all base template fields, then add your domain-specific fields:
  example-field-1: null             # Replace with your actual field name and default
  example-field-2: null             # Replace with your actual field name and default
  # ...add as many as needed for your domain
---

## [Your Template Name]

**Contributor:** [Your Name] | **Base:** [KOS Base Template] | **Version:** 1.0.0

> [One paragraph describing the professional context this template serves. Who uses it, in what situation, and what problem it solves. Be specific — not "useful for healthcare" but "used by district hospital nurses to document bedside assessment findings during morning rounds, capturing vital signs, nursing diagnosis, and immediate care actions in a single structured frame."]

---

## Purpose

[2–3 sentences on the domain need this template addresses. Why does the existing KOS base template fall short for this use case? What domain knowledge is encoded in the added fields?]

---

## Fields Guide

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| example-field-1 | text | Yes | [What this field captures and why] |
| example-field-2 | number | No | [What this field captures and how to fill it] |

*For base template fields, refer to the base template documentation.*

---

## Usage Instructions

1. Copy this template to `KOS-Vault/templates/community/[your-template-name].md`
2. Duplicate the file for each new frame (never edit the template directly)
3. Fill in the frontmatter fields — see the Fields Guide above
4. Write your content in the body sections below the frontmatter
5. When the frame is complete and reviewed, run `publish-frame.py` to hash-lock it

---

## Workflow Integration

[Describe how this template fits into a larger professional workflow. Which other KOS templates does it connect with? What does a user do before and after creating a frame of this type? Optionally, describe the output formats and downstream uses of the data.]

---

## Sample Frame

*See the sample .md file included in this template package for a fully populated example with realistic (not null) data.*

---

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | [Date] | Initial release |

---

## Contributor Notes

[Any domain-specific guidance that community members need to use this template effectively. Include professional standards or guidelines that informed the field design. Keep this factual — do not make clinical, legal, or financial recommendations.]

---

## Community Sharing

This template is part of the KOS community. You are welcome to:
- Use this template freely in your own KOS vault
- Modify it for your specific needs
- Share improvements back with the community
- Fork or adapt it for other domains (respecting the license)

If you improve this template, consider sharing your changes with the community through GitHub issues or pull requests. Community contributions help make KOS better for everyone.

---

*KOS Community Template Manifest — T11 — v1.0.0 — Free and open source*
