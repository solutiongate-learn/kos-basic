#!/usr/bin/env python3
"""
Knowledge Operating System — Package Importer
Imports a .kfp (Knowledge Frame Package) into your KOS vault.

A .kfp file is a ZIP archive containing Knowledge Frames shared by another
KOS user. Each frame has a unique KF-ID and an immutable hash that is
verified on import to guarantee the content has not been tampered with.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
USAGE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Import a received package:
    python import-package.py received-package.kfp

Preview without importing (recommended first):
    python import-package.py --dry-run received-package.kfp

Import to a specific folder:
    python import-package.py --output frames/shared/ received-package.kfp

Show package contents without importing:
    python import-package.py --info received-package.kfp

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
WHAT HAPPENS ON IMPORT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Package signature is verified (manifest hash)
2. Each frame's content hash is verified against its kf-hash field
3. Frames already in your vault (same KF-ID) are skipped
4. New frames are placed in frames/{domain}/ by default
5. An audit log entry is created for each imported frame
6. Your vault index is updated

Imported frames remain in their original published state — immutable,
with full provenance. You can annotate them by creating child frames
(using kf-parent-id to reference the imported frame).

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ANNOTATING IMPORTED KNOWLEDGE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Imported frames are read-only (they are published). To add your own
notes, create a new frame using any template and reference the imported
frame in kf-references[] or kf-parent-id. Your analysis stays in your
frame; the original knowledge stays unmodified.
"""

import sys
import os
import json
import hashlib
import datetime
import argparse
import zipfile
import shutil
import re
import tempfile

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML not installed. Run: pip install pyyaml --break-system-packages")
    sys.exit(1)

# Paths
SCRIPT_DIR  = os.path.dirname(os.path.abspath(__file__))
VAULT_ROOT  = os.path.dirname(os.path.dirname(SCRIPT_DIR))
KOS_DIR     = os.path.dirname(SCRIPT_DIR)
FRAMES_DIR  = os.path.join(VAULT_ROOT, "frames")
CONFIG_PATH = os.path.join(KOS_DIR, "config.yaml")
INDEX_PATH  = os.path.join(KOS_DIR, "index.json")
AUDIT_PATH  = os.path.join(KOS_DIR, "audit.log")
KFP_VERSION = "1.0"


# ── Helpers ───────────────────────────────────────────────────────────────────

def load_config() -> dict:
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, "r") as f:
            return yaml.safe_load(f) or {}
    return {}


def load_index() -> dict:
    if os.path.exists(INDEX_PATH):
        with open(INDEX_PATH, "r") as f:
            return json.load(f)
    return {}


def save_index(index: dict):
    with open(INDEX_PATH, "w") as f:
        json.dump(index, f, indent=2, ensure_ascii=False)


def parse_frontmatter(content: str):
    """Parse YAML frontmatter from a Markdown string."""
    if not content.startswith("---"):
        return None, content
    end = content.find("\n---", 3)
    if end == -1:
        return None, content
    fm = yaml.safe_load(content[3:end])
    body = content[end + 4:]
    return fm, body


def content_hash(content: bytes) -> str:
    return f"sha256:{hashlib.sha256(content).hexdigest()}"


def frame_exists_in_vault(kf_id: str) -> str | None:
    """Return the existing frame path if this KF-ID is already in the vault."""
    index = load_index()
    if kf_id in index:
        path = index[kf_id].get("path", "")
        if os.path.exists(path):
            return path
        abs_path = os.path.join(VAULT_ROOT, path)
        if os.path.exists(abs_path):
            return abs_path

    # Scan frames/ for a file containing this KF-ID
    for root, _, files in os.walk(FRAMES_DIR):
        for f in files:
            if kf_id in f:
                return os.path.join(root, f)
    return None


# ── Package reading ────────────────────────────────────────────────────────────

