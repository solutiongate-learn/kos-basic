# KOS Use Cases

*Formal use case documentation across all stakeholder types*

Version 1.0.0 — March 2026

---

## How to Read This Document

Each use case follows the structure: **Who → What they do → How KOS serves them → Key YAML fields**.
Use cases are grouped by stakeholder. Cross-references show where use cases interact.

---

## UC-01: Individual Learner

### UC-01.1 — Self-directed domain study
**Who:** A professional wanting to learn Business Analytics independently.
**What they do:** Download the KOS vault, open in Obsidian, navigate to the Business Analytics MOC, follow the Learning Path at their own pace, track personal progress.
**How KOS serves them:** Structured prerequisite graph tells them exactly what to read first. `kf-level` filters by difficulty. `kf-branch` lets them focus on concept first, then Python code. No platform account needed — it works offline.
**Key fields:** `kf-level`, `kf-prerequisites`, `kf-branch`, `kf-summary`

### UC-01.2 — Targeted gap-filling
**Who:** A data analyst who knows Python but has weak statistical foundations.
**What they do:** Search for Level 1–2 frames tagged with `#branch#concept` and `#domain#statistics`. Reads prerequisite chains backwards from their known weak points.
**How KOS serves them:** The prerequisite DAG shows exactly which foundations underpin the techniques they already use. They can audit their own knowledge graph.
**Key fields:** `kf-prerequisites`, `kf-level`, `kf-tags`

### UC-01.3 — Credential-seeking learner
**Who:** A student wanting a verifiable credential for a specific Learning Path.
**What they do:** Enrols in a premium certified Learning Path (Phase 3+). Completes the path, passes assessment. Receives a hash-anchored verifiable credential.
**How KOS serves them:** Certification is tied to a specific `kf-id` + `kf-hash` — the credential is cryptographically linked to exactly the content the learner completed.
**Key fields:** `kf-access`, `kf-hash`, `kf-level`

### UC-01.4 — AI-tutored learning (Phase 3+)
**Who:** A busy professional learning in short sessions.
**What they do:** Opens the KOS AI Tutor. Says "I know Excel but I want to learn predictive analytics." Tutor navigates the prerequisite DAG, selects the right entry frame, generates a personalised explanation grounded in KOS content, tracks progress across sessions.
**How KOS serves them:** The Tutor agent uses `kf-prerequisites`, `kf-level`, and `kf-audience` to personalise. Every answer is cited to a specific frame + hash — verifiable, not hallucinated.

---

## UC-02: Author / Domain Expert

### UC-02.1 — Build a domain knowledge base
**Who:** A statistics professor building a structured, citable knowledge base for their students.
**What they do:** Creates concept frames, technique guides, and comparison frames. Assigns prerequisites. Publishes to GitHub. Students clone the vault into Obsidian.
**How KOS serves them:** Templates enforce structure. `kf-hash` locks content on publish. Students always get the exact version the professor intended.
**Key fields:** `kf-status`, `kf-hash`, `kf-prerequisites`, `kf-license: cc-by-4.0`

### UC-02.2 — Monetise domain expertise
**Who:** An experienced ML practitioner creating a premium "Production ML" Learning Path.
**What they do:** Combines 10 free Foundation frames (with attribution) and 8 original technique + implementation frames. Packages as a premium bundle at $49 one-time or $9/month subscription. Shares free sample frames on LinkedIn to build followers who convert to buyers.
**How KOS serves them:** `kf-access: premium`, `kf-chain` tracks foundation frames, `kf-license: kos-premium` for original frames, social layer tracks followers → conversion.
**Key fields:** `kf-access`, `kf-chain`, `kf-contributors`, `kf-social`

### UC-02.3 — Build a subscriber audience
**Who:** A finance expert publishing a "Quantitative Finance" series.
**What they do:** Publishes one free frame per week. Followers subscribe to their channel for $15/month to get advanced frames + code early. Shares each frame on Twitter and LinkedIn with a summary thread and a link.
**How KOS serves them:** Author profile with follower count. Subscription management. Social layer (`kf-social.follower-count`) feeds into visibility ranking. Share-optimised frame previews.
**Key fields:** `kf-social`, `kf-visibility: premium`, `kf-access`

