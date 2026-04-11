# .kos/ System Directory

This directory contains the system files and tools for the Knowledge Operating System vault.

## Contents

### SCHEMA-v1.0.yaml
**YAML Frame Specification**

The complete schema definition for all KOS frames. Defines:
- Required vs optional fields
- Data types and formats
- Validation rules
- Workflow states
- Quantum-ready design

Use this as reference when creating frames or validating the vault.

### scripts/ (Coming Phase 2)

**validate-graph.py**
```bash
python .kos/scripts/validate-graph.py KOS-Vault/
```
Validates:
- No circular prerequisites
- All links exist
- No duplicate kf-ids
- Level consistency (level >= max(prerequisites.level))
- YAML syntax correctness

**build-index.py**
```bash
python .kos/scripts/build-index.py KOS-Vault/ > KOS-VAULT-INDEX.json
```
Builds the vault index:
- Scans all frames
- Extracts metadata
- Creates manifest
- Updates statistics

**generate-id.py**
```bash
python .kos/scripts/generate-id.py --slug "my-frame" --author "username"
# Output: KF-00042-20260401
```
Generates unique kf-ids:
- Sequential numbering
- Prevents collisions
- Timestamp encoded

**export-process-log.py** (Phase 3+)
```bash
python .kos/scripts/export-process-log.py KOS-Vault/ --format xes
```
Exports process mining logs:
- XES format (standard)
- CSV format
- RPA automation rules

### vectors/ (Phase 3+)

**Vector Store for AI**

Once the Intelligence Layer is active:
- FAISS index of frame embeddings
- Semantic search capability
- Metadata filtering
- RAG integration

Location: `.kos/vectors/embeddings.faiss`

### automation-rules.yaml (Phase 3+)

**RPA & Process Automation**

Rules for:
- Frame auto-generation
- Quality checks
- Prerequisite validation
- Notification triggers
- Status transitions

### process-mining-config.yaml (Phase 3+)

**Event Log Configuration**

Maps frame status changes to process events:
```yaml
events:
  draft_created: "Create"
  submitted_review: "Submit"
  published: "Complete"
  archived: "Cancel"
```

---

## Phase Availability

| File | Phase 1 | Phase 2 | Phase 3 | Phase 4 | Phase 5 |
|------|---------|---------|---------|---------|---------|
| SCHEMA-v1.0.yaml | ✅ | ✅ | ✅ | ✅ | ✅ |
| scripts/ | ⏳ | ✅ | ✅ | ✅ | ✅ |
| vectors/ | ❌ | ⏳ | ✅ | ✅ | ✅ |
| automation-rules.yaml | ❌ | ❌ | ✅ | ✅ | ✅ |
| process-mining-config.yaml | ❌ | ❌ | ✅ | ✅ | ✅ |

---

## Current Status (Phase 1)

✅ **Available:**
- SCHEMA-v1.0.yaml — Complete specification

⏳ **Coming Soon (Phase 2):**
- validate-graph.py — DAG validation
- build-index.py — Index generation
- generate-id.py — ID generation

📅 **Phase 3+:**
- AI integration (vectors, process mining)
- Automation rules
- RPA integration

---

## How to Use

### 1. Validating Frames (Phase 2+)

```bash
# Validate entire vault
python .kos/scripts/validate-graph.py KOS-Vault/

# Check specific frame
python .kos/scripts/validate-graph.py KOS-Vault/frames/foundations/what-is-kos.md
```

### 2. Generating Frame IDs

```bash
# Create new frame ID
python .kos/scripts/generate-id.py \
  --slug "my-new-frame" \
  --author "your-github-handle"

# Copy output and paste into kf-id field
```

### 3. Building Vault Index

```bash
# Regenerate vault manifest
python .kos/scripts/build-index.py KOS-Vault/ > KOS-VAULT-INDEX.json
```

### 4. Exporting Data (Phase 3+)

```bash
# Export process logs for RPA
python .kos/scripts/export-process-log.py KOS-Vault/ \
  --format xes \
  --output exports/events.xes
```

---

## Configuration

### Obsidian Settings

The vault is configured for Obsidian with:
- Graph view enabled (see relationships)
- Backlinks panel (see what links here)
- Daily notes disabled
- Git integration (for version control)

**Open in Obsidian:**
1. Download Obsidian (obsidian.md)
2. Open `KOS-Vault` folder as vault
3. Enable Git plugin (via Community Plugins)
4. Start reading!

---

## Contributing

To add system files or scripts:

1. Create feature branch: `git checkout -b add-feature-name`
2. Add file to `.kos/`
3. Update this README with description
4. Submit PR with title: `System: Add [Feature Name]`

---

## License

All system files and scripts in `.kos/` are licensed under **MIT License**.

Free to use, modify, and distribute.

---

**Last Updated:** March 31, 2026
**Schema Version:** 1.0.0
**Quantum Ready:** Yes (hash algorithm upgradeable)