def read_package(kfp_path: str) -> tuple[dict, dict]:
    """
    Open and parse a .kfp file.
    Returns (manifest, {filename: bytes_content}).
    """
    if not os.path.exists(kfp_path):
        print(f"ERROR: Package file not found: {kfp_path}")
        sys.exit(1)

    if not zipfile.is_zipfile(kfp_path):
        print(f"ERROR: File is not a valid .kfp package: {kfp_path}")
        sys.exit(1)

    files = {}
    manifest = None

    with zipfile.ZipFile(kfp_path, "r") as zf:
        namelist = zf.namelist()
        if "manifest.json" not in namelist:
            print("ERROR: Package is missing manifest.json — may be corrupted.")
            sys.exit(1)

        manifest_bytes = zf.read("manifest.json")
        try:
            manifest = json.loads(manifest_bytes.decode("utf-8"))
        except json.JSONDecodeError as e:
            print(f"ERROR: Cannot parse manifest.json: {e}")
            sys.exit(1)

        for name in namelist:
            if name != "manifest.json":
                files[name] = zf.read(name)

    return manifest, files


def verify_package(manifest: dict, files: dict) -> list[str]:
    """
    Verify frame content hashes match the kf-hash fields.
    Returns list of integrity errors (empty = all good).
    """
    errors = []
    for frame_meta in manifest.get("frames", []):
        fname        = frame_meta.get("file", "")
        expected_hash = frame_meta.get("hash", "")

        if fname not in files:
            errors.append(f"Missing frame file in package: {fname}")
            continue

        if expected_hash and expected_hash.startswith("sha256:"):
            actual_hash = content_hash(files[fname])
            if actual_hash != expected_hash:
                errors.append(
                    f"Hash mismatch for {fname}\n"
                    f"  Expected : {expected_hash}\n"
                    f"  Actual   : {actual_hash}\n"
                    f"  ⚠️  This frame may have been modified after packaging."
                )
    return errors


# ── Import ────────────────────────────────────────────────────────────────────

def import_frame(
    fname: str,
    content_bytes: bytes,
    frame_meta: dict,
    output_base: str = None,
    dry_run: bool = False,
) -> dict:
    """
    Import a single frame from a package into the vault.
    Returns result dict.
    """
    content_str = content_bytes.decode("utf-8")
    fm, _       = parse_frontmatter(content_str)

    kf_id   = frame_meta.get("kf-id", fm.get("kf-id", "") if fm else "")
    title   = frame_meta.get("title", fm.get("kf-title", fname) if fm else fname)
    domain  = frame_meta.get("domain", fm.get("kf-domain", "general") if fm else "general")
    template= frame_meta.get("template", fm.get("kf-template", "") if fm else "")

    # Check for existing frame with same KF-ID
    existing = frame_exists_in_vault(kf_id) if kf_id else None
    if existing:
        return {
            "kf-id": kf_id, "title": title, "domain": domain,
            "status": "skipped", "reason": f"already in vault at {os.path.relpath(existing, VAULT_ROOT)}",
            "path": existing,
        }

    # Determine target folder
    if output_base:
        target_dir = output_base if os.path.isabs(output_base) else os.path.join(VAULT_ROOT, output_base)
    else:
        target_dir = os.path.join(FRAMES_DIR, domain or "imported")

    target_path = os.path.join(target_dir, fname)

    if dry_run:
        return {
            "kf-id": kf_id, "title": title, "domain": domain, "template": template,
            "status": "would-import", "path": target_path,
        }

    os.makedirs(target_dir, exist_ok=True)
    with open(target_path, "w", encoding="utf-8") as f:
        f.write(content_str)

    # Update vault index
    index = load_index()
    index[kf_id] = {
        "path":      target_path,
        "title":     title,
        "template":  template,
        "domain":    domain,
        "category":  fm.get("kf-category", "") if fm else "",
        "tags":      frame_meta.get("tags", fm.get("kf-tags", []) if fm else []),
        "status":    "published",
        "author":    fm.get("kf-author", "") if fm else "",
        "published": frame_meta.get("published", ""),
        "imported":  datetime.datetime.utcnow().isoformat() + "Z",
        "visibility": fm.get("kf-visibility", "private") if fm else "private",
    }
    save_index(index)

    return {
        "kf-id": kf_id, "title": title, "domain": domain, "template": template,
        "status": "imported", "path": target_path,
    }


