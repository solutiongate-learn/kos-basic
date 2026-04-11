# LinkedIn Launch Post — KOS Basic v0.1

*~750 words. For technical and non-technical audiences. Post link in first comment.*

---

I've been working on a side project since 2018. Today, it's free on GitHub for anyone to use.

It's called KOS — the Knowledge Operating System. Here's the problem it solves — and why I think the way we manage knowledge is fundamentally broken.

---

**Most knowledge tools solve the wrong problem.**

They answer: "How do I store my notes?"

After 8 years of building, I believe the right question is: "How do I make my knowledge structured, verifiable, portable, and useful for the next 20 years?"

That one word — verifiable — changes everything.

---

**Here's what I mean.**

McKinsey found that knowledge workers spend 19% of their time searching for information that already exists somewhere in their organisation. IDC found that when a senior employee leaves, 42% of their institutional knowledge vanishes permanently.

Every company I've consulted for has this problem. A healthcare team that can't find the clinical guideline they wrote last quarter. A law firm that can't prove what advice was given before an event. A university department where the best professor retired and took 30 years of knowledge with them.

The tools we use — Notion, Confluence, SharePoint, even Obsidian — are good at storing notes. They are terrible at making knowledge provable, structured, and permanent.

---

**What KOS does differently**

KOS is built on three principles borrowed from blockchain architecture:

**1. Every piece of knowledge is a structured Knowledge Frame.**

Not a free-form note. A Markdown file with a 5-layer YAML schema: identity, content, classification, relationships, and audit. Every frame has a unique ID, a type (Research Note, Decision Log, Meeting Minutes, Project Brief...), and explicit connections to other frames.

Open the knowledge graph in Obsidian and you don't see 3,000 unconnected notes. You see a living map of how your knowledge connects.

**2. Published knowledge is tamper-evident.**

When you publish a Knowledge Frame, KOS computes a SHA-256 hash of its content. From that moment, the frame is verifiable — anyone can confirm it hasn't been altered. Updates create new versions linked to the original, forming a provable history chain.

I borrowed this from Bitcoin — not cryptocurrency, but the underlying concept of content addressing. The same mechanism that makes a Bitcoin transaction unforgeable makes a Knowledge Frame provable.

For healthcare, legal, consulting, and research professionals — this is the difference between evidence and assertion.

**3. Your knowledge stays on your device.**

No cloud subscription. No account. No vendor dependency. Plain Markdown files that will open in any text editor in 30 years.

In a world where every productivity tool wants your data in their cloud, KOS takes the opposite position: your knowledge belongs to you, permanently.

---

**What's in the free release**

The GitHub repo includes everything you need to start:

- **16 knowledge frame templates** — Research Notes, Project Briefs, Decision Logs, Meeting Minutes, Learning Notes, Tasks, Surveys, Daily Journals, Academic References, and more
- **22 fully populated sample frames** demonstrating real use across healthcare, education, business strategy, competitive analysis, and knowledge methodology
- **A master knowledge graph** — a Map of Content with a live Mermaid diagram showing all connections
- **Pre-configured Obsidian vault** — open in Obsidian and start working immediately

The samples are not placeholder text. They include a business case for knowledge management with sector-specific ROI calculations, a competitive analysis against Notion/Roam/Obsidian/Logseq, open-source business model research, and a complete healthcare pilot project brief.

Every frame is immediately usable AND shows you how to customise it for your domain.

---

**Who this is for**

Anyone who:

- Has expertise worth preserving beyond the next app migration
- Works in a field where provenance matters — healthcare, law, consulting, research, education
- Wants their knowledge to compound over time instead of scattering across 12 different tools
- Is ready for a knowledge system that works with AI (structured YAML is the optimal input for RAG pipelines)
- Believes their intellectual work deserves the same integrity guarantees as a financial transaction

---

**What's next**

Phase 2 will bring community-contributed domain template packs — education templates for universities, clinical templates for hospitals, legal templates for law firms. If you build a template pack for your field, I'd love to feature it.

The link is in the first comment. It takes 3 minutes to set up in Obsidian.

If you build something with it, I'd love to hear about it.

---

*#KnowledgeManagement #OpenSource #Obsidian #PKM #ProductivityTools #KnowledgeGraph #LocalFirst #AI #Blockchain*
