#!/usr/bin/env python3
"""
Knowledge Operating System — GitHub Importer
Imports files from any GitHub repository as text-based Knowledge Frames
with clickable hyperlinks back to the source. No files are downloaded.

Works for ANY KOS user — no setup required for public repos.
For private repos, set a GitHub Personal Access Token (see below).

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DESIGN PRINCIPLE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Files stay on GitHub — your KF is the knowledge wrapper around them.
Each frame stores:
  • A clickable link to the file on GitHub (view in browser)
  • A clickable link to the file's raw content (for markdown/text)
  • A clickable link to the folder it lives in
  • The GitHub SHA as the cryptographic anchor (blockchain-analog)
  • Space for your summary, analysis, and notes — in plain text

Nothing is downloaded. Everything is text. The KF lives in Obsidian;
the source lives on GitHub. They are linked, not merged.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
USAGE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Import a single file:
    python github-import.py https://github.com/user/repo/blob/main/docs/report.pdf

Import an entire folder:
    python github-import.py https://github.com/user/repo/tree/main/knowledgebase/

Dry run (preview without creating frames):
    python github-import.py --dry-run https://github.com/user/repo/tree/main/docs/

With a private repo token:
    python github-import.py --token ghp_xxxx https://github.com/user/private-repo/blob/main/file.md

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PRIVATE REPOS — AUTHENTICATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Option A: CLI flag       python github-import.py --token ghp_xxxx <url>
Option B: Environment    export GITHUB_TOKEN=ghp_xxxx
Option C: .kos/config.yaml  → github_token: ghp_xxxx  (add to .gitignore!)

Create a token at: https://github.com/settings/tokens
Required scopes: repo (private) or public_repo (public only)
"""

import sys
import os
import json
import hashlib
import datetime
import argparse
import re
import urllib.request
import urllib.parse
import urllib.error

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML not installed. Run: pip install pyyaml --break-system-packages")
    sys.exit(1)


# ── Constants ────────────────────────────────────────────────────────────────

GITHUB_API_BASE = "https://api.github.com"

# Map extensions → KOS template + human label
EXTENSION_MAP = {
    # Documents
    ".pdf":  ("media-document", "pdf",      "📄"),
    ".docx": ("media-document", "docx",     "📝"),
    ".doc":  ("media-document", "doc",      "📝"),
    ".xlsx": ("media-document", "xlsx",     "📊"),
    ".xls":  ("media-document", "xlsx",     "📊"),
    ".pptx": ("media-document", "pptx",     "📊"),
    ".ppt":  ("media-document", "pptx",     "📊"),
    ".csv":  ("media-document", "csv",      "📊"),
    ".txt":  ("media-document", "txt",      "📄"),
    ".html": ("media-document", "html",     "🌐"),
    ".epub": ("media-document", "epub",     "📚"),
    # Markdown → research note
    ".md":   ("research-note",  "markdown", "📝"),
    ".mdx":  ("research-note",  "markdown", "📝"),
    ".rst":  ("research-note",  "rst",      "📝"),
    # Images
    ".jpg":  ("media-image",    "image",    "🖼"),
    ".jpeg": ("media-image",    "image",    "🖼"),
    ".png":  ("media-image",    "image",    "🖼"),
    ".gif":  ("media-image",    "image",    "🖼"),
    ".webp": ("media-image",    "image",    "🖼"),
    ".svg":  ("media-image",    "svg",      "🖼"),
    # Video
    ".mp4":  ("media-video",    "mp4",      "🎬"),
    ".mov":  ("media-video",    "mov",      "🎬"),
    ".avi":  ("media-video",    "avi",      "🎬"),
    # Audio
    ".mp3":  ("media-audio",    "mp3",      "🎵"),
    ".wav":  ("media-audio",    "wav",      "🎵"),
    ".m4a":  ("media-audio",    "m4a",      "🎵"),
    # Transcripts
    ".srt":  ("media-transcript", "srt",   "💬"),
    ".vtt":  ("media-transcript", "vtt",   "💬"),
}

# Paths
SCRIPT_DIR  = os.path.dirname(os.path.abspath(__file__))
VAULT_ROOT  = os.path.dirname(os.path.dirname(SCRIPT_DIR))
KOS_DIR     = os.path.dirname(SCRIPT_DIR)
FRAMES_DIR  = os.path.join(VAULT_ROOT, "frames")
CONFIG_PATH = os.path.join(KOS_DIR, "config.yaml")
AUDIT_PATH  = os.path.join(KOS_DIR, "audit.log")


