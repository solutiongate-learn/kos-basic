# KOS Intelligence Layer Architecture

*How AI agents, process mining, and automation integrate with the Knowledge Operating System*

Version 1.0.0 — March 2026

---

## Overview

The Intelligence Layer is the fifth and topmost layer in the KOS five-layer architecture:

```
Layer 5 — Intelligence    AI agents, RAG, process mining, automation
Layer 4 — Interface       Obsidian, web portal, mobile, API
Layer 3 — Graph           Prerequisite DAG, cross-domain bridges, PageRank
Layer 2 — Identity        kf-id, kf-slug, kf-hash, kf-author-id
Layer 1 — Content         Knowledge Frames (YAML + markdown)
```

The design principle is that **Layers 1–4 are fully functional without Layer 5**. The Intelligence Layer adds capabilities on top of a well-structured graph — it does not require structural changes to any frame when new AI capabilities become available. This is what makes the architecture future-proof: as AI tools evolve, KOS absorbs them at Layer 5 without touching the frame schema.

---

## Part 1: Why KOS Is Natively Agent-Ready

The KOS frame schema was designed for human readers, but its structural properties make it ideal for AI agents without modification:

| Frame property | Human use | Agent use |
|----------------|-----------|-----------|
| `kf-summary` | Quick orientation | Embedding anchor; first retrieval signal |
| `kf-prerequisites` | "What should I read first?" | DAG traversal for path construction |
| `kf-level` | Gauge difficulty | Filter by learner profile depth |
| `kf-epistemic-state` | Trust signal | Confidence weight in answer generation |
| `kf-hash` | Integrity check | Cryptographic citation anchor |
| `kf-branch` | Content type | Route to specialist agent or tool |
| `kf-contributors` | Attribution | Shapley weight for source credibility |
| `kf-agent-context` | Not applicable | Explicit guidance for consuming agents |

The `kf-agent-context` field (optional, Phase 3+) allows authors to write agent-specific guidance — for example: *"This frame is best retrieved in combination with KF-FNDATN-0000000002. The core definition is in the first paragraph. Code examples are in the Implementations section below."*

**Key insight:** A well-structured knowledge frame is already a retrieval-augmented generation (RAG) unit. The YAML is the metadata; the markdown body is the grounded content. The kf-hash is the citation anchor. No adapter layer is required.

---

## Part 2: Agent Roles

Five agent roles operate over the KOS graph. These are logical roles — a single AI system may implement several, and they can run as separate specialised agents in a multi-agent architecture.

### Role 1: Retriever

**Function:** Semantic search and precise retrieval over the KOS frame graph.

**How it works:**
1. User or orchestrator submits a query
2. Retriever embeds the query and searches `.kos/vectors/` for nearest-neighbour frames
3. Refines results using metadata filters: `kf-level`, `kf-domain`, `kf-branch`, `kf-epistemic-state`
4. Returns ranked frame list with `kf-id`, `kf-hash`, and `kf-summary` for each result

**Input to downstream agents:** Frame content + metadata + hash

**Future capability:** Graph-aware retrieval — not just "find similar frames" but "find the prerequisite chain for this query at this level for this audience."

### Role 2: Tutor

**Function:** Personalised learning path navigation for an individual learner.

**How it works:**
1. Receives learner profile (current knowledge state — which frames are marked complete)
2. Identifies next frame(s) in the prerequisite DAG that the learner is ready for
3. Retrieves frame content and generates a personalised explanation grounded in the frame
4. Tracks comprehension signals (questions asked, time on frame, self-assessment) to update learner profile
5. Adjusts path dynamically — if learner struggles, traverses back to prerequisites

**Key architectural dependency:** Learner profiles (Phase 3). Until then, Tutor operates in stateless mode — the user specifies their starting point.

**Why prerequisite enforcement matters here:** A Tutor agent that skips prerequisites is not just pedagogically wrong — it is architecturally wrong. The DAG is the Tutor's curriculum. The `kf-level` field prevents the agent from overwhelming a beginner with Level 4 content.

### Role 3: Validator-Agent

**Function:** Automated quality assurance over the frame graph.

**Checks performed:**
- **Structural integrity:** Are all `kf-prerequisites` references valid `kf-id` values that exist in the index?
- **Cycle detection:** Does the prerequisite DAG contain any circular dependencies?
- **Level coherence:** Does a Level 3+ frame have at least one Level 1–2 prerequisite?
- **Epistemic consistency:** Does a frame claiming `kf-epistemic-state: validated` have at least one `kf-validation-history` entry?
- **Body–metadata alignment:** Does the frame body match what the `kf-summary`, `kf-level`, and `kf-branch` claim?
- **Hash integrity:** Does the current body hash match the stored `kf-hash`? (Detects unauthorised edits after publish)

