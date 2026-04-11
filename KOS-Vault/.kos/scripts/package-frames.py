#!/usr/bin/env python3
"""
Knowledge Operating System — Frame Packager
Exports one or more Knowledge Frames as a shareable .kfp (Knowledge Frame Package).

A .kfp file is a standard ZIP archive containing:
  - manifest.json   ← package metadata, frame list, dependency info
  - *.md files      ← the Knowledge Frame files themselves

The recipient runs import-package.py to integrate the frames into their own vault.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
USAGE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Package specific frames by KF-ID:
    python package-frames.py --frames KF-ABCDEF-1234567890 KF-GHIJKL-0987654321

Package frames from a folder:
    python package-frames.py --folder frames/healthcare/

Package frames matching a tag:
    python package-frames.py --tag "#healthcare#guidelines"

Package a single frame file:
    python package-frames.py --file frames/healthcare/KF-ABCDEF-1234567890--report.md

With metadata:
    python package-frames.py \\
        --frames KF-ABCDEF-1234567890 \\
        --title "Healthcare Guidelines Q1 2026" \\
        --description "Selected WHO guidelines for diabetes management" \\
        --output healthcare-guidelines.kfp

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PACKAGE FORMAT (.kfp)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

my-package.kfp  (ZIP archive)
├── manifest.json          ← package metadata
├── KF-ABCDEF-1234567890--frame-one.md
├── KF-GHIJKL-0987654321--frame-two.md
└── KF-MNOPQR-5678901234--frame-three.md

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
IMMUTABILITY & PROVENANCE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Only PUBLISHED frames can be packaged. Draft frames are personal working
notes — they are excluded by design, since unpublished content hasn't gone
through the quality gate.

The manifest stores each frame's kf-hash. On import, the recipient's vault
engine verifies the hash matches the file content — ensuring frames have not
been tampered with in transit.
"""

import sys
import os
import json
import hashlib
import datetime
import argparse
import zipfile
import re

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


def parse_frontmatter(file_path: str):
    """Parse YAML frontmatter from a Markdown file."""
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    if not content.startswith("---"):
        return None, content
    end = content.find("\n---", 3)
    if end == -1:
        return None, content
    fm = yaml.safe_load(content[3:end])
    body = content[end + 4:]
    return fm, body


def file_hash(path: str) -> str:
    with open(path, "rb") as f:
        return f"sha256:{hashlib.sha256(f.read()).hexdigest()}"


def generate_package_id(title: str, author: str) -> str:
    """Generate a unique Package ID."""
    source   = f"{title}|{author}|{datetime.datetime.utcnow().isoformat()}"
    h        = hashlib.sha256(source.encode()).hexdigest()
    h2       = hashlib.sha256((source + "pkg").encode()).hexdigest()
    alpha    = re.sub(r"[^a-zA-Z]", "", (h + h2).upper())[:6]
    numeric  = re.sub(r"[^0-9]", "", h)[:10]
    return f"PKG-{alpha}-{numeric}"


# ── Frame discovery ────────────────────────────────────────────────────────────

def find_all_frame_files() -> list[str]:
    """Find all .md files under the frames/ directory."""
    frames = []
    for root, _, files in os.walk(FRAMES_DIR):
        for f in files:
            if f.endswith(".md"):
                frames.append(os.path.join(root, f))
    return frames


def find_frame_by_id(kf_id: str) -> str | None:
    """Find a frame file by its KF-ID. Searches index first, then filesystem."""
    # Try index
    index = load_index()
    if kf_id in index:
        path = index[kf_id].get("path", "")
        if os.path.exists(path):
            return path
        # Path in index might be relative
        abs_path = os.path.join(VAULT_ROOT, path)
        if os.path.exists(abs_path):
            return abs_path

    # Fallback: scan frames/ for filename containing kf_id
    for f in find_all_frame_files():
        if kf_id in os.path.basename(f):
            return f

    # Last resort: read frontmatter of every frame
    for f in find_all_frame_files():
        try:
            fm, _ = parse_frontmatter(f)
            if fm and fm.get("kf-id") == kf_id:
                return f
        except Exception:
            continue
    return None


