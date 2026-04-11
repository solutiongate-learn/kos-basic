# KOS Template Catalog

**Complete Reference of All Built-In Templates**

This catalog shows all 20+ templates included in KOS. Each template extends the core 7 fields with domain-specific fields for your use case.

---

## 🎓 Knowledge Templates (6)

For learning, teaching, and knowledge management.

### 1. KF-Concept
**Define a single idea, concept, or definition**

Core use: Learning materials, educational content, explanations

Added fields:
```yaml
kf-level: 1              # 1=intro, 2=intermediate, 3=advanced
kf-domain: "knowledge"   # Subject area
kf-estimated-time: "15m" # How long to understand
kf-prerequisites: []     # What to learn first
```

Example: "What is a blockchain?", "Machine learning basics", "Photosynthesis explained"

---

### 2. KF-Technique
**Step-by-step how-to guide or methodology**

Core use: Tutorials, procedures, methods, workflows

Added fields:
```yaml
kf-level: 1
kf-domain: "knowledge"
kf-difficulty: "medium"
kf-estimated-time: "30m"
kf-tools-needed: []
```

Example: "How to use Git", "Write a research paper", "Design a database"

---

### 3. KF-Implementation
**Practical code or working implementation**

Core use: Code examples, scripts, sample projects

Added fields:
```yaml
kf-language: "python"    # Programming language
kf-language-version: "3.10"
kf-dependencies: []
kf-difficulty: "medium"
kf-time-to-run: "5m"
```

Example: "Python data analysis script", "React component", "SQL optimization tips"

---

### 4. KF-Comparison
**Compare two or more approaches, tools, concepts**

Core use: Decision guides, pros/cons, alternative analysis

Added fields:
```yaml
kf-comparing: ["A", "B", "C"]  # What's being compared
kf-comparison-dimensions: ["cost", "ease", "performance"]
kf-recommendation: "A"
```

Example: "React vs Vue", "SQL vs NoSQL", "Cloud providers comparison"

---

### 5. KF-LearningPath
**Ordered sequence of frames for complete learning**

Core use: Courses, curricula, structured learning

Added fields:
```yaml
kf-estimated-total-time: "40 hours"
kf-path-steps: [
  { order: 1, kf-id: "KF-001-xxx", title: "Basics" },
  { order: 2, kf-id: "KF-002-xxx", title: "Intermediate" }
]
kf-difficulty-progression: "beginner to advanced"
```

Example: "Learn Python in 30 days", "Data Science bootcamp", "Web development path"

---

### 6. KF-GlossaryTerm
**Define a single term or piece of jargon**

Core use: Definitions, terminology, vocabulary building

Added fields:
```yaml
kf-term: "blockchain"
kf-pronunciation: "/ˈblɑːktʃeɪn/"
kf-etymology: "compound: block + chain"
kf-synonyms: ["distributed ledger", "DLT"]
kf-related-terms: ["cryptography", "consensus"]
```

Example: "API", "RESTful", "Microservices", "DevOps"

---

## 📦 Asset Templates (6)

For managing creative and digital assets.

### 7. KF-Image
**Manage images: photos, icons, illustrations, designs**

Core use: Brand assets, marketing materials, design elements

Added fields:
```yaml
kf-asset-type: "image"
kf-file-path: "99_Attachments/media/logo.png"
kf-dimensions: "1920x1080"
kf-color-space: "RGB"
kf-file-format: "PNG"
kf-file-size: "2.4 MB"
kf-usage-rights: "internal-only"
kf-export-formats: ["PNG", "JPG", "SVG", "WebP"]
```

Example: Company logo, hero image, icon set, illustration

---

### 8. KF-Video
**Manage videos: recordings, demos, tutorials**

Core use: Marketing videos, tutorials, training materials

Added fields:
```yaml
kf-asset-type: "video"
kf-file-path: "99_Attachments/media/demo-video.mp4"
kf-dimensions: "1920x1080"
kf-duration: "2:34"
kf-file-format: "MP4"
kf-file-size: "154 MB"
kf-fps: "30"
```