---

## UC-03: Social Media Creator / Influencer

### UC-03.1 — YouTube channel with structured knowledge companions
**Who:** A data science YouTuber with 200K subscribers.
**What they do:** Publishes a video explaining "What is Gradient Boosting?" Links to the corresponding KOS frame in the description. The frame has the structured definition, prerequisites ("you need to understand Decision Trees first"), Python implementation, and a worked dataset. Viewers who want more depth follow the link to the full KOS vault.
**How KOS serves them:** The frame is the structured written companion to the video. `kf-media-links` field points back to the YouTube video. The frame's prerequisite chain handles the "what should I know first?" questions that flood video comments.
**Key fields:** `kf-properties.media-links` (planned), `kf-prerequisites`, `kf-summary`

### UC-03.2 — Twitter/X knowledge threads
**Who:** A behavioural economist sharing research insights.
**What they do:** Posts a 10-tweet thread summarising a concept. Final tweet links to the full KOS frame for readers who want the structured version with citations. Follows up with a "subscribe to my KOS channel" CTA for daily micro-content.
**How KOS serves them:** The KOS frame is the durable, structured, citable version of the thread. When the tweet is gone or buried, the frame remains. The frame's `kf-social.share-count` tracks how many times the link has been forwarded.
**Key fields:** `kf-summary`, `kf-social`, `kf-hash` (for persistent link integrity)

### UC-03.3 — LinkedIn thought leadership
**Who:** A management consultant posting daily on organisational capability building.
**What they do:** Posts a LinkedIn article referencing 3 KOS frames. Tags them with their `kf-id`. Readers can follow the links to the free foundation frames and are prompted to follow the consultant's KOS author channel for premium content. The LinkedIn post drives traffic; KOS handles the structured content and monetisation.
**How KOS serves them:** LinkedIn post → KOS frame → Follow Author → Subscribe to channel. A funnel from social media reach to structured knowledge economy. The consultant's KOS profile shows follower count and published frames — credibility visible to potential clients.

### UC-03.4 — Instagram / TikTok visual knowledge cards
**Who:** A nutrition scientist sharing evidence-based health knowledge.
**What they do:** Creates visual cards (infographic / reel) summarising a concept frame. Posts to Instagram with a link to the KOS frame in their bio. The frame has the full evidence base, references, and `kf-epistemic-state: validated` — proving the social content is grounded in peer-reviewed knowledge, not opinion.
**How KOS serves them:** `kf-epistemic-state` and `kf-validation-history` are the differentiator — social media content backed by verifiable structured knowledge. The `kf-summary` (2–3 sentences) is designed to be caption-length.

### UC-03.5 — Podcast companion frames
**Who:** A technology podcast host.
**What they do:** After each episode, publishes a KOS frame summarising the key concepts discussed. Episode notes link to the frame. Listeners follow the host's KOS channel for all episode companion frames. Premium subscribers get the code implementations and datasets discussed on air.
**How KOS serves them:** The frame is the structured artefact of the episode. `kf-contributors` credits the guest expert. `kf-access: premium` gates the code. Podcast audience becomes KOS subscribers.

---

## UC-04: Validator

### UC-04.1 — Peer review a submitted frame
**Who:** A domain expert invited to validate a technique guide.
**What they do:** Reviews the frame for accuracy, appropriate level, correct prerequisites. Adds a `kf-validation-history` entry. If satisfied, advances `kf-epistemic-state` from `peer-reviewed` → `validated`.
**How KOS serves them:** Clear validation protocol. Validator contribution tracked in `kf-contributors` with Shapley weight — validator earns a share of the frame's economic value.
**Key fields:** `kf-epistemic-state`, `kf-validation-history`, `kf-contributors`

### UC-04.2 — Automated structural validation
**Who:** The validate-graph.py agent (automated).
**What it does:** Runs on every new frame. Checks for: circular prerequisites, missing Level 1–2 dependencies for Level 3+ frames, hash integrity, status-state consistency.
**How KOS serves it:** Well-structured YAML makes automated parsing deterministic. Validation report stored in `.kos/reports/`.

---

## UC-05: Organisation / Enterprise / GCC / R&D Lab

