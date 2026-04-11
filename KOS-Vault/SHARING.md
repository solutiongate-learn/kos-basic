# KOS Frame Sharing Guide

**Share individual Knowledge Frames or curated collections — recipients integrate them directly into their own vault.**

*No central server · No account required · Works across any KOS vault worldwide*

---

## The Sharing Model

A Knowledge Frame Package (`.kfp`) is a self-contained ZIP file containing one or more published Knowledge Frames and a manifest. Anyone with a KOS vault can import it — their vault, their data, their control.

```
Your vault                              Recipient's vault
──────────────────────────────────────  ──────────────────────────────────────
Select frames to share                  Receives .kfp file
  │                                           │
  ▼                                           ▼
python package-frames.py           python import-package.py
  │                                           │
  ▼                                           ▼
my-pack.kfp ──── email / Drive ────► Frames appear in frames/{domain}/
                  GitHub / Slack       KF-IDs preserved. Hashes verified.
                  USB / any channel    Fully integrated. Searchable.
```

---

## Sender: Packaging Frames

### Package by KF-ID

```bash
python .kos/scripts/package-frames.py \
  --frames KF-ABCDEF-1234567890 KF-GHIJKL-0987654321 \
  --title "Healthcare Guidelines — Diabetes Pack" \
  --description "WHO and NHS guidelines for type 2 diabetes management" \
  --output diabetes-guidelines.kfp
```

### Package an entire folder

```bash
python .kos/scripts/package-frames.py \
  --folder frames/healthcare/ \
  --title "Healthcare Knowledge Pack — Q1 2026" \
  --output healthcare-q1-2026.kfp
```

### Package by tag

```bash
python .kos/scripts/package-frames.py \
  --tag "#healthcare#guidelines" \
  --output guidelines-pack.kfp
```

### Dry run first

```bash
# Preview what would be packaged (no file created)
python .kos/scripts/package-frames.py --dry-run \
  --folder frames/healthcare/
```

### Rules for packaging
- Only **published** frames can be packaged. Drafts are personal working notes — they cannot be shared until published.
- If your frames reference other frames not in the package, the manifest lists them as "external references" so recipients know what may be missing.

---

## Recipient: Importing a Package

### Step 1: Preview first (recommended)

```bash
# See what's in the package before importing
python .kos/scripts/import-package.py --info diabetes-guidelines.kfp

# Dry run — shows what would happen, creates nothing
python .kos/scripts/import-package.py --dry-run diabetes-guidelines.kfp
```

### Step 2: Import

```bash
python .kos/scripts/import-package.py diabetes-guidelines.kfp
```

Frames are placed in `frames/{domain}/` automatically — organised by the domain they were tagged with. They are immediately searchable in Obsidian and via `search.py`.

### Step 3: Open Obsidian

Imported frames appear in your vault's graph view. They are already published (immutable) — you read them as-is. To add your own analysis or notes:

```markdown
# Create a new Research Note frame
# In the YAML frontmatter, add:
kf-references:
  - "KF-ABCDEF-1234567890"    ← the imported frame's KF-ID

# Or create a child annotation:
kf-parent-id: "KF-ABCDEF-1234567890"
```

Your annotations live in your frame. The original knowledge stays unmodified.

---

## What's in a .kfp File

A `.kfp` file is a standard ZIP archive. You can inspect it with any zip tool:

```
diabetes-guidelines.kfp  (ZIP)
├── manifest.json                              ← package metadata
├── KF-ABCDEF-1234567890--who-diabetes.md     ← frame 1
├── KF-GHIJKL-0987654321--nhs-protocol.md     ← frame 2
└── KF-MNOPQR-5678901234--drug-guide.md       ← frame 3
```

The manifest contains:
```json
{
  "kfp-version": "1.0",
  "package-id": "PKG-XXXXXX-1234567890",
  "title": "Healthcare Guidelines — Diabetes Pack",
  "author": "sudhanshu",
  "source-vault": "KOS-Main-Vault",
  "frame-count": 3,
  "frames": [
    {
      "kf-id": "KF-ABCDEF-1234567890",
      "title": "WHO Diabetes Guidelines 2024",
      "domain": "healthcare",
      "hash": "sha256:a3f5c8d9..."
    }
  ],
  "external-references": []
}
```

---

## Integrity Verification

Every frame carries a `kf-hash` (SHA-256 of the file content, computed at publish time). When importing, `import-package.py` verifies each frame's content hash against the manifest. If any frame was modified after packaging, the import fails with a clear error.

This is the blockchain-inspired guarantee: **what the sender published is exactly what the recipient receives.**

To skip verification (not recommended):
```bash
python .kos/scripts/import-package.py --no-verify received.kfp
```

---

## Handling Duplicate Frames

If a frame you receive has the same KF-ID as one already in your vault, the importer skips it automatically. This is correct behaviour:

- Same KF-ID = same content (KF-IDs are hash-based, not random)
- The frame you already have is the same knowledge
- No duplicate, no conflict, no data loss

If the sender has a newer version of the frame (different KF-ID, `kf-parent-id` pointing to the old one), the new version imports alongside your existing one, and the version chain is preserved.

---

## Sharing Channels

A `.kfp` file is just a file. Share it however you like:

| Channel | Notes |
|---------|-------|
| **Email attachment** | Works for small packs (up to ~10 MB) |
| **GitHub Releases** | Publish to a GitHub repo for community access |
| **Google Drive / OneDrive** | Share a link; recipient downloads the `.kfp` |
| **Slack / Teams** | Upload as a file attachment |
| **USB / local transfer** | Simple and works offline |
| **KOS Community Hub** | Future: a public index of shared packages (Phase 3+) |

---

## Use Cases

**Within a team**
One team member researches and creates Knowledge Frames. They package the published frames and share via Slack or Teams. Each team member imports the pack and builds on it with their own annotations.

**Domain expert → community**
A domain expert packages their best frames by tag (`#healthcare#evidence-based`). They upload the `.kfp` to GitHub Releases. Any KOS user worldwide downloads and imports it — the expert's knowledge enters thousands of vaults.

**Consulting delivery**
A consultant packages research and analysis frames at the end of an engagement. The client receives a `.kfp` file. They import it into their vault — the knowledge persists independently of the consultant.

**Cross-organisation knowledge exchange**
Two organisations using KOS agree to exchange knowledge on a shared topic. Each packages their relevant frames and exchanges `.kfp` files. No shared infrastructure needed — each organisation imports into their own vault.

---

## Related Documentation

- [LINK-TYPES.md](LINK-TYPES.md) — All supported link types and source conventions
- [GITHUB-INTEGRATION.md](GITHUB-INTEGRATION.md) — Import files from GitHub as Knowledge Frames
- [ARCHITECTURE.md](ARCHITECTURE.md) — Full architecture including the sharing and federated model
- [README.md](README.md) — Quick start

---

*KOS Frame Sharing Guide — v1.0.0 — March 2026*
*Share knowledge, not infrastructure. Receive frames, not accounts.*
*Any vault. Any platform. Fully interoperable.*