Example: Product demo, training video, promotional content

---

### 9. KF-Document
**Manage documents: PDFs, Word files, spreadsheets**

Core use: Reports, contracts, specifications, forms

Added fields:
```yaml
kf-asset-type: "document"
kf-file-path: "99_Attachments/media/contract.pdf"
kf-file-format: "PDF"
kf-file-size: "1.2 MB"
kf-page-count: "8"
kf-searchable: true
```

Example: Contract template, specification document, research paper

---

### 10. KF-Audio
**Manage audio files: podcasts, music, voice recordings**

Core use: Podcasts, music tracks, voice notes, audio interviews

Added fields:
```yaml
kf-asset-type: "audio"
kf-file-path: "99_Attachments/media/podcast-ep1.mp3"
kf-duration: "45:30"
kf-file-format: "MP3"
kf-bitrate: "192 kbps"
kf-sample-rate: "44100 Hz"
```

Example: Podcast episode, music track, interview recording

---

### 11. KF-3DModel
**Manage 3D models: CAD files, meshes, game assets**

Core use: Product models, architectural visualization, game content

Added fields:
```yaml
kf-asset-type: "3d-model"
kf-file-path: "99_Attachments/media/car-model.gltf"
kf-dimensions: "5m x 2m x 1.5m"
kf-file-format: "GLTF"
kf-polygon-count: "50000"
```

Example: Product CAD model, architectural rendering, game asset

---

### 12. KF-Component
**Manage design components: UI elements, icons, patterns**

Core use: Design system components, reusable elements

Added fields:
```yaml
kf-asset-type: "component"
kf-component-type: "button"
kf-design-system: "Material Design"
kf-variants: ["primary", "secondary", "disabled"]
kf-usage-documentation: "See our design guide"
```

Example: Button component, card pattern, navigation menu

---

## 🏢 Organization Templates (6)

For managing teams, work, and organizational structures.

### 13. KF-Project
**Manage projects: initiatives, campaigns, goals**

Core use: Project tracking, portfolio management

Added fields:
```yaml
kf-project-status: "active"    # planning|active|completed|on-hold
kf-start-date: "2026-04-01"
kf-end-date: "2026-06-30"
kf-budget: "$150,000"
kf-team: ["alice@company.com", "bob@company.com"]
kf-stakeholders: ["cto", "product-lead"]
kf-objectives: ["Increase conversion by 20%", "Reduce load time"]
```

Example: Website redesign, mobile app launch, marketing campaign

---

### 14. KF-Task
**Manage tasks: work items, assignments, subtasks**

Core use: Task lists, sprints, assignments

Added fields:
```yaml
kf-task-status: "in-progress"  # backlog|in-progress|done|blocked
kf-assigned-to: "alice@company.com"
kf-priority: "high"            # low|medium|high|critical
kf-due-date: "2026-04-15"
kf-estimated-hours: "8"
kf-actual-hours: "6.5"
kf-depends-on: ["KF-task-001"]
kf-parent-project: "KF-project-123"
```

Example: "Fix login bug", "Design dashboard mockup", "Write API docs"

---

### 15. KF-Person
**Manage people: team members, contacts, roles**

Core use: Team directory, org structure, contact management

Added fields:
```yaml
kf-role: "Senior Engineer"
kf-email: "alice@company.com"
kf-phone: "+1-555-0123"
kf-department: "Engineering"
kf-reports-to: "bob@company.com"
kf-skills: ["Python", "React", "AWS"]
kf-start-date: "2023-01-15"
kf-location: "San Francisco"
```

Example: Team member profile, contractor record, advisor contact

---

### 16. KF-Department
**Manage departments: organizational units, teams**

Core use: Org structure, team management, reporting

Added fields:
```yaml
kf-department-name: "Engineering"
kf-head: "bob@company.com"
kf-team-size: 12
kf-budget: "$2,400,000"
kf-focus-areas: ["Backend", "Infra", "DevOps"]
kf-sub-teams: ["KF-dept-backend", "KF-dept-frontend"]
```

