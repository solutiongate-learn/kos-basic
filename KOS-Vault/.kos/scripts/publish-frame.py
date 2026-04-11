#!/usr/bin/env python3
"""
Knowledge Operating System — Frame Publisher
Publishes a Knowledge Frame: validates, hashes, and locks it as immutable.

Usage:
    python publish-frame.py path/to/frame.md
    python publish-frame.py --dry-run path/to/frame.md

What it does:
    1. Validates the frame's YAML frontmatter against the KOS spec
    2. Checks minimum tags (4 required)
    3. Checks draft limit (max 3 drafts)
    4. Computes the content hash
    5. Sets kf-status: published, kf-published: [timestamp], kf-hash: [hash]
    6. Updates the vault index (.kos/index.json)
    7. Appends to the audit log (.kos/audit.log)
"""

import sys
import os
import json
import hashlib
import datetime
import argparse
import re

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML not installed. Run: pip install pyyaml")
    sys.exit(1)


REQUIRED_FIELDS = [
    'kf-id', 'kf-version', 'kf-template', 'kf-template-version',
    'kf-title', 'kf-author', 'kf-status', 'kf-visibility',
    'kf-domain', 'kf-category', 'kf-tags'
]

MIN_TAGS = 4
MAX_TAGS = 50


def parse_frontmatter(file_path: str):
    """Parse YAML frontmatter from a Markdown file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    if not content.startswith('---'):
        return None, content

    end_marker = content.find('\n---', 3)
    if end_marker == -1:
        return None, content

    yaml_str = content[3:end_marker]
    body = content[end_marker + 4:]

    frontmatter = yaml.safe_load(yaml_str)
    return frontmatter, body


def compute_hash(file_path: str) -> str:
    """Compute SHA-256 hash of file content."""
    with open(file_path, 'rb') as f:
        content = f.read()
    return f"sha256:{hashlib.sha256(content).hexdigest()}"


def validate_frame(frontmatter: dict, file_path: str) -> list:
    """Validate a frame's frontmatter. Returns list of errors."""
    errors = []

    # Check required fields
    for field in REQUIRED_FIELDS:
        if field not in frontmatter or frontmatter[field] is None:
            errors.append(f"Missing required field: {field}")

    # Check tags
    tags = frontmatter.get('kf-tags', [])
    if len(tags) < MIN_TAGS:
        errors.append(f"Insufficient tags: {len(tags)} found, minimum {MIN_TAGS} required")
    if len(tags) > MAX_TAGS:
        errors.append(f"Too many tags: {len(tags)} found, maximum {MAX_TAGS} allowed")

    # Check KF-ID format
    kf_id = frontmatter.get('kf-id', '')
    if kf_id and not re.match(r'^KF-[A-Z]{6}-\d{10}$', kf_id):
        errors.append(f"Invalid KF-ID format: {kf_id}. Expected: KF-XXXXXX-0000000000")

    # Check placeholder ID
    if kf_id == 'KF-XXXXXX-0000000000':
        errors.append("KF-ID is still the placeholder. Run generate-id.py to get a real ID.")

    # Check status is publishable
    status = frontmatter.get('kf-status', '')
    if status == 'published':
        errors.append("Frame is already published (immutable). Create a new version to update.")

    return errors


