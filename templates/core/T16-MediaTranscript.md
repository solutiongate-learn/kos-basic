---
kf-id: "KF-TEMPLATE-TRANSCRIPT"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "media-transcript"
kf-template-version: "1.0.0"

kf-title: "Transcript: [Title of source media]"
kf-created: null
kf-modified: null
kf-published: null
kf-author: null
kf-status: "draft"
kf-visibility: "private"

kf-domain: null
kf-category: "media"
kf-tags:
  - "#media#transcript#[topic]"
  - "#domain#[domain]#[category]"
  - "#transcript-type#[type]"
  - "#status#draft"

kf-links: []
kf-references: []
kf-rating: null
kf-summary: null

kf-properties:
  # ── Source media ─────────────────────────────────────────────────────────
  source-frame: null                     # KF-ID of the T12-MediaVideo or T13-MediaAudio frame
  source-media-type: null                # video | audio
  source-file: null                      # filename of the original media file
  source-duration-seconds: null

  # ── Transcript metadata ──────────────────────────────────────────────────
  transcript-method: null                # manual | auto-whisper | auto-other | hybrid
  transcript-quality: null              # verbatim | lightly-edited | summarised
  language: "en"
  word-count: null
  speaker-count: null
  speakers-identified: false
  speaker-labels: []                     # e.g., ["S1: Dr. Priya Mehta", "S2: Moderator"]

  # ── Timestamps ──────────────────────────────────────────────────────────
  has-timestamps: false                  # true if [HH:MM:SS] markers are in the text
  timestamp-interval-seconds: null       # e.g., 30 = a timestamp every 30 seconds

  # ── Processing ───────────────────────────────────────────────────────────
  accuracy-reviewed: false
  pii-redacted: false                    # true if personal names/info have been removed
  searchable: true

---

## Source

**Media frame:** [[]] ← link to T12-MediaVideo or T13-MediaAudio frame
**Duration:** [HH:MM:SS]
**Transcribed by:** [method — manual / Whisper / other]
**Quality:** [verbatim / lightly-edited]

---

## Transcript

*[Insert full or partial transcript below. Use [HH:MM:SS] timestamps at regular intervals or at speaker changes. Use speaker labels (S1:, S2:) if multiple speakers.]*

---

[00:00:00] **S1:** [transcript text begins here...]

[00:01:30] **S2:** [response or continuation...]

---

## Transcript Notes

[Any notes on transcript quality: sections that were inaudible, uncertain words marked with [?], background noise periods, etc.]

---

## Connected Frames

- Source media: [[]] ← T12 or T13 frame
- Analysis: [[]] ← Research Note or Learning Note that synthesises this transcript

---

*KOS Template T16 — Media Transcript — v1.0.0*