**Output:** Validation report stored in `.kos/reports/validation-{date}.md`. Frames failing critical checks are flagged for human review; `kf-epistemic-state` is not advanced until issues are resolved.

**Important:** The Validator-Agent assists human validators; it does not replace them. Automated checks catch structural problems. Human validators assess factual accuracy and intellectual quality.

### Role 4: Author-Assistant

**Function:** AI-assisted frame creation with human-in-the-loop governance.

**Workflow:**
1. Author provides: topic, `kf-level`, `kf-branch`, `kf-domain`, target audience
2. Author-Assistant retrieves relevant existing frames (via Retriever) to avoid duplication and identify prerequisite context
3. Agent drafts the full YAML header + markdown body using the appropriate template
4. Frame is saved with `kf-status: ai-draft` — it does NOT enter the published graph
5. Author reviews, edits, and approves: `kf-status` transitions to `draft` → `published`
6. `kf-author` is the human author; the agent contribution is noted in `kf-contributors` with role `ai-assistant`

**Why this matters for epistemic integrity:** AI-generated content never bypasses human review. The `ai-draft` status is a hard gate. The kf-hash is computed from the body *after* human approval — any agent-drafted content that passes without review would produce a hash anchoring unverified content, which undermines the trust layer. The architecture prevents this by design.

### Role 5: Synthesiser

**Function:** Cross-domain knowledge synthesis and bridge frame creation.

**How it works:**
1. Scans the frame graph for structurally similar concepts across different domains (vector similarity + metadata alignment)
2. Identifies frames in Domain A that are conceptually equivalent to, or directly applicable within, Domain B
3. Drafts synthesis frames (`kf-branch: comparison` or a new `kf-branch: synthesis`) connecting the two
4. Drafts cross-domain Learning Path segments that traverse both domain graphs

**Value:** Human authors naturally specialise within domains. The Synthesiser finds the combinatorial bridges that no individual author would naturally see — and these bridges are precisely the high-value cross-domain frames that multiply network value (see Network Effects Architecture in KOS-STAKEHOLDER-ECONOMY.md).

---

## Part 3: MCP Server — KOS as a Callable Tool

Model Context Protocol (MCP) is the emerging standard for exposing structured tools to AI agents. A KOS MCP server makes the entire knowledge graph callable from any MCP-compatible AI system.

### Tool Suite (Phase 3+)

```
get_frame(kf_id)
  → Returns: full YAML + body for the specified frame
  → Use: precise retrieval when the agent already knows the frame ID

search_frames(query, filters)
  → Parameters: query (string), filters (domain, level, branch, epistemic_state, audience)
  → Returns: ranked list of matching frames with summary + metadata
  → Use: semantic search entry point

get_prerequisites(kf_id, depth)
  → Parameters: kf_id (string), depth (int, default 2)
  → Returns: prerequisite tree up to specified depth
  → Use: Tutor agent path construction; learner readiness check

get_learning_path(moc_id, learner_level)
  → Parameters: moc_id (string), learner_level (1-5)
  → Returns: ordered frame sequence for the specified MOC and entry level
  → Use: structured course delivery

get_domain_index(domain)
  → Parameters: domain (string)
  → Returns: full frame list for the domain with metadata
  → Use: domain-level analysis and synthesis

validate_frame(kf_id)
  → Returns: validation report for the specified frame
  → Use: Validator-Agent automated checks

export_process_log(filters)
  → Parameters: domain (optional), date_range (optional), fields (caseId, activity, timestamp, resource)
  → Returns: XES or CSV event log for process mining
  → Use: process mining tools, RPA configuration
```

### Access Tier Enforcement

The MCP server enforces `kf-access` tiers. Free-tier tools are callable without authentication. Premium and institutional frames require API key authentication. This ensures the economic model is respected even when KOS content is accessed programmatically.

### Protocol Compatibility

The MCP server is designed to be forward-compatible:
- **Current:** MCP (Anthropic standard) + REST API
- **Near-future:** OpenAPI spec for third-party agent frameworks
- **Future:** Any emerging agent-tool protocol — the underlying KOS schema does not need to change

---

## Part 4: Vector Store Architecture

Semantic retrieval requires frame embeddings. The vector store design is intentionally minimal and portable.

### Storage Location

```
.kos/
  vectors/
    {kf-id}.vec       # Individual frame embedding (binary or JSON)
    index.faiss       # FAISS index for fast nearest-neighbour search
    manifest.json     # Maps kf-id → embedding model + timestamp
```

