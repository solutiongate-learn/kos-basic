#!/usr/bin/env python3
"""
Knowledge Operating System — KF-ID Generator
Generates a unique, hash-based Knowledge Frame ID.

Usage:
    python generate-id.py
    python generate-id.py --title "My Frame Title" --author "username"

Output:
    KF-ABC3X2-4567890123

Algorithm:
    1. Combine: title + author + current UTC timestamp
    2. Compute SHA-256 hash
    3. Extract 6 alpha characters from hash (uppercase)
    4. Extract 10 numeric characters from hash
    5. Format: KF-[6ALPHA][10DIGIT]
"""

import hashlib
import argparse
import datetime
import re
import string
import random


def generate_kf_id(title: str = None, author: str = None) -> str:
    """
    Generate a KF-ID from title, author, and current timestamp.
    If title/author are not provided, uses random entropy.
    """
    timestamp = datetime.datetime.utcnow().isoformat()

    # Build the source string for hashing
    source = f"{title or 'untitled'}|{author or 'anonymous'}|{timestamp}"

    # Compute SHA-256 hash
    hash_bytes = hashlib.sha256(source.encode('utf-8')).hexdigest()

    # Extract alpha characters (first 6 uppercase alpha from hash)
    alpha_chars = re.sub(r'[^a-fA-F]', '', hash_bytes)  # hex only has a-f
    # Expand to include more alpha variety by using additional hash bytes
    extended_hash = hashlib.sha256((source + "alpha").encode()).hexdigest()
    all_alpha = re.sub(r'[^a-zA-Z]', '', (hash_bytes + extended_hash).upper())
    kf_alpha = all_alpha[:6]

    # Extract numeric characters (10 digits from hash)
    numeric_chars = re.sub(r'[^0-9]', '', hash_bytes)
    # Pad if needed
    while len(numeric_chars) < 10:
        numeric_chars += re.sub(r'[^0-9]', '', hashlib.sha256(numeric_chars.encode()).hexdigest())
    kf_numeric = numeric_chars[:10]

    return f"KF-{kf_alpha}-{kf_numeric}"


def generate_content_hash(file_path: str) -> str:
    """
    Compute a SHA-256 hash of a Knowledge Frame's content.
    Used for integrity verification and immutability enforcement.
    """
    with open(file_path, 'rb') as f:
        content = f.read()
    return f"sha256:{hashlib.sha256(content).hexdigest()}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Generate a unique KF-ID for a Knowledge Frame"
    )
    parser.add_argument("--title", "-t", help="Frame title (improves ID uniqueness)")
    parser.add_argument("--author", "-a", help="Author username")
    parser.add_argument("--count", "-n", type=int, default=1, help="Generate N IDs")
    parser.add_argument("--hash-file", "-f", help="Compute content hash for this file")

    args = parser.parse_args()

    if args.hash_file:
        print(generate_content_hash(args.hash_file))
    else:
        for _ in range(args.count):
            kf_id = generate_kf_id(args.title, args.author)
            print(kf_id)