# ── Helpers ───────────────────────────────────────────────────────────────────

def load_config() -> dict:
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, "r") as f:
            return yaml.safe_load(f) or {}
    return {}


def resolve_token(cli_token: str = None) -> str | None:
    if cli_token:
        return cli_token
    return os.environ.get("GITHUB_TOKEN") or load_config().get("github_token")


def github_api_get(path: str, token: str = None) -> dict:
    url = f"{GITHUB_API_BASE}{path}"
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "KOS-GitHub-Importer/1.0")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        msgs = {
            401: "GitHub authentication failed. Check your token.",
            403: "GitHub rate limit or access denied. Use --token for higher limits.",
            404: f"Not found on GitHub: {path}",
        }
        print(f"ERROR: {msgs.get(e.code, f'GitHub API error {e.code}: {e.reason}')}")
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"ERROR: Network error — {e.reason}")
        sys.exit(1)


def parse_github_url(url: str) -> dict:
    """
    Parse a GitHub URL into components.
    Handles:
        https://github.com/user/repo/blob/branch/path/file.ext  → file
        https://github.com/user/repo/tree/branch/folder/         → folder
        https://raw.githubusercontent.com/user/repo/branch/file  → raw file
    """
    raw = re.match(
        r"https://raw\.githubusercontent\.com/([^/]+)/([^/]+)/([^/]+)/(.+)", url
    )
    if raw:
        return {"owner": raw.group(1), "repo": raw.group(2),
                "ref": raw.group(3), "path": raw.group(4), "url_type": "file"}

    std = re.match(
        r"https://github\.com/([^/]+)/([^/]+)/(blob|tree)/([^/]+)/?(.+)?", url
    )
    if std:
        return {
            "owner": std.group(1), "repo": std.group(2),
            "ref": std.group(4),
            "path": std.group(5) or "",
            "url_type": "file" if std.group(3) == "blob" else "folder",
        }

    bare = re.match(r"https://github\.com/([^/]+)/([^/]+)/?$", url)
    if bare:
        return {"owner": bare.group(1), "repo": bare.group(2),
                "ref": "main", "path": "", "url_type": "folder"}

    raise ValueError(
        f"Cannot parse GitHub URL: {url}\n"
        "Expected:\n"
        "  https://github.com/user/repo/blob/main/path/file.pdf\n"
        "  https://github.com/user/repo/tree/main/folder/"
    )


def detect_domain(path: str) -> str:
    """Infer KOS domain from path keywords."""
    p = path.lower()
    for kw, dom in [
        ("healthcare", "healthcare"), ("health", "healthcare"), ("medical", "healthcare"),
        ("finance", "finance"), ("financial", "finance"), ("banking", "finance"),
        ("legal", "legal"), ("law", "legal"),
        ("education", "education"), ("learning", "education"), ("course", "education"),
        ("hr", "hr"), ("people", "hr"), ("talent", "hr"),
        ("product", "product"),
        ("engineering", "technology"), ("tech", "technology"),
        ("research", "research"), ("science", "research"),
        ("business", "business"), ("strategy", "business"),
        ("operations", "operations"), ("ops", "operations"),
        ("personal", "personal"), ("journal", "personal"),
    ]:
        if kw in p:
            return dom
    return "general"


def generate_kf_id(title: str, github_sha: str) -> str:
    """
    Deterministic KF-ID anchored to the GitHub SHA.
    Same file + same commit = same KF-ID, every time, for every user.
    """
    source   = f"{title}|github|{github_sha}"
    h1       = hashlib.sha256(source.encode()).hexdigest()
    h2       = hashlib.sha256((source + "alpha").encode()).hexdigest()
    alpha    = re.sub(r"[^a-zA-Z]", "", (h1 + h2).upper())[:6]
    numeric  = re.sub(r"[^0-9]", "", h1)
    while len(numeric) < 10:
        numeric += re.sub(r"[^0-9]", "", hashlib.sha256(numeric.encode()).hexdigest())
    return f"KF-{alpha}-{numeric[:10]}"


def folder_url(owner: str, repo: str, path: str, ref: str) -> str:
    """GitHub URL to the folder containing this file."""
    folder = os.path.dirname(path)
    if folder:
        return f"https://github.com/{owner}/{repo}/tree/{ref}/{folder}"
    return f"https://github.com/{owner}/{repo}/tree/{ref}"