### Embedding Strategy

- **What is embedded:** `kf-summary` + first 500 characters of body + `kf-tags` concatenated. The summary is the retrieval anchor; the body excerpt adds semantic depth; the tags add explicit topic signal.
- **Embedding model:** Not fixed — `manifest.json` records which model produced each embedding. When a better model becomes available, only the vectors need to be regenerated; the frames themselves are unchanged.
- **Update trigger:** Embeddings are regenerated when `kf-hash` changes (body edit) or when `kf-summary` changes.

### Local-First Principle

The vector store runs locally using FAISS or similar. No third-party vector database is required. For enterprise deployments, the `.kos/vectors/` directory can be replaced with a hosted vector store (Pinecone, Weaviate, Chroma) without changing the frame schema or the MCP server interface.

---

## Part 5: Process Mining Integration

### The Knowledge Frame as Event Log

Every Knowledge Frame has a natural lifecycle that produces an event log:

```
kf-id         → caseId   (the frame is the process case)
kf-status     → activity (draft → published → validated → superseded)
kf-created    → timestamp (case start)
kf-author     → resource (primary actor)
kf-contributors → resources (additional actors with roles and timestamps)
kf-validation-history → event sequence (who validated, when, what state resulted)
kf-domain     → process variant (domain-specific process)
kf-branch     → activity type (concept creation vs implementation vs validation)
```

The vault as a whole is an event log for the knowledge production process. This makes process mining not just possible but natural — it requires no additional data collection beyond what the frame schema already captures.

### Export Script: export-process-log.py

The `export-process-log.py` script (Phase 4) extracts event logs from the vault.

**Input:** User-configurable field mapping:
```yaml
# .kos/process-mining-config.yaml
caseId: kf-id
activity: kf-status               # or kf-branch, or kf-domain
timestamp: kf-created              # or validation event timestamps
resource: kf-author                # or kf-contributors[0]
variant: kf-domain                 # optional: splits log by domain
```

**Output formats:**
- XES (IEEE standard for process mining — compatible with ProM, Celonis, Disco, Fluxicon)
- CSV (compatible with any tabular process mining tool)
- JSON (for custom analysis or API-driven tools)

**Example event log excerpt (CSV):**
```
caseId,activity,timestamp,resource,variant
KF-FNDATN-0000000001,draft,2026-03-30T10:00:00,sudhanshu,foundations
KF-FNDATN-0000000001,published,2026-03-30T14:30:00,sudhanshu,foundations
KF-FNDATN-0000000001,peer-reviewed,2026-04-15T09:00:00,validator-001,foundations
KF-FNDATN-0000000001,validated,2026-04-20T11:00:00,validator-001,foundations
```

### Process Mining Use Cases

**Knowledge production analysis:**
- How long does a frame take from `draft` to `validated`? Where are the bottlenecks?
- Which authors have the shortest draft-to-publish time? Which domains take longest to validate?
- Are there domain-specific process variants that should be standardised?

**Organisational deployment (Enterprise tier):**
- Which employees are progressing through which Learning Paths? Where do they drop off?
- What is the knowledge production velocity of an internal KOS author team?
- Are there clusters of employees with structurally similar knowledge gaps?

**Platform health:**
- What percentage of frames are stuck in `draft` status?
- Is the validation pipeline a bottleneck?
- Which domains are growing fastest? Which are stagnating?

### RPA Integration

The structured YAML enables rule-based automation without a separate RPA configuration step:

| Trigger | Rule | Action |
|---------|------|--------|
| `kf-validation-history` has ≥3 entries | All validators agree | Auto-advance `kf-epistemic-state` to `validated` |
| Frame cited as prerequisite by ≥5 frames | High structural importance | Auto-notify author; flag for priority review |
| `kf-epistemic-state: contested` | Disagreement in validation | Auto-notify original author + validators; create discussion frame |
| `kf-hash` changes after `published` | Potential integrity breach | Auto-flag; require re-validation |
| Author's frame reaches 1000 Retriever queries | Usage milestone | Auto-calculate Shapley value and queue for distribution |

RPA rules are defined in `.kos/automation-rules.yaml` and executed by the automation layer. Rules are auditable, version-controlled alongside the vault, and can be extended by any deployment.

---

## Part 6: Multi-Agent Orchestration

As AI capabilities evolve, multiple agents operating concurrently over the KOS graph become increasingly powerful. The KOS architecture supports this through its immutable, hash-anchored frames and the separation of read and write operations.

### Orchestration Pattern