def find_frames_in_folder(folder_path: str) -> list[str]:
    """Find all .md frame files in a given folder (recursive)."""
    if not os.path.isabs(folder_path):
        folder_path = os.path.join(VAULT_ROOT, folder_path)
    files = []
    for root, _, fnames in os.walk(folder_path):
        for f in fnames:
            if f.endswith(".md"):
                files.append(os.path.join(root, f))
    return files


def find_frames_by_tag(tag: str) -> list[str]:
    """Find all frame files containing a specific tag."""
    results = []
    for f in find_all_frame_files():
        try:
            fm, _ = parse_frontmatter(f)
            if fm and tag in (fm.get("kf-tags") or []):
                results.append(f)
        except Exception:
            continue
    return results


# ── Validation ─────────────────────────────────────────────────────────────────

def validate_frame_for_packaging(file_path: str) -> tuple[dict | None, list[str]]:
    """
    Validate a frame is suitable for packaging.
    Returns (frontmatter, list_of_issues).
    Only published frames can be packaged.
    """
    issues = []
    try:
        fm, _ = parse_frontmatter(file_path)
    except Exception as e:
        return None, [f"Cannot read file: {e}"]

    if not fm:
        return None, ["No YAML frontmatter found"]

    status = fm.get("kf-status", "")
    if status != "published":
        issues.append(
            f"Status is '{status}' — only published frames can be packaged. "
            f"Run: python .kos/scripts/publish-frame.py {os.path.relpath(file_path, VAULT_ROOT)}"
        )

    if not fm.get("kf-id") or fm.get("kf-id") == "KF-XXXXXX-0000000000":
        issues.append("KF-ID is missing or is the placeholder")

    if not fm.get("kf-hash"):
        issues.append("kf-hash is null — frame may not have been properly published")

    return fm, issues


# ── Packaging ──────────────────────────────────────────────────────────────────

def build_manifest(
    frames_meta: list[dict],
    title: str,
    description: str,
    author: str,
    vault_name: str,
) -> dict:
    """Build the package manifest."""
    pkg_id  = generate_package_id(title, author)
    now     = datetime.datetime.utcnow().isoformat() + "Z"

    # Collect all KF-IDs referenced by included frames but not included themselves
    included_ids  = {m["kf-id"] for m in frames_meta}
    external_refs = set()
    for m in frames_meta:
        for ref in m.get("kf-references", []) or []:
            if ref and ref not in included_ids:
                external_refs.add(ref)
        parent = m.get("kf-parent-id")
        if parent and parent not in included_ids:
            external_refs.add(parent)

    return {
        "kfp-version": KFP_VERSION,
        "package-id": pkg_id,
        "title": title,
        "description": description,
        "created": now,
        "author": author,
        "source-vault": vault_name,
        "frame-count": len(frames_meta),
        "frames": [
            {
                "kf-id":       m["kf-id"],
                "title":       m.get("kf-title", ""),
                "template":    m.get("kf-template", ""),
                "domain":      m.get("kf-domain", ""),
                "tags":        m.get("kf-tags", []),
                "published":   m.get("kf-published", ""),
                "hash":        m.get("kf-hash", ""),
                "file":        m["_filename"],
            }
            for m in frames_meta
        ],
        "external-references": sorted(external_refs),
        "note": (
            "External references are KF-IDs referenced by frames in this package "
            "but not included. Import the package first; then search for these IDs "
            "in other packages or vaults to complete the knowledge chain."
            if external_refs else ""
        ),
    }