### UC-05.1 — Employee onboarding curriculum
**Who:** A fintech company with 500 new analysts per year.
**What they do:** Licenses the KOS Business Analytics + Data Science domains. Customises 10 frames with company-specific examples and tools. Creates a "FinTech Analyst Learning Path" as the onboarding curriculum. New employees complete the path in their first 30 days.
**How KOS serves them:** Structured prerequisite enforcement means employees can't skip foundations. `kf-institution` tags all company-custom frames. Progress tracking (Phase 3) shows completion rates per cohort.
**Key fields:** `kf-institution`, `kf-access: institutional`, `kf-visibility: private`

### UC-05.2 — Global Capability Centre knowledge standardisation
**Who:** A GCC with 3,000 employees across India, Poland, and Mexico.
**What they do:** Deploys KOS as the internal knowledge standard for their analytics and AI practice. Each geography has a local KOS author team creating locale-specific case studies. All frames share the same foundational prerequisite graph. Cross-geography learning paths are standardised; local examples are differentiated.
**How KOS serves them:** The same KOS architecture works in all locales. `kf-audience` includes locale tags. `kf-institution` tracks the GCC deployment. Internal marketplace lets local teams share and sell frames to each other.
**Key fields:** `kf-institution`, `kf-cluster`, `kf-audience`, private cloud deployment

### UC-05.3 — R&D lab IP management
**Who:** A pharmaceutical R&D lab documenting proprietary experimental methods.
**What they do:** Creates internal methodology frames with `kf-visibility: private` and `kf-license: proprietary`. The `kf-hash` creates an immutable timestamped record of the method — useful for patent priority disputes. Selected frames are promoted to `kf-visibility: institutional` for partner sharing after IP clearance.
**How KOS serves them:** Air-gapped private cloud deployment. Hash-anchored frames create tamper-proof records. Staged visibility transition is auditable.
**Key fields:** `kf-visibility: private`, `kf-license: proprietary`, `kf-hash`, private cloud

### UC-05.4 — Internal knowledge monetisation
**Who:** A large corporation where the data science team provides knowledge services to business units.
**What they do:** Data science team creates premium KOS frames and Learning Paths. Business units subscribe to them via internal platform. Revenue flows from business unit budgets to data science team — creating an internal knowledge economy.
**How KOS serves them:** Internal marketplace. `kf-access: institutional`. Subscription revenue tracked and distributed. Demonstrates ROI of the data science team beyond project work.

---

## UC-06: Consultant / Teacher / Knowledge Creator

### UC-06.1 — Build a consulting methodology as a KOS product
**Who:** An independent management consultant.
**What they do:** Documents their proprietary change management methodology as a set of KOS frames. Creates a Learning Path product: "Organisational Change Management — Practitioner Certified." Sells it at $199 with an optional $49/month coaching subscription.
**How KOS serves them:** The methodology is structured, citable, and portable. When clients ask "can I share this with my team?" the answer is yes — they subscribe. The consultant earns recurring revenue while sleeping.

### UC-06.2 — Teacher building a course
**Who:** A university lecturer creating an open-access course on causal inference.
**What they do:** Creates 30 KOS frames across concept, theory, and R implementation branches. Builds a Learning Path. Publishes all Level 1–2 frames for free. Sells the Level 3–5 frames and implementation notebooks as a premium bundle at $79.
**How KOS serves them:** Free foundations attract students; premium depth earns revenue. Course content is citable and version-controlled. If a paper cites a specific frame, the `kf-hash` anchors the exact content cited.

### UC-06.3 — Corporate trainer deploying a client curriculum
**Who:** A corporate trainer running a 3-day data literacy workshop.
**What they do:** Selects 20 KOS frames as the curriculum backbone. Adds 5 original client-specific case study frames. Creates a Learning Path for the workshop. Shares participant access for 90 days post-workshop. Charges the client for the curriculum design and delivery.
**How KOS serves them:** The KOS vault replaces the slide deck as the durable reference. Participants keep their local Obsidian vaults after the workshop — the trainer's content travels with them.

---

## UC-07: Institutional Partner