```
User query / task
      │
      ▼
Orchestrator Agent
  ├── Retriever (semantic search)
  ├── Tutor (learner path navigation)
  ├── Validator-Agent (quality check)
  ├── Author-Assistant (draft creation)
  └── Synthesiser (cross-domain bridge)
      │
      ▼
   Results assembled with citations (kf-id + kf-hash)
```

The Orchestrator decides which roles to invoke based on the task type. A learner query invokes Retriever + Tutor. A content creation task invokes Retriever + Author-Assistant. A graph health check invokes Validator-Agent alone. A cross-domain research task invokes Retriever + Synthesiser.

### Concurrency Safety

Multiple agents can read the KOS graph simultaneously without conflict — frames are immutable once published (hash-anchored). Write operations (frame creation, status transitions) are serialised through the human author workflow to prevent conflicts. This design means the KOS graph is safe for high-concurrency agent access without distributed locking.

### Agent Memory

KOS is a natural long-term memory substrate for AI agents. An agent that has consumed the KOS graph does not need to re-derive domain knowledge from scratch on each query — it retrieves from the structured graph with provenance. The `kf-hash` ensures retrieved content is the same today as it was when the agent last indexed it (or flags that it has changed and requires re-retrieval).

---

## Part 7: Future AI Tool Integration Hooks

The following integration points are designed into the architecture today to absorb future AI capabilities without schema migration:

### Hook 1: Reasoning Models
Current RAG retrieves and presents. Future reasoning models (o1-class and successors) retrieve, reason over multiple frames, and synthesise novel conclusions. KOS supports this because: the prerequisite DAG provides the reasoning scaffold; the epistemic state provides confidence weighting; the kf-hash provides citation anchoring for synthesised conclusions.

### Hook 2: Tool-Use / Function-Calling Agents
Implementation frames (`kf-branch: python | r | sql`) contain executable code. A tool-use agent can call the MCP server `get_frame()`, extract the code block, and execute it as a function. The `kf-tool-use: true` flag (Phase 3+) marks frames whose code is safe to execute programmatically. This turns KOS into an executable knowledge base, not just a readable one.

### Hook 3: Fine-Tuning
High-quality, validated KOS frames (`kf-epistemic-state: validated`) are ideal fine-tuning data for domain-specific models. The `kf-license` field ensures fine-tuning is only performed on frames whose license permits it. The `kf-hash` provides dataset provenance for model cards.

### Hook 4: Agentic Workflows (beyond RAG)
Current: agent retrieves → answers. Near-future: agent retrieves → reasons → takes action (writes frames, updates validation history, schedules learning events). The KOS YAML is structured for programmatic read/write — an agent can fill in YAML fields as reliably as a human can. The `ai-draft` status gate ensures agent writes are always human-reviewed before affecting the published graph.

### Hook 5: Knowledge Graph Embeddings (KGE)
Beyond vector embeddings of individual frames, Knowledge Graph Embeddings learn representations of the entire prerequisite DAG as a relational structure. KGE models can predict missing prerequisite links, identify frames that are structurally equivalent across domains, and recommend new frames that would fill structural gaps. The `.kos/` directory structure is designed to accommodate KGE artefacts alongside the FAISS vector index.

### Hook 6: Decentralised Agent Networks
The blockchain-inspired architecture (hash-anchored, content-addressed) is compatible with decentralised agent networks where agents from different organisations collaborate over a shared KOS graph. The `kf-hash` is the cross-organisational trust anchor — any agent, anywhere, can verify that the frame it retrieved matches the published version without trusting any central authority.

---

## Part 8: Implementation Roadmap

### Phase 1 (Now → 6 months): Foundation
- `kf-agent-context` field added to all templates (optional, null by default)
- `kf-status: ai-draft` added as valid status value
- `build-index.py` generates `.kos/index.json` with frame PageRank
- `validate-graph.py` implements Validator-Agent structural checks

### Phase 2 (6-18 months): Semantic Layer
- `.kos/vectors/` created; `build-embeddings.py` generates frame embeddings
- Basic Retriever agent over FAISS index
- `kf-tool-use` flag added to Implementation template

### Phase 3 (18-36 months): Agent Economy
- MCP server deployed; KOS callable from any MCP-compatible AI system
- Tutor agent with learner profile integration
- Author-Assistant with `ai-draft` → human review workflow
- `export-process-log.py` and `.kos/process-mining-config.yaml`
- `.kos/automation-rules.yaml` and RPA trigger framework

### Phase 4 (36+ months): Full Intelligence Layer
- Multi-agent orchestration (Orchestrator + all five roles)
- Synthesiser agent for cross-domain bridge frame creation
- KGE model for structural gap analysis
- Fine-tuning pipeline for domain-specific models
- Decentralised agent network compatibility