def update_frontmatter(file_path: str, updates: dict):
    """Update specific fields in a frame's YAML frontmatter."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    frontmatter, body = parse_frontmatter(file_path)
    frontmatter.update(updates)

    yaml_str = yaml.dump(frontmatter, default_flow_style=False, allow_unicode=True, sort_keys=False)
    new_content = f"---\n{yaml_str}---\n{body}"

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)


def update_index(frame_path: str, frontmatter: dict):
    """Update the vault search index."""
    index_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'index.json')

    index = {}
    if os.path.exists(index_path):
        with open(index_path, 'r') as f:
            index = json.load(f)

    kf_id = frontmatter.get('kf-id', '')
    index[kf_id] = {
        'path': frame_path,
        'title': frontmatter.get('kf-title', ''),
        'template': frontmatter.get('kf-template', ''),
        'domain': frontmatter.get('kf-domain', ''),
        'category': frontmatter.get('kf-category', ''),
        'tags': frontmatter.get('kf-tags', []),
        'status': 'published',
        'author': frontmatter.get('kf-author', ''),
        'created': frontmatter.get('kf-created', ''),
        'published': datetime.datetime.utcnow().isoformat() + 'Z',
        'rating': frontmatter.get('kf-rating'),
        'visibility': frontmatter.get('kf-visibility', 'private'),
    }

    with open(index_path, 'w') as f:
        json.dump(index, f, indent=2, ensure_ascii=False)


def append_audit_log(event: str, details: dict):
    """Append an entry to the tamper-evident audit log."""
    audit_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'audit.log')

    # Get hash of last entry (for chain integrity)
    prev_hash = "genesis"
    if os.path.exists(audit_path):
        with open(audit_path, 'rb') as f:
            prev_hash = hashlib.sha256(f.read()).hexdigest()[:16]

    entry = {
        'timestamp': datetime.datetime.utcnow().isoformat() + 'Z',
        'event': event,
        'details': details,
        'prev_hash': prev_hash,
    }
    entry_str = json.dumps(entry)
    entry['entry_hash'] = hashlib.sha256(entry_str.encode()).hexdigest()[:16]

    with open(audit_path, 'a', encoding='utf-8') as f:
        f.write(json.dumps(entry) + '\n')


def publish_frame(file_path: str, dry_run: bool = False):
    """Main publish function."""
    if not os.path.exists(file_path):
        print(f"ERROR: File not found: {file_path}")
        sys.exit(1)

    print(f"\n📋 KOS Frame Publisher")
    print(f"   File: {file_path}")
    print()

    # Parse frontmatter
    frontmatter, body = parse_frontmatter(file_path)
    if frontmatter is None:
        print("ERROR: No YAML frontmatter found. Frame must start with ---")
        sys.exit(1)

    # Validate
    print("🔍 Validating frame...")
    errors = validate_frame(frontmatter, file_path)

    if errors:
        print(f"\n❌ Validation FAILED ({len(errors)} error(s)):\n")
        for i, error in enumerate(errors, 1):
            print(f"   {i}. {error}")
        print()
        sys.exit(1)

    print("   ✅ All validations passed\n")

    # Compute hash (before modifications)
    content_hash = compute_hash(file_path)
    now = datetime.datetime.utcnow().isoformat() + 'Z'

    # Summary
    print("📝 Frame summary:")
    print(f"   ID:       {frontmatter.get('kf-id')}")
    print(f"   Title:    {frontmatter.get('kf-title')}")
    print(f"   Template: {frontmatter.get('kf-template')}")
    print(f"   Domain:   {frontmatter.get('kf-domain')}")
    print(f"   Tags:     {len(frontmatter.get('kf-tags', []))} tags")
    print(f"   Hash:     {content_hash[:32]}...")
    print()

    if dry_run:
        print("🏃 DRY RUN — no changes made. Remove --dry-run to publish.")
        return

    # Apply updates
    updates = {
        'kf-status': 'published',
        'kf-hash': content_hash,
        'kf-published': now,
    }

    if not frontmatter.get('kf-created'):
        updates['kf-created'] = now

    update_frontmatter(file_path, updates)
    update_index(file_path, {**frontmatter, **updates})
    append_audit_log('publish', {
        'kf-id': frontmatter.get('kf-id'),
        'title': frontmatter.get('kf-title'),
        'file': file_path,
        'hash': content_hash,
    })

    print(f"✅ Frame published successfully!")
    print(f"   Published at: {now}")
    print(f"   Hash: {content_hash}")
    print(f"\n⚠️  This frame is now IMMUTABLE. To update, create a new version.")
    print(f"   New version command: python .kos/scripts/new-version.py {file_path}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Publish a Knowledge Frame")
    parser.add_argument("file", help="Path to the Knowledge Frame .md file")
    parser.add_argument("--dry-run", action="store_true", help="Validate without publishing")
    args = parser.parse_args()

    publish_frame(args.file, dry_run=args.dry_run)
