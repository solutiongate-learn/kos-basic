# LinkedIn Launch Post — KOS v0.1

*Draft for review. ~750 words. Designed to work for both technical and non-technical audiences.*

---

**I've been working on a side project since 2018. Today, it's finally ready to share.**

It's called KOS — the Knowledge Operating System. I just published it on GitHub, completely free, MIT licensed.

Here's the problem it solves — and why I think most knowledge tools are missing something fundamental.

---

**The knowledge loss problem is enormous — and almost nobody is measuring it.**

McKinsey found that knowledge workers spend 19% of their working time searching for information that already exists somewhere. For a 50-person team, that's $570,000 in annual labour — just on searching.

IDC found that when a senior employee leaves, 42% of their institutional knowledge leaves permanently. That's separate from the cost of replacing the person.

Yet most organisations' response to this is... a folder on SharePoint.

---

**The tools aren't the problem. The architecture is.**

Notion, Confluence, Obsidian, Roam — they're all solving the wrong problem. They answer: "How do I store my notes?"

KOS answers a different question: **"How do I ensure my knowledge is structured, verifiable, portable, and useful for the next 20 years?"**

The difference matters more than it looks.

---

**What KOS actually does**

KOS is an open-source knowledge architecture built on three principles:

**1. Every piece of knowledge is a structured Knowledge Frame.**

Not a free-form note. A Markdown file with a standardised 5-layer YAML schema — identity, content, classification, relationships, and audit fields. Every frame has a type (Research Note, Decision Log, Project Brief, Learning Note, Meeting Minutes...), a unique ID, and optional links to other frames.

When you open the knowledge graph in Obsidian, you don't see 3,000 unconnected notes. You see a living map of how your knowledge connects.

**2. Published knowledge is tamper-evident.**

This is the part that took me years to work out.

When you publish a Knowledge Frame, KOS computes a SHA-256 hash of its content and stores it in the file's metadata. From that point forward, the frame is a verifiable record. Anyone can check: "Did this document exist before this date? Has it been altered?"

I borrowed this idea from Bitcoin — not the blockchain network, but the underlying architectural principle of content addressing. The same mechanism that makes a Bitcoin transaction unforgeable makes a Knowledge Frame provable.

For healthcare, legal, and consulting professionals, this isn't a nice-to-have. It's the difference between evidence and assertion.

**3. Your knowledge belongs to you, forever.**

KOS runs in Obsidian on your device. There's no account, no cloud subscription, no vendor dependency. The files are plain Markdown. They'll open in any text editor in 30 years.

I call this local-first. Ink & Switch wrote the definitive paper on it. KOS implements 5 of their 7 local-first ideals out of the box.

---

**What's in the v0.1 release**

- 10 base Knowledge Frame templates, ready to use
- 31 fully interconnected sample frames demonstrating real use cases across healthcare, education, business strategy, technology, and personal knowledge management
- A master Map of Content with a live connection graph
- Full architecture documentation

The 31 samples aren't toy examples. They include a business case for knowledge management with ROI calculations by sector, an open source business model analysis, a competitive landscape review, a platform economics synthesis, OKR mapping, and a complete healthcare pilot project brief.

You can see exactly how the system works — and adapt every frame to your domain immediately.

---

**Who this is for**

Anyone who:
- Has ever felt like their expertise is invisible, scattered, or leaving when people leave
- Works in a field where provenance matters (healthcare, law, consulting, research)
- Wants their knowledge base to compound over time rather than decay
- Is tired of rebuilding context every time they open their notes
- Wants their knowledge to be AI-ready without switching tools

KOS works for individuals starting a personal knowledge vault and for teams building institutional knowledge systems. The architecture scales from one person to an organisation.

---

**What's next**

Phase 2 will bring a marketplace where domain experts can share and sell template packs for their field — education templates for universities, clinical templates for hospitals, legal templates for law firms.

If you build a KOS template pack for your domain and share it, I'd love to feature it.

---

**The link is in the comments. It takes about 10 minutes to get the sample vault running in Obsidian.**

If you build something with it — or if you have questions about the architecture — let me know in the comments. I read all of them.

---

*Hashtags: #KnowledgeManagement #OpenSource #Obsidian #PKM #ProductivtyTools #KnowledgeGraph #LocalFirst #AI*

---

*[KOS GitHub link in first comment]*