---

## Part 9: Analytical Intelligence — Decision Support and Reasoning

The KOS frame graph is not only a retrieval substrate — it is an **analytical substrate**. The structured YAML fields (`kf-impact`, `kf-epistemic-state`, `kf-level`, `kf-prerequisites`) are numerical and categorical features that support a full range of decision science and reasoning approaches. These can be applied to the graph itself (to optimise it) and to the domains it contains (to teach and apply them).

### 9.1 Heuristic and Metaheuristic Optimisation

The KOS prerequisite DAG is a search space. Several optimisation problems arise naturally:

- **Optimal learning path construction:** Given a learner's current state and a target frame, find the shortest valid path through the prerequisite graph that covers all dependencies. This is a shortest-path problem on a DAG — exactly solved by Dijkstra or A*. With uncertainty in the learner's prior knowledge, it becomes a heuristic search problem.
- **Content gap prioritisation:** Given the current frame graph, which frames would add the most structural value if created? This is a coverage optimisation problem — the "missing prerequisite" problem. Metaheuristics (genetic algorithms, simulated annealing, ant colony optimisation) can explore the solution space when the graph is large and the objective function is non-linear.
- **Author task allocation:** Which author should create which frame to maximise total network value fastest? This is an assignment problem with multiple objectives (author expertise, Shapley contribution, domain coverage). Metaheuristics handle the combinatorial explosion.

**Branch tag:** `optimization` (frames teaching these methods) | `process-mining` (when applied to workflow data)

### 9.2 Fuzzy Logic and Grey Relational Analysis

Knowledge quality is inherently uncertain. The `kf-epistemic-state` field provides categorical states, but epistemic quality is continuous in reality. Two analytical traditions handle this directly:

**Fuzzy Logic:**
- Frame quality is not binary — a frame can be "mostly validated" or "partially contested." Fuzzy membership functions map `kf-epistemic-state` to a continuous trust value in [0, 1].
- The value formula V = αE + βU + γR + δO can be evaluated with fuzzy inputs, producing a fuzzy value range rather than a point estimate — more honest when evidence is incomplete.
- Fuzzy rule bases can drive RPA: "IF epistemic_state IS high AND utility_score IS medium THEN recommend_for_premium."
- Linguistic variables in `kf-agent-context` allow authors to express frame quality in natural language that fuzzy systems can parse and act on.

**Grey Relational Analysis (GRA):**
- Grey System Theory specifically addresses systems where data is partially known — a perfect model for a growing KOS vault where many frames have null `kf-impact` scores.
- GRA can rank frames, authors, or domains even when multiple criteria are incomplete, by measuring the relational grade between alternatives and a reference sequence.
- Application: rank learning paths for an organisation when only partial learner outcome data is available. Rank authors for a consulting recommendation when only some contribution metrics have been computed.
- GRA is computationally lightweight and interpretable — suitable for on-device inference in the local-first KOS architecture.

**Branch tag:** `fuzzy` (frames on fuzzy logic methods) | `theory` (grey system foundations)

### 9.3 Multi-Criteria Decision Making (MCDM)

The `kf-impact` schema (evidence-score E, utility-score U, replication-score R, originality-score O) is a native MCDM criteria set. The value formula V = αE + βU + γR + δO is already a weighted-sum MCDM model. The architecture supports the full MCDM toolkit:

| Method | Application in KOS |
|--------|--------------------|
| **AHP** (Analytic Hierarchy Process) | Calibrate α, β, γ, δ weights for different deployment contexts (academic vs enterprise vs government have different epistemic priorities) |
| **TOPSIS** | Rank candidate frames for a Learning Path when multiple near-equivalent options exist; rank authors for a domain |
| **VIKOR** | Identify compromise frames when criteria are in conflict (high evidence but low utility, or high originality but low replication) |
| **ELECTRE** | Outranking-based selection when one dimension is dominant (epistemic quality must dominate — enforces α > β > γ > δ structurally) |
| **PROMETHEE** | Partial ranking of learning path options when learner preferences are known |

**Architectural action:** The weights α, β, γ, δ are currently specified in the whitepaper as fixed values. MCDM formalises the weight derivation process — different stakeholder classes (Learner, Organisation, Institutional Partner) can use AHP to derive their own weight sets, and the platform can store these as stakeholder-specific value profiles.

**Branch tag:** `mcdm`

### 9.4 Causal Reasoning

The KOS prerequisite DAG is already a causal graph — it asserts that understanding Frame A *causes* better understanding of Frame B. This is not just a metaphor; it is the structural claim behind the entire prerequisite system. Causal inference formalises and extends this.