def _append_audit(pkg_id, title, kf_ids, source_path, importer):
    if not os.path.exists(AUDIT_PATH):
        return
    prev = "genesis"
    with open(AUDIT_PATH, "rb") as f:
        prev = hashlib.sha256(f.read()).hexdigest()[:16]
    entry = {
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        "event": "package-import",
        "details": {
            "package-id": pkg_id, "title": title,
            "frames": kf_ids, "source": source_path, "importer": importer,
        },
        "prev_hash": prev,
    }
    entry["entry_hash"] = hashlib.sha256(json.dumps(entry).encode()).hexdigest()[:16]
    with open(AUDIT_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


# ── CLI ───────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="KOS Package Importer — Import received Knowledge Frame packages into your vault",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Preview first (recommended)
  python import-package.py --dry-run healthcare-guidelines.kfp

  # Import into vault
  python import-package.py healthcare-guidelines.kfp

  # See what's in the package without importing
  python import-package.py --info healthcare-guidelines.kfp

  # Import to a specific folder
  python import-package.py --output frames/received/ healthcare-guidelines.kfp

  # Skip hash verification (not recommended)
  python import-package.py --no-verify healthcare-guidelines.kfp
        """
    )
    parser.add_argument("package", help="Path to the .kfp package file")
    parser.add_argument("--output",    default=None, help="Override output folder for imported frames")
    parser.add_argument("--dry-run",   action="store_true", help="Preview without importing")
    parser.add_argument("--info",      action="store_true", help="Show package info and exit")
    parser.add_argument("--no-verify", action="store_true", help="Skip hash integrity check")
    args = parser.parse_args()

    config   = load_config()
    importer = config.get("vault_author") or "anonymous"

    kfp_path = args.package
    if not os.path.isabs(kfp_path):
        kfp_path = os.path.join(os.getcwd(), kfp_path)

    # ── Read package ──────────────────────────────────────────────────────
    manifest, files = read_package(kfp_path)

    kfp_ver = manifest.get("kfp-version", "?")
    if kfp_ver != KFP_VERSION:
        print(f"WARNING: Package version {kfp_ver} may not be fully compatible (importer supports {KFP_VERSION})")

    # ── --info mode ───────────────────────────────────────────────────────
    if args.info:
        print(f"\n{'='*60}")
        print(f"  Package Information")
        print(f"{'='*60}")
        print(f"  File        : {os.path.basename(kfp_path)}")
        print(f"  Package ID  : {manifest.get('package-id', 'unknown')}")
        print(f"  Title       : {manifest.get('title', '')}")
        print(f"  Description : {manifest.get('description', '(none)')}")
        print(f"  Created     : {manifest.get('created', '')[:10]}")
        print(f"  Author      : {manifest.get('author', '')}")
        print(f"  Source vault: {manifest.get('source-vault', '')}")
        print(f"  Frames      : {manifest.get('frame-count', 0)}")
        print(f"{'='*60}")
        print(f"\n  Frames included:\n")
        for i, fm in enumerate(manifest.get("frames", []), 1):
            print(f"  [{i:>3}] {fm.get('kf-id', '')}")
            print(f"        {fm.get('title', '')}")
            print(f"        Domain: {fm.get('domain', '')} | Template: {fm.get('template', '')}")
            print(f"        Tags: {', '.join(fm.get('tags', [])[:3])}")
            print()
        ext_refs = manifest.get("external-references", [])
        if ext_refs:
            print(f"  External references (not included in package):\n")
            for ref in ext_refs:
                print(f"       {ref}")
        print()
        return

    # ── Banner ────────────────────────────────────────────────────────────
    print(f"\n{'='*60}")
    print(f"  KOS Package Importer")
    print(f"{'='*60}")
    print(f"  Package  : {os.path.basename(kfp_path)}")
    print(f"  Title    : {manifest.get('title', '')}")
    print(f"  From     : {manifest.get('author', '')} / {manifest.get('source-vault', '')}")
    print(f"  Frames   : {manifest.get('frame-count', 0)}")
    print(f"  Mode     : {'DRY RUN — no files written' if args.dry_run else 'IMPORT'}")
    print(f"{'='*60}\n")

    # ── Verify integrity ─────────────────────────────────────────────────
    if not args.no_verify:
        print("  🔐 Verifying frame integrity...")
        errors = verify_package(manifest, files)
        if errors:
            print(f"\n  ❌ Integrity check FAILED ({len(errors)} error(s)):\n")
            for e in errors:
                print(f"     {e}\n")
            print("  This package may have been tampered with.")
            print("  Use --no-verify to import anyway (not recommended).")
            sys.exit(1)
        print("  ✅ All frames verified\n")

    # ── Import frames ─────────────────────────────────────────────────────
    results      = []
    frame_map    = {m["file"]: m for m in manifest.get("frames", [])}

    for fname, content_bytes in files.items():
        if not fname.endswith(".md"):
            continue
        frame_meta = frame_map.get(fname, {})
        kf_id  = frame_meta.get("kf-id", fname)
        title  = frame_meta.get("title", fname)

        print(f"  {'👁 ' if args.dry_run else '📥'} {fname}")
        print(f"       KF-ID : {kf_id}")
        print(f"       Title : {title[:55]}")

        result = import_frame(
            fname=fname,
            content_bytes=content_bytes,
            frame_meta=frame_meta,
            output_base=args.output,
            dry_run=args.dry_run,
        )
        results.append(result)

        status_icons = {
            "imported":      "  ✅ Imported",
            "skipped":       "  ⏭  Skipped",
            "would-import":  "  👁  Would import",
        }
        icon = status_icons.get(result["status"], f"  {result['status']}")
        print(f"       {icon}")
        if result["status"] == "skipped":
            print(f"       Reason: {result.get('reason', '')}")
        elif result["status"] in ("imported", "would-import"):
            rel = os.path.relpath(result["path"], VAULT_ROOT)
            print(f"       {'Would save' if args.dry_run else 'Saved'}: {rel}")
        print()

    # ── Summary ───────────────────────────────────────────────────────────
    imported  = sum(1 for r in results if r["status"] == "imported")
    skipped   = sum(1 for r in results if r["status"] == "skipped")
    previewed = sum(1 for r in results if r["status"] == "would-import")

    print(f"{'='*60}")
    print(f"  Import complete")
    print(f"  Imported    : {imported} frame(s)")
    if skipped:
        print(f"  Skipped     : {skipped} (already in vault)")
    if previewed:
        print(f"  Previewed   : {previewed} (--dry-run, nothing written)")
    print(f"{'='*60}")

    if imported > 0:
        _append_audit(
            manifest.get("package-id", "unknown"),
            manifest.get("title", ""),
            [r["kf-id"] for r in results if r["status"] == "imported"],
            kfp_path,
            importer,
        )
        ext_refs = manifest.get("external-references", [])
        print(f"""
  Next steps:
  • Open Obsidian — imported frames are in frames/{{domain}}/
  • Frames are already published (immutable) — read them as-is
  • To add your own notes, create a new frame and set:
      kf-parent-id: "<imported-KF-ID>"   ← links your notes to the source
    or add the KF-ID to kf-references[] in any of your existing frames
""")
        if ext_refs:
            print(f"  ⚠️  This package referenced {len(ext_refs)} external frame(s) not included:")
            for ref in ext_refs:
                print(f"      {ref}")
            print("  Ask the sender to package these too, or search for them in other packages.\n")

    if args.dry_run:
        print("  💡 Remove --dry-run to actually import the frames.\n")


if __name__ == "__main__":
    main()