def repo_url(owner: str, repo: str) -> str:
    return f"https://github.com/{owner}/{repo}"


# ── Frame builder ─────────────────────────────────────────────────────────────

def build_frame(
    file_info: dict,
    owner: str,
    repo: str,
    ref: str,
    author: str,
) -> tuple[str, str]:
    """
    Build a text-only Knowledge Frame for a GitHub file.
    No file is downloaded — the frame contains clickable links only.
    Returns (kf_id, markdown_content).
    """
    now     = datetime.datetime.utcnow().isoformat() + "Z"
    name    = file_info["name"]
    ext     = os.path.splitext(name)[1].lower()
    path    = file_info.get("path", name)

    template, fmt, icon = EXTENSION_MAP.get(ext, ("media-document", "other", "📄"))
    domain  = detect_domain(path)

    title_base  = os.path.splitext(name)[0].replace("-", " ").replace("_", " ").title()
    title       = title_base

    sha         = file_info.get("sha", "unknown")
    html_url    = file_info.get("html_url", f"https://github.com/{owner}/{repo}/blob/{ref}/{path}")
    raw_url     = file_info.get("download_url") or f"https://raw.githubusercontent.com/{owner}/{repo}/{ref}/{path}"
    folder_link = folder_url(owner, repo, path, ref)
    r_url       = repo_url(owner, repo)

    kf_id = generate_kf_id(title, sha)

    # Tags
    tags = [
        f"#source#github",
        f"#{domain}",
        f"#media#{fmt}",
        f"#github#{owner}",
        f"#status#draft",
    ]

    tags_yaml = "\n".join(f'  - "{t}"' for t in tags)

    content = f"""---
kf-id: "{kf_id}"
kf-hash: null
kf-version: "1.0.0"
kf-parent-id: null
kf-chain: []

kf-template: "{template}"
kf-template-version: "1.0.0"

kf-title: "{title}"
kf-created: "{now}"
kf-modified: "{now}"
kf-published: null
kf-author: "{author}"
kf-status: "draft"
kf-visibility: "private"

kf-domain: "{domain}"
kf-category: "github-import"
kf-tags:
{tags_yaml}

kf-links:
  - url: "{html_url}"
    title: "{icon} View {name} on GitHub"
    type: "source"
  - url: "{folder_link}"
    title: "📁 View parent folder on GitHub"
    type: "folder"
  - url: "{raw_url}"
    title: "📋 View raw content"
    type: "raw"
  - url: "{r_url}"
    title: "🗄 View repository"
    type: "repository"

kf-references: []
kf-rating: null
kf-summary: null

kf-properties:
  # ── GitHub source (immutable anchor) ───────────────────────────────────
  github-repo: "{owner}/{repo}"
  github-branch: "{ref}"
  github-path: "{path}"
  github-sha: "{sha}"
  github-html-url: "{html_url}"
  github-raw-url: "{raw_url}"
  github-folder-url: "{folder_link}"
  github-imported-at: "{now}"

  # ── File metadata ───────────────────────────────────────────────────────
  file-name: "{name}"
  file-format: "{fmt}"
  file-size-bytes: {file_info.get("size", 0)}
  source-type: "github-link"           # link only — file NOT downloaded
  language: "en"

  # ── Linked frames ───────────────────────────────────────────────────────
  related-frames: []
  cited-by: []
---

## {icon} {title}

| Field | Value |
|-------|-------|
| **File** | [{name}]({html_url}) |
| **Folder** | [📁 {os.path.dirname(path) or '/'}]({folder_link}) |
| **Repository** | [{owner}/{repo}]({r_url}) |
| **Branch** | `{ref}` |
| **Format** | `{fmt.upper()}` |
| **GitHub SHA** | `{sha[:12]}...` |
| **Imported** | {now[:10]} |

> 🔗 **[Open file on GitHub →]({html_url})**

---

## Summary

[3–5 sentences. What is this file about? What is its purpose? Who produced it and for what audience? What are the key conclusions or takeaways?]

---

## Key Points

- [Main point 1]
- [Main point 2]
- [Main point 3]

---

## Sections & Contents

| Section / Topic | Notes |
|-----------------|-------|
|                 |       |

---

## My Analysis

[Your assessment: reliability, relevance to your current work, what this confirms or challenges, what action it suggests.]

---

## Limitations & Caveats

[Any weaknesses, gaps, or context the reader needs before relying on this source.]

---

## Connected Frames

- Referenced in: [[]]
- Related evidence: [[]]

---

## Quick Links

- {icon} [View file on GitHub]({html_url})
- 📁 [View parent folder]({folder_link})
- 📋 [View raw content]({raw_url})
- 🗄 [View repository]({r_url})

---

*KOS GitHub Frame — {name} — SHA `{sha[:12]}`*
*[{owner}/{repo}]({r_url}) · Branch `{ref}` · Imported {now[:10]}*
"""
    return kf_id, content


