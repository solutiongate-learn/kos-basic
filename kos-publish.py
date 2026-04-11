#!/usr/bin/env python3
"""
KOS Publisher: Compute SHA-256 hash for Knowledge Frames.
Canonicalizes YAML frontmatter, computes kf-hash, updates frame metadata.
"""

import hashlib
import sys
import re
from pathlib import Path
from typing import Dict, Tuple

def canonicalize_yaml(yaml_str: str) -> str:
    """
    Canonicalize YAML frontmatter for deterministic hashing.

    Rules:
    - Sort keys alphabetically
    - Remove trailing whitespace
    - Normalize line endings to \n
    - Preserve order for kf-* fields (show first)
    """
    lines = yaml_str.strip().split('\n')
    kf_lines = []
    other_lines = []

    for line in lines:
        if line.startswith('kf-'):
            kf_lines.append(line)
        else:
            other_lines.append(line)

    # Sort non-kf lines alphabetically
    other_lines.sort()
    canonical = '\n'.join(kf_lines + other_lines)
    return canonical

def extract_frontmatter(content: str) -> Tuple[str, str]:
    """Extract YAML frontmatter and content from Markdown file."""
    match = re.match(r'^---\n(.*?)\n---\n(.*)', content, re.DOTALL)
    if match:
        return match.group(1), match.group(2)
    return '', content

def compute_kf_hash(yaml_str: str, content: str) -> str:
    """
    Compute SHA-256 hash of canonical YAML + content.

    Hash input:
    1. Canonical YAML (sorted, trimmed)
    2. Content (as-is)
    """
    canonical_yaml = canonicalize_yaml(yaml_str)
    hashable = canonical_yaml + '\n' + content
    return hashlib.sha256(hashable.encode()).hexdigest()

def process_frame(filepath: Path) -> bool:
    """Process a single Knowledge Frame file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        yaml, body = extract_frontmatter(content)
        if not yaml:
            print(f"⏭️  Skip {filepath.name} (no frontmatter)")
            return False

        kf_hash = compute_kf_hash(yaml, body)

        # Update frontmatter with new kf-hash
        yaml_lines = yaml.split('\n')
        new_yaml_lines = []
        hash_updated = False

        for line in yaml_lines:
            if line.startswith('kf-hash:'):
                new_yaml_lines.append(f'kf-hash: {kf_hash}')
                hash_updated = True
            else:
                new_yaml_lines.append(line)

        if not hash_updated:
            new_yaml_lines.insert(0, f'kf-hash: {kf_hash}')

        new_content = '---\n' + '\n'.join(new_yaml_lines) + '\n---\n' + body

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)

        print(f"✅ {filepath.name}: {kf_hash[:8]}...")
        return True

    except Exception as e:
        print(f"❌ {filepath.name}: {e}")
        return False

def main():
    """Process all Knowledge Frames in vault."""
    if len(sys.argv) < 2:
        print("Usage: kos-publish.py <vault-path>")
        print("Example: kos-publish.py ./KOS-Vault/")
        sys.exit(1)

    vault_path = Path(sys.argv[1])
    if not vault_path.exists():
        print(f"❌ Path not found: {vault_path}")
        sys.exit(1)

    print(f"🔍 Processing Knowledge Frames in {vault_path}...\n")

    md_files = list(vault_path.rglob('*.md'))
    processed = sum(1 for f in md_files if process_frame(f))

    print(f"\n✨ Complete: {processed}/{len(md_files)} frames published")

if __name__ == '__main__':
    main()
