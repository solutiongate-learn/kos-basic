# KOS Metadata Schema

## Standard Fields (All Frames)

```yaml
---
kf-id: KF-[TYPE]-[NUMBER]-[DATE]        # Unique ID
kf-template: learning-note               # Template type
kf-status: active                        # active/draft/archived
kf-tags: #learning #productivity         # Discovery tags
---
```

## Common Fields (Context)

```yaml
kf-source-type: "Book"                   # Where learned: Book/Article/Video/Course
kf-source-title: "Deep Work"            # Source name
kf-source-url: "https://..."            # Source link
kf-date-created: 2026-04-11             # Creation date
kf-date-modified: 2026-04-15            # Last edit date
```

## Custom Fields (By Template)

**Learning Notes**: source-type, source-title, source-url  
**Decision Logs**: decision-owner, affected-teams, review-date, status (proposed/approved/implemented)  
**Meeting Minutes**: attendees, meeting-type, next-meeting-date  
**Process Documentation**: process-owner, frequency, review-cycle  

## Minimal Example

```yaml
---
kf-id: KF-LEARN-001-20260411
kf-template: learning-note
kf-status: active
kf-tags: #learning #tools
---

# My Frame Title

Content here...
```

## Complete Example

```yaml
---
kf-id: KF-DECISION-042-20260411
kf-template: decision-log
kf-status: approved
kf-decision-owner: Alice
kf-affected-teams: Engineering, Product
kf-review-date: 2026-07-11
kf-source-type: "Team Meeting"
kf-source-title: "2026-Q2 Architecture Planning"
kf-date-created: 2026-04-11
kf-tags: #architecture #decision #database
---

# Decision: Switch to PostgreSQL
...
```

## Rules

- Required: `kf-id`, `kf-template`, `kf-status`
- Optional: Everything else
- Custom fields: Add your own (prefix with `kf-`)
- Tags: Use #lowercase #with #hashes
- Dates: YYYY-MM-DD format

---

See templates/ folder for examples in each template type.