def create_package(
    frame_files: list[str],
    title: str,
    description: str,
    output_path: str,
    author: str,
    vault_name: str,
    dry_run: bool = False,
) -> dict:
    """
    Create a .kfp package from a list of frame file paths.
    Returns a summary dict.
    """
    frames_meta  = []
    skipped      = []
    included     = []

    print(f"\n  Validating {len(frame_files)} frame(s)...\n")

    for fpath in frame_files:
        rel = os.path.relpath(fpath, VAULT_ROOT)
        fm, issues = validate_frame_for_packaging(fpath)

        if issues:
            print(f"  ⚠️  SKIP  {rel}")
            for issue in issues:
                print(f"           → {issue}")
            skipped.append({"path": fpath, "issues": issues})
            continue

        fname = os.path.basename(fpath)
        fm["_filename"] = fname
        fm["_filepath"] = fpath
        fm["_filehash"] = file_hash(fpath)
        frames_meta.append(fm)
        included.append(fpath)
        print(f"  ✅  OK    {rel}")
        print(f"           KF-ID: {fm.get('kf-id')} | {fm.get('kf-title', '')[:50]}")

    print()

    if not frames_meta:
        return {"status": "error", "message": "No publishable frames found to package.", "skipped": skipped}

    manifest = build_manifest(frames_meta, title, description, author, vault_name)

    if dry_run:
        print("  📦 Package preview (--dry-run, no file written):")
        print(f"     Package ID   : {manifest['package-id']}")
        print(f"     Title        : {title}")
        print(f"     Frames       : {len(frames_meta)}")
        print(f"     Ext. refs    : {len(manifest['external-references'])}")
        print(f"     Output would : {output_path}")
        return {"status": "dry-run", "manifest": manifest, "skipped": skipped}

    # Write the .kfp zip
    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zf:
        # Write manifest
        zf.writestr("manifest.json", json.dumps(manifest, indent=2, ensure_ascii=False))

        # Write each frame file
        for fm in frames_meta:
            zf.write(fm["_filepath"], fm["_filename"])

    pkg_hash = file_hash(output_path)

    # Append to audit log
    _append_audit(manifest["package-id"], title, [m["kf-id"] for m in frames_meta], output_path)

    return {
        "status": "created",
        "package-id": manifest["package-id"],
        "output": output_path,
        "frame-count": len(frames_meta),
        "skipped": skipped,
        "external-references": manifest["external-references"],
        "package-hash": pkg_hash,
    }