# ── File discovery ─────────────────────────────────────────────────────────────

def get_files(owner: str, repo: str, path: str, ref: str, token: str = None) -> list:
    """Recursively list all files in a GitHub folder."""
    api_path = f"/repos/{owner}/{repo}/contents/{path}"
    if ref:
        api_path += f"?ref={ref}"
    items = github_api_get(api_path, token)

    files = []
    if isinstance(items, list):
        for item in items:
            if item["type"] == "file":
                files.append(item)
            elif item["type"] == "dir":
                files.extend(get_files(owner, repo, item["path"], ref, token))
    elif isinstance(items, dict) and items.get("type") == "file":
        files.append(items)
    return files


# ── Import ────────────────────────────────────────────────────────────────────

def import_file(
    file_info: dict,
    owner: str,
    repo: str,
    ref: str,
    author: str,
    dry_run: bool = False,
    output_dir: str = None,
) -> dict:
    """Import one GitHub file as a Knowledge Frame. Returns result dict."""
    name   = file_info["name"]
    ext    = os.path.splitext(name)[1].lower()
    domain = detect_domain(file_info.get("path", ""))

    target = output_dir or os.path.join(FRAMES_DIR, domain)
    os.makedirs(target, exist_ok=True)

    kf_id, content = build_frame(file_info, owner, repo, ref, author)

    safe = re.sub(r"[^\w\-.]", "_", os.path.splitext(name)[0])
    frame_path = os.path.join(target, f"{kf_id}--{safe}.md")

    if dry_run:
        return {"kf_id": kf_id, "path": frame_path, "domain": domain, "status": "dry-run"}

    if os.path.exists(frame_path):
        return {"kf_id": kf_id, "path": frame_path, "domain": domain,
                "status": "skipped (already exists)"}

    with open(frame_path, "w", encoding="utf-8") as f:
        f.write(content)

    _append_audit(kf_id, name, owner, repo, file_info.get("sha", ""), frame_path)

    return {"kf_id": kf_id, "path": frame_path, "domain": domain, "status": "created"}