### UC-07.1 — Government skills programme
**Who:** A national skills development agency running a digital literacy programme for SMEs.
**What they do:** Partners with KOS to co-fund the creation of 100 frames on digital tools, data literacy, and operational analytics. Deploys the KOS vault to 500 SME owners. Measures pre/post knowledge improvement using `kf-impact` metrics and the Cluster model.
**How KOS serves them:** `kf-institution` tags all programme frames. Cluster model tracks cohort progress. Impact measurement provides evidence for programme reporting. Hash-anchored content ensures curriculum integrity across the programme.
**Key fields:** `kf-institution`, `kf-cluster`, `kf-impact`

---

## UC-08: AI Agent Use Cases

### UC-08.1 — Grounded AI assistant
**Who:** An enterprise deploying an AI assistant for their data team.
**What they do:** Connects the AI assistant to the KOS MCP server. When a data analyst asks "what's the difference between ARIMA and Prophet?", the agent retrieves the relevant KOS comparison frame, cites it by `kf-id` + `kf-hash`, and answers from the grounded content.
**How KOS serves them:** The `kf-hash` makes the answer auditable — the agent didn't hallucinate, it retrieved from a specific frame that a human can verify.

### UC-08.2 — AI-assisted course creation
**Who:** A creator who wants to build a Learning Path 10x faster.
**What they do:** Tells the Author-Assistant: "Create a 15-frame Learning Path on Time Series Forecasting for business analysts." The agent retrieves existing foundation frames (avoids duplication), drafts 8 original frames as `ai-draft`, and assembles the path structure. The creator reviews, edits, and approves each frame.
**How KOS serves them:** `kf-status: ai-draft` gates all AI content behind human review. The creator's time shifts from blank-page authoring to structured review and expert editing — 10x faster without bypassing quality.

### UC-08.3 — Process mining for knowledge operations
**Who:** A KOS platform operator monitoring content health.
**What they do:** Runs `export-process-log.py` monthly. Imports the XES log into Celonis. Sees that frames in the "Machine Learning" domain take 3x longer to reach `validated` status than frames in "Business Analytics" — identifying a validator bottleneck. Commissions 3 new ML validators.
**How KOS serves them:** The `kf-validation-history` and `kf-status` transitions are the event log. Process mining tools reveal structural inefficiencies in the knowledge production workflow.

---

## Use Case Matrix

| Use Case | Stakeholder | Phase | Commerce Mode |
|----------|-------------|-------|--------------|
| UC-01.1 | Learner | 1 | Free |
| UC-01.2 | Learner | 1 | Free |
| UC-01.3 | Learner | 3 | Buy |
| UC-01.4 | Learner | 3 | Pro Subscription |
| UC-02.1 | Author | 1 | Free / Share |
| UC-02.2 | Author | 2 | Buy + Subscribe |
| UC-02.3 | Author | 2 | Subscribe |
| UC-03.1 | Influencer (YouTube) | 2 | Free → Subscribe |
| UC-03.2 | Influencer (Twitter) | 2 | Free → Subscribe |
| UC-03.3 | Influencer (LinkedIn) | 2 | Free → Subscribe |
| UC-03.4 | Influencer (Instagram/TikTok) | 2 | Free → Subscribe |
| UC-03.5 | Influencer (Podcast) | 2 | Free → Premium |
| UC-04.1 | Validator | 2 | Revenue Share |
| UC-05.1 | Enterprise | 3 | Enterprise Subscription |
| UC-05.2 | GCC | 3 | Private Cloud |
| UC-05.3 | R&D Lab | 3 | Private Cloud |
| UC-05.4 | Enterprise (internal) | 3 | Internal Marketplace |
| UC-06.1 | Consultant | 2 | Sell + Subscribe |
| UC-06.2 | Teacher | 2 | Buy + Free |
| UC-06.3 | Trainer | 3 | Enterprise |
| UC-07.1 | Government | 3 | Programme Fee |
| UC-08.1 | AI Agent | 3 | API Fee |
| UC-08.2 | AI Agent | 3 | Creator Tool |
| UC-08.3 | AI Agent | 4 | Platform Analytics |

---

*KOS-USE-CASES.md — KOS v1.0.0 — March 2026*
*Part of the Knowledge Operating System open project*