Example: Engineering, Marketing, Sales, Operations department

---

### 17. KF-Process
**Manage processes: procedures, SOPs, workflows**

Core use: Documentation, compliance, process improvement

Added fields:
```yaml
kf-process-owner: "alice@company.com"
kf-frequency: "weekly"         # once|daily|weekly|monthly|quarterly|yearly
kf-duration: "30 minutes"
kf-steps: [
  { order: 1, action: "Check email", owner: "alice" },
  { order: 2, action: "Review tickets", owner: "team" }
]
kf-tools-used: ["Slack", "Jira"]
kf-last-reviewed: "2026-03-15"
```

Example: Onboarding process, release process, incident response

---

### 18. KF-Meeting
**Manage meetings: standup, reviews, decision-making**

Core use: Meeting agendas, minutes, decisions

Added fields:
```yaml
kf-meeting-type: "standup"     # standup|sync|review|planning
kf-attendees: ["alice", "bob", "carol"]
kf-scheduled-date: "2026-04-01T14:00:00Z"
kf-duration-minutes: "30"
kf-agenda: ["Sprint progress", "Blockers", "Next week"]
kf-decisions-made: ["Use React 18", "Deploy Friday"]
kf-action-items: ["alice: finish API", "bob: review PR"]
```

Example: Team standup, product review, engineering sync

---

## 💼 Business Templates (5)

For CRM, sales, and business operations.

### 19. KF-Customer
**Manage customers: accounts, relationships, contacts**

Core use: CRM, customer data, relationship tracking

Added fields:
```yaml
kf-customer-type: "prospect"   # prospect|customer|partner|competitor
kf-company-name: "Acme Corp"
kf-industry: "Tech"
kf-primary-contact: "john@acme.com"
kf-phone: "+1-555-0100"
kf-website: "acme.com"
kf-annual-revenue: "$10M"
kf-deal-stage: "negotiation"
kf-account-owner: "alice@company.com"
```

Example: B2B client, enterprise account, partner company

---

### 20. KF-Deal
**Manage deals: sales opportunities, contracts, agreements**

Core use: Sales pipeline, revenue tracking, negotiation

Added fields:
```yaml
kf-deal-status: "in-progress"  # prospect|negotiation|won|lost
kf-customer: "KF-customer-123"
kf-deal-value: "$50,000"
kf-deal-size: "enterprise"
kf-expected-close-date: "2026-05-15"
kf-probability: "75%"          # Sales confidence
kf-sales-owner: "alice@company.com"
kf-decision-makers: ["john@acme.com", "jane@acme.com"]
```

Example: Annual contract, feature licensing, consulting engagement

---

### 21. KF-Invoice
**Manage invoices: billing, payments, transactions**

Core use: Financial tracking, accounts receivable, revenue

Added fields:
```yaml
kf-invoice-number: "INV-2026-0042"
kf-customer: "KF-customer-123"
kf-amount: "$50,000"
kf-currency: "USD"
kf-issue-date: "2026-03-31"
kf-due-date: "2026-04-30"
kf-status: "paid"              # draft|sent|paid|overdue
kf-payment-method: "wire-transfer"
kf-line-items: [
  { description: "Software license", quantity: 1, price: "$50,000" }
]
```

Example: Customer invoice, vendor bill, payment record

---

### 22. KF-Product
**Manage products: offerings, SKUs, catalog items**

Core use: Product catalog, inventory, pricing

Added fields:
```yaml
kf-product-name: "Cloud Analytics Platform"
kf-sku: "CAP-PROFESSIONAL"
kf-category: "Software as a Service"
kf-price: "$999/month"
kf-currency: "USD"
kf-description: "Enterprise analytics platform"
kf-target-market: "Mid-market tech companies"
kf-launched: "2023-06-15"
kf-status: "active"            # planned|active|discontinued
```

Example: SaaS offering, physical product, digital service

---

### 23. KF-Feature
**Manage features: roadmap items, capabilities, enhancements**

Core use: Product roadmap, feature tracking