def _append_audit(kf_id, filename, owner, repo, sha, frame_path):
    if not os.path.exists(AUDIT_PATH):
        return
    prev = "genesis"
    if os.path.exists(AUDIT_PATH):
        with open(AUDIT_PATH, "rb") as f:
            prev = hashlib.sha256(f.read()).hexdigest()[:16]
    entry = {
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        "event": "github-import",
        "details": {"kf-id": kf_id, "file": filename,
                    "repo": f"{owner}/{repo}", "sha": sha, "frame": frame_path},
        "prev_hash": prev,
    }
    entry["entry_hash"] = hashlib.sha256(json.dumps(entry).encode()).hexdigest()[:16]
    with open(AUDIT_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


# ── CLI ───────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="KOS GitHub Importer — Create Knowledge Frames with clickable GitHub links",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python github-import.py https://github.com/user/repo/blob/main/report.pdf
  python github-import.py https://github.com/user/repo/tree/main/knowledgebase/
  python github-import.py --dry-run https://github.com/user/repo/tree/main/docs/
  python github-import.py --repo owner/repo --path knowledgebase/ --branch main
  python github-import.py --skip-ext .png .jpg <url>
  python github-import.py --token ghp_xxxx https://github.com/user/private-repo/...
        """
    )
    parser.add_argument("url",       nargs="?",  help="GitHub file or folder URL")
    parser.add_argument("--repo",                help="owner/repo (alternative to URL)")
    parser.add_argument("--path",    default="", help="Path within repo (use with --repo)")
    parser.add_argument("--branch",  default="main")
    parser.add_argument("--author",  default=None)
    parser.add_argument("--token",   default=None)
    parser.add_argument("--output",  default=None, help="Override output folder for frames")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--skip-ext", nargs="+", default=[],
                        help="Extensions to skip, e.g. --skip-ext .png .svg")
    args = parser.parse_args()

    token  = resolve_token(args.token)
    config = load_config()
    author = args.author or config.get("vault_author") or config.get("author") or "anonymous"

    if args.repo:
        parts = args.repo.split("/")
        if len(parts) != 2:
            print("ERROR: --repo must be owner/repo, e.g. --repo sudhanshu/knowledge-base")
            sys.exit(1)
        owner, repo = parts
        path, ref   = args.path, args.branch
        url_type    = "folder" if not os.path.splitext(path)[1] else "file"
    elif args.url:
        try:
            p = parse_github_url(args.url)
        except ValueError as e:
            print(f"ERROR: {e}")
            sys.exit(1)
        owner, repo, ref, path, url_type = p["owner"], p["repo"], p["ref"], p["path"], p["url_type"]
    else:
        parser.print_help()
        sys.exit(0)

    print(f"\n{'='*60}")
    print(f"  KOS GitHub Importer")
    print(f"{'='*60}")
    print(f"  Repo   : {owner}/{repo}")
    print(f"  Path   : /{path or '(root)'}")
    print(f"  Branch : {ref}")
    print(f"  Author : {author}")
    print(f"  Mode   : {'DRY RUN — no files written' if args.dry_run else 'IMPORT'}")
    print(f"  Note   : Files are NOT downloaded. Frames contain links only.")
    print(f"{'='*60}\n")

    # Collect files
    if url_type == "file":
        api_path = f"/repos/{owner}/{repo}/contents/{path}?ref={ref}"
        files = [github_api_get(api_path, token)]
    else:
        print(f"  Scanning: /{path or '(root)'}...")
        files = get_files(owner, repo, path, ref, token)

    supported  = set(EXTENSION_MAP.keys())
    skip_exts  = {e.lower() for e in args.skip_ext}
    importable = [
        f for f in files
        if os.path.splitext(f["name"])[1].lower() in supported
        and os.path.splitext(f["name"])[1].lower() not in skip_exts
    ]
    skipped_types = len(files) - len(importable)

    print(f"  Found {len(files)} file(s) — {len(importable)} importable, "
          f"{skipped_types} skipped (unsupported type)\n")

    if not importable:
        print("  No importable files found.")
        sys.exit(0)

    results = []
    for i, fi in enumerate(importable, 1):
        _, fmt, icon = EXTENSION_MAP.get(os.path.splitext(fi["name"])[1].lower(),
                                          ("", "other", "📄"))
        print(f"  [{i:>3}/{len(importable)}] {icon}  {fi.get('path', fi['name'])}")
        result = import_file(fi, owner, repo, ref, author,
                             dry_run=args.dry_run, output_dir=args.output)
        results.append(result)

        icons = {"created": "✅", "dry-run": "👁 ", "skipped (already exists)": "⏭ "}
        print(f"              {icons.get(result['status'], '⚠️')} {result['status']}")
        print(f"              KF-ID:  {result['kf_id']}")
        if not args.dry_run and result["status"] == "created":
            rel = os.path.relpath(result["path"], VAULT_ROOT)
            print(f"              Saved:  {rel}")
        print()

    # Summary
    created   = sum(1 for r in results if r["status"] == "created")
    skipped_d = sum(1 for r in results if "skipped" in r["status"])
    previewed = sum(1 for r in results if r["status"] == "dry-run")

    print(f"{'='*60}")
    print(f"  Import complete")
    print(f"  Frames created  : {created}")
    if skipped_d:
        print(f"  Already existed : {skipped_d}")
    if previewed:
        print(f"  Previewed       : {previewed} (--dry-run, no files written)")
    print(f"{'='*60}")

    if created > 0:
        print(f"""
  Next steps:
  1. Open Obsidian — frames are in frames/{{domain}}/
  2. Click the GitHub links in each frame to read the source
  3. Fill in Summary, Key Points, and Analysis in plain text
  4. Run: python .kos/scripts/publish-frame.py <frame-path>
     to publish and lock the frame when your notes are complete
""")

    if args.dry_run:
        print("  💡 Remove --dry-run to create the frames.\n")


if __name__ == "__main__":
    main()