**Structural Causal Models (SCM) over the KOS graph:**
- The prerequisite edges are causal arrows: Frame A → Frame B means "understanding A is a cause of being able to understand B."
- Confounders exist: a learner with strong mathematical intuition may grasp Frame B without Frame A. The SCM can model this.
- Interventional queries (Pearl's do-calculus): "What is the probability a learner understands Frame D if we *set* them to have completed Frame B, regardless of whether they completed Frame A?" This enables counterfactual learning path design.

**Causal discovery from usage data:**
- Agent query logs and learner progress data form an observational dataset over the frame graph.
- Causal discovery algorithms (PC algorithm, FCI, LiNGAM) can identify whether the declared prerequisites actually have causal force in learner outcomes — or whether the structure should be revised.
- This is the empirical validation of the prerequisite DAG: we do not just assert the graph structure, we test it.

**Causal frames as first-class knowledge:**
- Frames that establish causal relationships (not just correlations) earn higher `kf-epistemic-state` weight — causal evidence is stronger than observational evidence.
- The `kf-epistemic-state` progression can distinguish: `hypothesis` → `correlated` → `causal-evidence` → `validated-causal` — a more granular truth ladder.

**Branch tag:** `causal`

### 9.5 The AI → ML → Deep Learning → AGI Progression as a KOS Domain

This is both a subject domain KOS should teach and an architectural progression KOS itself embodies:

**As a subject domain (what KOS teaches):**

```
frames/artificial-intelligence/
  foundations/            # Level 1: What is AI? Turing test, agents, environments
  concepts/               # Level 2: Search, knowledge representation, reasoning
  frames/machine-learning/
    foundations/          # Level 1: What is learning? Supervised/unsupervised/RL
    concepts/             # Level 2: Feature engineering, bias-variance, overfitting
    techniques/           # Level 3: Linear models, trees, SVMs, ensembles
    implementations/      # Level 3: scikit-learn, pandas pipelines
  frames/deep-learning/
    foundations/          # Level 2: Neural networks, backpropagation, activations
    concepts/             # Level 3: CNNs, RNNs, transformers, attention
    implementations/      # Level 3-4: PyTorch, TensorFlow, HuggingFace
  frames/large-language-models/
    foundations/          # Level 3: Transformers, pre-training, fine-tuning
    concepts/             # Level 4: RAG, agents, tool use, alignment
    implementations/      # Level 4: LangChain, LlamaIndex, OpenAI API, Anthropic API
  frames/agi-research/
    foundations/          # Level 4-5: AGI definitions, capability evaluation, alignment
    concepts/             # Level 5: Scaling laws, emergent capabilities, interpretability
```

The prerequisite chain across this domain is one of the most powerful in KOS — it is a complete curriculum from "what is intelligence?" to the frontier of AGI research, with every frame grounded in the frames before it.

**As an architectural progression (what KOS embodies):**

| AI Capability Stage | How KOS uses it |
|--------------------|-----------------|
| **Rule-based systems** | validate-graph.py, RPA automation rules — deterministic logic over structured YAML |
| **Machine Learning** | Frame PageRank, learner recommendation — learned rankings from usage data |
| **Deep Learning / Embeddings** | `.kos/vectors/` — semantic retrieval over frame content |
| **Large Language Models** | Author-Assistant, Tutor, Synthesiser — language understanding and generation |
| **Agentic AI** | Multi-agent orchestration — autonomous reasoning, tool use, long-horizon tasks |
| **AGI (future)** | Full knowledge synthesis, novel frame generation, causal discovery — the complete Intelligence Layer vision |

KOS does not wait for AGI to be useful. It extracts value at every stage of AI capability, and its architecture absorbs each new capability as it becomes available — without migration.

---

## Part 10: Domain Expansion Roadmap

The following subject domains are architecturally ready for KOS frame development. Each benefits from the full Intelligence Layer stack described in this document:

| Domain | Key Analytical Methods | Cross-Domain Bridges |
|--------|----------------------|---------------------|
| Business Analytics | Descriptive/diagnostic/predictive/prescriptive | Statistics, Data Science, Management |
| Data Science | ML, feature engineering, model evaluation | Statistics, Business Analytics, Programming |
| Artificial Intelligence | Search, representation, reasoning, agents | Data Science, Cognitive Science |
| Machine Learning | Supervised/unsupervised/RL, model families | AI, Statistics, Optimisation |
| Deep Learning | Neural architectures, training, applications | ML, Mathematics |
| Operations Research | LP, IP, metaheuristics, scheduling | Mathematics, Management, Process Mining |
| Process Mining | Event log analysis, conformance checking, RPA | Business Analytics, Data Science, Management |
| Decision Sciences | MCDM, AHP, TOPSIS, grey systems, fuzzy | Management, Statistics, Operations Research |
| Causal Inference | SCMs, do-calculus, causal discovery | Statistics, AI, Social Science |
| Knowledge Management | PKM, organisational learning, knowledge graphs | Management, AI, Information Science |
| Quantum Computing | Quantum circuits, algorithms, QML, PQC | Mathematics, CS, Physics, Cryptography |

The cross-domain bridge frames connecting these domains are where the combinatorial network value accumulates fastest.

---

## Part 11: Quantum Readiness Architecture

KOS is designed to absorb quantum computing capabilities without structural migration. The quantum readiness strategy operates on three levels: **cryptographic safety** (immediate concern), **quantum-enhanced intelligence** (medium-term capability), and **quantum knowledge as a domain** (content coverage).

### 11.1 Quantum-Safe Cryptography — The Hash Layer

The most urgent quantum concern for KOS is the integrity of the hash layer. SHA-256 — the current default for `kf-hash` and `kf-id` derivation — is vulnerable to Grover's algorithm, which reduces its effective security from 256-bit to ~128-bit on a sufficiently powerful quantum computer. For a system where the hash is the trust anchor, this must be addressed before quantum computers reach cryptographic relevance.

**The architectural fix is already in place:** `kf-hash-algorithm` is a declared YAML field, not a hardcoded assumption. Migrating to a post-quantum hash requires updating this field and recomputing hashes — the schema does not change, frames do not become invalid, and the prerequisite graph structure is unaffected.

**Post-quantum hash migration path:**

| Stage | Algorithm | Status | When |
|-------|-----------|--------|------|
| Current | SHA-256 | Deployed | Now |
| Near-term upgrade | SHA-3 / SHAKE-256 | Drop-in safe | Phase 2–3 |
| Post-quantum strong | BLAKE3 | Faster, quantum-resistant | Phase 3 |
| Full PQC signatures | SLH-DSA (SPHINCS+) | NIST PQC standard | Phase 4+ |
| Quantum key distribution | QKD | For private cloud / air-gapped | Phase 5 |

**`kf-id` derivation** (sha256 of slug + author + created) follows the same migration path — the derivation function is documented in `generate-id.py` and can be swapped without changing the identifier format.

**`kf-contributors` Shapley signatures**: In Phase 4+, each contributor signs their contribution with a post-quantum digital signature (ML-DSA / CRYSTALS-Dilithium — the NIST PQC signature standard). This makes attribution cryptographically unforgeable even against quantum adversaries.

**Architectural principle:** No frame ever needs to be re-authored because of a hash algorithm upgrade. The `kf-hash-algorithm` field allows the platform to maintain a hash migration index — old frames keep their SHA-256 hashes with a logged migration record; new frames use the current algorithm. Both are valid and verifiable.

### 11.2 Quantum-Enhanced Intelligence Capabilities

As quantum hardware matures, several Intelligence Layer components gain quantum-enhanced versions. The KOS interface to these components does not change — the MCP server tool signatures, the `.kos/vectors/` path, and the `kf-agent-context` field all remain stable. The quantum enhancement is an implementation detail of the backend.

**Quantum Machine Learning (QML):**
- *Quantum embeddings:* Quantum feature maps (via parameterised quantum circuits) can encode frame content into exponentially larger Hilbert spaces than classical embeddings. When quantum hardware matures, `.kos/vectors/` can store quantum-circuit-based embeddings alongside classical ones — `manifest.json` records which model produced each embedding.
- *Quantum kernel methods:* Quantum kernels for frame similarity — particularly useful for comparing frames whose semantic content spans multiple modalities (text + code + data).
- *Quantum recommendation:* Quantum-enhanced collaborative filtering for personalised learning path construction.

**Quantum Optimisation:**
- *QAOA (Quantum Approximate Optimisation Algorithm):* Applied to the prerequisite DAG for optimal learning path construction — finds paths that minimise learner effort while maximising knowledge coverage. Replaces classical metaheuristics (genetic algorithms, simulated annealing) when quantum hardware makes it competitive.
- *Quantum annealing (D-Wave style):* Solves the author-task assignment problem (which creator should build which frame to maximise total network value fastest) as a QUBO (Quadratic Unconstrained Binary Optimisation) problem.
- *VQE (Variational Quantum Eigensolver):* Applied to the knowledge graph PageRank computation — finds dominant eigenvectors of large prerequisite adjacency matrices faster than classical power iteration at scale.

**Quantum Natural Language Processing (QNLP):**
- Compositional models of meaning using quantum-inspired tensor networks (DisCoCat model)
- Frame semantic analysis using quantum circuit representations of grammatical structure
- Particularly powerful for cross-lingual frame comparison — quantum representations may be more language-agnostic than classical embeddings

**Branch tag:** `quantum` — for frames teaching these methods, and for implementation frames using Qiskit, Cirq, PennyLane, or other quantum SDKs.

### 11.3 Quantum Knowledge as a KOS Subject Domain

Quantum computing is itself one of the most important emerging knowledge domains. KOS is well-positioned to teach it through the same prerequisite-based architecture applied to all other domains:

```
frames/quantum-computing/
  foundations/
    KF-WhatIsQuantumComputing            # Level 1 — qubits vs bits, superposition
    KF-QuantumMechanicsPrimer            # Level 1 — the physics, without formalism
    KF-QuantumVsClassical                # Level 1 — comparison frame
  concepts/
    KF-Superposition                     # Level 2 — formal treatment
    KF-Entanglement                      # Level 2 — EPR, Bell inequalities
    KF-QuantumInterference               # Level 2 — the computational mechanism
    KF-QuantumDecoherence                # Level 2 — why quantum computers are hard
  techniques/
    KF-QuantumCircuits                   # Level 2 — gates, circuits, measurement
    KF-QuantumAlgorithms                 # Level 3 — Grover, Shor, QAOA, VQE
    KF-PostQuantumCryptography           # Level 3 — NIST PQC standards, migration
    KF-QuantumMachineLearning            # Level 4 — QML, quantum kernels, QNN
    KF-QuantumErrorCorrection            # Level 4 — stabiliser codes, fault tolerance
  implementations/
    KF-Qiskit-QuantumCircuits            # Level 3 — Python, IBM Quantum
    KF-PennyLane-QML                     # Level 4 — Python, QML framework
    KF-Cirq-Algorithms                   # Level 4 — Python, Google Quantum AI
  applications/
    KF-QuantumOptimisation-QAOA          # Level 4 — applied to real problems
    KF-QuantumCryptography-Practice      # Level 3 — implementing PQC in systems
```

**Prerequisites from other domains:** The quantum computing domain naturally draws prerequisites from: Mathematics (linear algebra, complex numbers, probability), Classical Computing (algorithms, complexity theory), Physics (wave mechanics), and Cryptography (hash functions, public-key systems). These cross-domain prerequisite links are some of the highest-value bridge frames in the entire KOS graph.

### 11.4 Phase 5 — Quantum Era (Architectural Hook)

Phase 5 is not on the current roadmap timeline — it activates when quantum hardware reaches the capability threshold that makes these enhancements economically sensible. The hook is designed now so no migration is needed when that threshold is crossed:

**Required for Phase 5 activation:**
- Upgrade `kf-hash-algorithm` to SLH-DSA or equivalent NIST PQC standard (scripted, not manual)
- Deploy quantum backend option in `.kos/vectors/` (classical vectors remain valid in parallel)
- Implement QAOA path optimiser as an alternative to classical metaheuristics (switchable via config)
- Add `kf-quantum-compatible: false` flag to Implementation frames (marks frames whose code examples have been validated on quantum hardware)

**What does NOT change at Phase 5:**
- Frame schema (no new required fields)
- Prerequisite graph structure
- The buy/sell/share/subscribe economy
- The MCP server interface
- Any existing published frames

The quantum transition is entirely a backend infrastructure upgrade. The Knowledge Frame is the stable atomic unit — it outlives any specific computing paradigm. A concept frame explaining statistical inference written in 2026 is as valid on a quantum computer as it is on a classical one.

### 11.5 Quantum-Blockchain Convergence

The blockchain-inspired architecture of KOS (hash-anchored, content-addressed, immutable on publish) has a natural quantum extension: **quantum-secured knowledge chains**. In the long term, the `kf-hash` chain could be anchored to a quantum-secured distributed ledger — not for speculative reasons, but because quantum cryptography provides unconditional security proofs (based on physics, not computational hardness assumptions).

**Why this matters for KOS specifically:** The value of the entire Knowledge Economy rests on the trustworthiness of attribution and provenance. A Shapley-based revenue distribution that can be forged is worthless. Quantum-secured attribution is the ultimate trust anchor for the Knowledge Economy — and the KOS hash architecture is already the right shape to absorb it.

---

*KOS-INTELLIGENCE-LAYER.md — KOS v1.0.0 — March 2026*
*Part of the Knowledge Operating System open project*