Added fields:
```yaml
kf-feature-name: "Dark mode support"
kf-feature-status: "in-development"  # planned|in-development|released|deprecated
kf-priority: "high"
kf-target-release: "2026-Q2"
kf-owner: "alice@company.com"
kf-acceptance-criteria: [
  "UI renders correctly in dark mode",
  "Performance same as light mode",
  "Mobile support"
]
kf-design-doc: "KF-design-darkmode"
```

Example: Mobile support, payments integration, reporting dashboard

---

## ⚙️ Operational Templates (4)

For processes, decisions, and incident management.

### 24. KF-Checklist
**Create checklists: verification, onboarding, QA**

Core use: Checklists, verification, quality assurance

Added fields:
```yaml
kf-checklist-type: "onboarding"  # verification|onboarding|qa|deployment
kf-items: [
  { task: "Set up email account", checked: true },
  { task: "Configure IDE", checked: false },
  { task: "Review code of conduct", checked: true }
]
kf-completion-percentage: "67%"
kf-responsible-person: "alice@company.com"
```

Example: New employee onboarding, release QA, security audit

---

### 25. KF-Decision
**Document decisions: ADRs, choices, approvals**

Core use: Decision records, architecture decisions, policy

Added fields:
```yaml
kf-decision: "Use PostgreSQL for primary database"
kf-status: "approved"          # proposed|discussed|approved|rejected|revisited
kf-decision-date: "2026-03-20"
kf-decision-makers: ["alice@company.com", "bob@company.com"]
kf-context: "Evaluated SQL vs NoSQL options"
kf-options-considered: ["PostgreSQL", "MongoDB", "DynamoDB"]
kf-chosen-option: "PostgreSQL"
kf-rationale: "ACID compliance, cost, team expertise"
kf-alternatives-rejected: "MongoDB (not strongly typed)"
```

Example: Technology choice, hiring decision, budget approval

---

### 26. KF-Incident
**Document incidents: bugs, outages, crises**

Core use: Incident tracking, postmortems, learning

Added fields:
```yaml
kf-incident-type: "outage"     # bug|outage|security|data-loss
kf-severity: "critical"        # low|medium|high|critical
kf-start-time: "2026-03-31T14:30:00Z"
kf-end-time: "2026-03-31T15:45:00Z"
kf-duration: "1 hour 15 min"
kf-impact: "10,000 users unable to login"
kf-root-cause: "Database connection pool exhausted"
kf-responsible-person: "alice@company.com"
kf-resolution: "Scaled database connections, deployed fix"
```

Example: Prod outage, data loss incident, security breach

---

### 27. KF-Lesson
**Document lessons: postmortems, retrospectives, insights**

Core use: Learning from incidents, team retrospectives

Added fields:
```yaml
kf-lesson-from: "KF-incident-123"  # Related incident/event
kf-lesson-type: "postmortem"   # postmortem|retrospective|review
kf-date: "2026-04-01"
kf-what-happened: "Database became bottleneck during traffic spike"
kf-why-happened: "Didn't anticipate 10x traffic from viral post"
kf-what-we-learned: "Need better load testing, autoscaling"
kf-what-we'll_do: [
  "Implement load testing in CI/CD",
  "Set up autoscaling alerts",
  "Document capacity planning process"
]
```

Example: Incident postmortem, sprint retrospective, project review

---

## 🎨 How Templates Work

**All templates:**
- Extend the 7 core required fields
- Are optional (use only what you need)
- Can be customized for your organization
- Mix and match in your vault

**Example: Your vault might use:**
- Knowledge templates for training materials
- Asset templates for brand guidelines
- Project and Task templates for project management
- Customer and Deal templates for sales
- Decision and Lesson templates for governance

**One system. Infinite uses.**

---

## 📝 Creating Your Own Template

See `CUSTOMIZE-GUIDE.md` for how to:
- Create custom templates for your needs
- Add new fields to existing templates
- Share templates with your organization
- Contribute templates to community

---

**Last Updated:** March 31, 2026
**License:** CC-BY-4.0 (templates are open)