def _append_audit(pkg_id, title, kf_ids, output_path):
    if not os.path.exists(AUDIT_PATH):
        return
    prev = "genesis"
    if os.path.exists(AUDIT_PATH):
        with open(AUDIT_PATH, "rb") as f:
            prev = hashlib.sha256(f.read()).hexdigest()[:16]
    entry = {
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        "event": "package-export",
        "details": {"package-id": pkg_id, "title": title,
                    "frames": kf_ids, "output": output_path},
        "prev_hash": prev,
    }
    entry["entry_hash"] = hashlib.sha256(json.dumps(entry).encode()).hexdigest()[:16]
    with open(AUDIT_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


# ── CLI ───────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="KOS Frame Packager — Export Knowledge Frames as shareable .kfp packages",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Package specific frames by KF-ID
  python package-frames.py --frames KF-ABCDEF-1234567890 KF-GHIJKL-0987654321

  # Package all frames in a folder
  python package-frames.py --folder frames/healthcare/

  # Package frames with a specific tag
  python package-frames.py --tag "#healthcare#guidelines"

  # Package a single file
  python package-frames.py --file frames/healthcare/KF-ABCDEF--report.md

  # With full metadata
  python package-frames.py \\
    --folder frames/healthcare/ \\
    --title "Healthcare Guidelines Pack" \\
    --description "WHO and NHS guidelines for diabetes management" \\
    --output healthcare-guidelines-2026.kfp

  # Dry run — preview without creating file
  python package-frames.py --dry-run --folder frames/healthcare/
        """
    )

    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--frames", nargs="+", metavar="KF-ID",
                     help="One or more KF-IDs to package")
    src.add_argument("--folder", metavar="PATH",
                     help="Package all published frames in this folder")
    src.add_argument("--tag", metavar="TAG",
                     help="Package all frames with this tag, e.g. #healthcare#guidelines")
    src.add_argument("--file", metavar="FILE",
                     help="Package a single frame file")

    parser.add_argument("--title",       default=None, help="Package title")
    parser.add_argument("--description", default="",   help="Package description")
    parser.add_argument("--output",      default=None, help="Output .kfp filename")
    parser.add_argument("--dry-run",     action="store_true")
    args = parser.parse_args()

    config     = load_config()
    author     = config.get("vault_author") or config.get("author") or "anonymous"
    vault_name = config.get("vault_name") or "KOS-Vault"

    # ── Collect frame files ────────────────────────────────────────────────
    frame_files = []

    if args.frames:
        for kf_id in args.frames:
            path = find_frame_by_id(kf_id)
            if path:
                frame_files.append(path)
            else:
                print(f"  WARNING: KF-ID not found: {kf_id}")

    elif args.folder:
        frame_files = find_frames_in_folder(args.folder)
        if not frame_files:
            print(f"ERROR: No .md files found in folder: {args.folder}")
            sys.exit(1)

    elif args.tag:
        frame_files = find_frames_by_tag(args.tag)
        if not frame_files:
            print(f"ERROR: No frames found with tag: {args.tag}")
            sys.exit(1)

    elif args.file:
        fpath = args.file if os.path.isabs(args.file) else os.path.join(VAULT_ROOT, args.file)
        if not os.path.exists(fpath):
            print(f"ERROR: File not found: {args.file}")
            sys.exit(1)
        frame_files = [fpath]

    # Remove duplicates
    frame_files = list(dict.fromkeys(frame_files))

    # ── Defaults ──────────────────────────────────────────────────────────
    title = args.title
    if not title:
        if args.folder:
            folder_name = os.path.basename(args.folder.rstrip("/\\"))
            title = f"KOS Package — {folder_name.replace('-', ' ').replace('_', ' ').title()}"
        elif args.tag:
            title = f"KOS Package — {args.tag}"
        elif args.frames and len(args.frames) == 1:
            title = f"KOS Package — {args.frames[0]}"
        else:
            title = f"KOS Package — {datetime.datetime.utcnow().strftime('%Y-%m-%d')}"

    output = args.output
    if not output:
        safe = re.sub(r"[^\w\-]", "_", title.lower())[:40]
        output = os.path.join(VAULT_ROOT, f"{safe}.kfp")

    if not output.endswith(".kfp"):
        output += ".kfp"

    # ── Banner ─────────────────────────────────────────────────────────────
    print(f"\n{'='*60}")
    print(f"  KOS Frame Packager")
    print(f"{'='*60}")
    print(f"  Title   : {title}")
    print(f"  Frames  : {len(frame_files)} candidate(s)")
    print(f"  Author  : {author}")
    print(f"  Output  : {os.path.relpath(output, VAULT_ROOT)}")
    print(f"  Mode    : {'DRY RUN' if args.dry_run else 'PACKAGE'}")
    print(f"{'='*60}")

    result = create_package(
        frame_files=frame_files,
        title=title,
        description=args.description,
        output_path=output,
        author=author,
        vault_name=vault_name,
        dry_run=args.dry_run,
    )

    if result["status"] == "error":
        print(f"\n  ❌ {result['message']}")
        sys.exit(1)

    if result["status"] == "dry-run":
        return

    # Success
    print(f"{'='*60}")
    print(f"  ✅ Package created")
    print(f"  File     : {os.path.relpath(result['output'], VAULT_ROOT)}")
    print(f"  ID       : {result['package-id']}")
    print(f"  Frames   : {result['frame-count']}")
    if result.get("skipped"):
        print(f"  Skipped  : {len(result['skipped'])} (not published)")
    if result.get("external-references"):
        print(f"\n  ⚠️  External references (frames referenced but NOT included):")
        for ref in result["external-references"]:
            print(f"      {ref}")
        print(f"     Recipients may want these too — package them separately.")
    print(f"{'='*60}")
    print(f"""
  Share this .kfp file with anyone. They import it with:
      python .kos/scripts/import-package.py {os.path.basename(result['output'])}

  The recipient does NOT need to be using your vault —
  frames import into any KOS vault automatically.
""")


if __name__ == "__main__":
    main()
