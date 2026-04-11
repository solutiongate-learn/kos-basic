---
kf-id: "KF-TEMPLATE-AUDIO"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "media-audio"
kf-template-version: "1.0.0"

kf-title: "Audio: [Title of recording]"
kf-created: null
kf-modified: null
kf-published: null
kf-author: null
kf-status: "draft"
kf-visibility: "private"

kf-domain: null
kf-category: "media"
kf-tags:
  - "#media#audio#[topic]"
  - "#domain#[domain]#[category]"
  - "#source#[source-type]"
  - "#status#draft"

kf-links:
  - url: null
    title: null
    type: "source"

kf-references: []
kf-rating: null
kf-summary: null

kf-properties:
  # ── File reference ──────────────────────────────────────────────────────
  file-path: "99_Attachments/media/"
  file-name: null                        # e.g., podcast-ep042.mp3
  file-format: null                      # mp3 | wav | m4a | ogg | flac | aac
  file-size-mb: null
  kf-attachment-hash: null              # SHA-256 of the audio file

  # ── Content metadata ────────────────────────────────────────────────────
  duration-seconds: null
  duration-readable: null                # e.g., "45m 30s"
  recorded-date: null
  language: "en"
  bitrate-kbps: null

  # ── Source ──────────────────────────────────────────────────────────────
  source-type: null                      # podcast | interview | lecture | meeting-recording | field-recording | voice-note | other
  source-url: null
  podcast-name: null
  episode-number: null
  host: null
  guests: []
  organisation: null

  # ── Content index ───────────────────────────────────────────────────────
  chapters:
    - timestamp: null
      label: null
  topics-covered: []

  # ── Linked frames ───────────────────────────────────────────────────────
  transcript-frame: null                 # KF-ID of linked T16-MediaTranscript frame
  related-frames: []

  # ── Processing status ────────────────────────────────────────────────────
  transcript-status: "none"              # none | in-progress | complete
  key-insights-extracted: false
  review-complete: false
---

## Recording Information

**File:** `[filename]`
**Duration:** [duration]
**Source:** [podcast/interview/recording — host/speaker — date]

---

## Summary

[2–3 sentences on what this audio covers and why it was captured.]

---

## Chapter Index

| Timestamp | Topic |
|-----------|-------|
| 00:00:00 | [Opening] |

---

## Key Insights

[Your distillation of the 3–7 most important points. Synthesis, not transcription.]

1.
2.
3.

---

## Notable Quotes

> [Exact quote with timestamp]
> — Speaker, [00:00:00]

---

## Connected Frames

- Transcript: [[]] ← T16-MediaTranscript frame
- Synthesised in: [[]]

---

*KOS Template T13 — Media Audio — v1.0.0*
