---
kf-id: "KF-TEMPLATE-VIDEO"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "media-video"
kf-template-version: "1.0.0"

kf-title: "Video: [Title of video]"
kf-created: null
kf-modified: null
kf-published: null
kf-author: null
kf-status: "draft"
kf-visibility: "private"

kf-domain: null
kf-category: "media"
kf-tags:
  - "#media#video#[topic]"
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
  file-path: "99_Attachments/media/"    # relative path to the video file
  file-name: null                        # e.g., interview-2026-03-27.mp4
  file-format: null                      # mp4 | mov | avi | mkv | webm
  file-size-mb: null
  kf-attachment-hash: null              # SHA-256 of the video file — integrity check

  # ── Content metadata ────────────────────────────────────────────────────
  duration-seconds: null                 # total runtime in seconds
  duration-readable: null                # e.g., "1h 23m 45s"
  recorded-date: null
  recorded-location: null
  language: "en"
  resolution: null                       # e.g., "1920x1080"

  # ── Source ──────────────────────────────────────────────────────────────
  source-type: null                      # interview | lecture | documentary | presentation | screen-recording | webinar | other
  source-url: null                       # original URL if downloaded from the web
  channel-or-speaker: null
  organisation: null

  # ── Content index ───────────────────────────────────────────────────────
  chapters:                              # list key moments with timestamps
    - timestamp: null                    # e.g., "00:03:15"
      label: null                        # e.g., "Introduction to blockchain"
  key-speakers: []
  topics-covered: []

  # ── Linked frames ───────────────────────────────────────────────────────
  transcript-frame: null                 # KF-ID of linked T16-MediaTranscript frame
  related-frames: []                     # KF-IDs of frames that analyse this video

  # ── Processing status ────────────────────────────────────────────────────
  transcript-status: "none"              # none | in-progress | complete
  key-insights-extracted: false
  review-complete: false
---

## Video Information

**File:** `[filename]`
**Duration:** [duration]
**Source:** [source-type — speaker/channel — date]
**Location:** `99_Attachments/media/[filename]`

---

## Summary

[2–4 sentences summarising what this video covers and why it was captured in the knowledge base.]

---

## Chapter Index

| Timestamp | Topic |
|-----------|-------|
| 00:00:00 | [Opening / Introduction] |
| | |

---

## Key Insights

[The 3–7 most important points from this video. These are your synthesis — not a transcript.]

1.
2.
3.

---

## Notable Quotes

> [Exact quote from the video, with timestamp]
> — Speaker Name, [00:00:00]

---

## Action Items

- [ ]

---

## Connected Frames

- Transcript: [[]] ← link to T16-MediaTranscript frame when created
- Synthesised in: [[]] ← link to Research Note or Learning Note that uses this video

---

*KOS Template T12 — Media Video — v1.0.0*
