#!/usr/bin/env python3
"""
Knowledge Operating System — Search Engine (v0.1)
Local, fast, ranked search across your vault.

Usage:
    python search.py "machine learning"
    python search.py --tag "#technology#AI"
    python search.py --domain technology --rating-min 7
    python search.py --template research-note --sort rating
    python search.py --full-text "blockchain knowledge management"

Search ranking (configurable in .kos/config.yaml):
    30% — Rating (higher-rated frames score higher)
    30% — Tag match (exact tag matches)
    20% — Recency (newer frames score higher)
    20% — Keyword frequency in content
"""

import os
import sys
import json
import re
import argparse
import datetime
from pathlib import Path

# ── Config ──────────────────────────────────────────────
VAULT_ROOT = Path(__file__).parent.parent.parent
INDEX_FILE = VAULT_ROOT / ".kos" / "index.json"

# Ranking weights
WEIGHTS = {
    'rating': 0.30,
    'tag_match': 0.30,
    'recency': 0.20,
    'keyword': 0.20,
}


def load_index():
    """Load the vault search index."""
    if not INDEX_FILE.exists():
        print("⚠️  Search index not found. Run: python .kos/scripts/build-index.py")
        return {}
    with open(INDEX_FILE, 'r') as f:
        return json.load(f)


def score_frame(frame: dict, query: str = None, tags: list = None) -> float:
    """
    Compute a relevance score for a frame.
    Returns a float 0.0–1.0
    """
    score = 0.0

    # ── Rating score (0.30 weight) ──────────────────────
    rating = frame.get('rating') or 0
    rating_score = (rating / 10.0) * WEIGHTS['rating']
    score += rating_score

    # ── Tag match score (0.30 weight) ───────────────────
    if tags:
        frame_tags = [t.lower() for t in frame.get('tags', [])]
        matches = sum(1 for t in tags if any(t.lower() in ft for ft in frame_tags))
        tag_score = (matches / len(tags)) * WEIGHTS['tag_match']
        score += tag_score
    elif query:
        # Check if query words appear in tags
        frame_tags_str = ' '.join(frame.get('tags', [])).lower()
        query_words = query.lower().split()
        tag_hits = sum(1 for w in query_words if w in frame_tags_str)
        tag_score = (tag_hits / max(len(query_words), 1)) * WEIGHTS['tag_match']
        score += tag_score

    # ── Recency score (0.20 weight) ─────────────────────
    published = frame.get('published') or frame.get('created') or ''
    if published:
        try:
            pub_date = datetime.datetime.fromisoformat(published.replace('Z', '+00:00'))
            age_days = (datetime.datetime.now(datetime.timezone.utc) - pub_date).days
            recency_score = max(0, 1 - (age_days / 365)) * WEIGHTS['recency']
            score += recency_score
        except:
            pass

    # ── Keyword score (0.20 weight) ─────────────────────
    if query:
        searchable = ' '.join([
            frame.get('title', ''),
            frame.get('domain', ''),
            frame.get('category', ''),
            ' '.join(frame.get('tags', [])),
        ]).lower()

        query_words = query.lower().split()
        keyword_hits = sum(1 for w in query_words if w in searchable)
        keyword_score = (keyword_hits / max(len(query_words), 1)) * WEIGHTS['keyword']
        score += keyword_score

    return round(score, 4)


def search(
    query: str = None,
    tags: list = None,
    domain: str = None,
    category: str = None,
    template: str = None,
    author: str = None,
    rating_min: int = None,
    rating_max: int = None,
    date_from: str = None,
    date_to: str = None,
    visibility: str = None,
    sort_by: str = "relevance",
    limit: int = 20,
) -> list:
    """
    Search the vault index with filters and ranking.

    Returns list of (score, frame_id, frame_data) tuples.
    """
    index = load_index()
    results = []

    for kf_id, frame in index.items():
        # ── Apply filters ────────────────────────────────

        # Domain filter
        if domain and frame.get('domain', '').lower() != domain.lower():
            continue

        # Category filter
        if category and frame.get('category', '').lower() != category.lower():
            continue

        # Template filter
        if template and frame.get('template', '').lower() != template.lower():
            continue

        # Author filter
        if author and frame.get('author', '').lower() != author.lower():
            continue

        # Rating filter
        rating = frame.get('rating') or 0
        if rating_min and rating < rating_min:
            continue
        if rating_max and rating > rating_max:
            continue

        # Visibility filter
        if visibility and frame.get('visibility', '').lower() != visibility.lower():
            continue

        # Date filter
        pub_date_str = frame.get('published', '') or frame.get('created', '') or ''
        if date_from and pub_date_str and pub_date_str < date_from:
            continue
        if date_to and pub_date_str and pub_date_str > date_to:
            continue

        # Tag filter
        if tags:
            frame_tags = [t.lower() for t in frame.get('tags', [])]
            has_tag = any(
                any(filter_tag.lower() in ft for ft in frame_tags)
                for filter_tag in tags
            )
            if not has_tag:
                continue

        # Keyword filter (basic — full-text search reads files)
        if query:
            title_domain_tags = ' '.join([
                frame.get('title', ''),
                frame.get('domain', ''),
                frame.get('category', ''),
                ' '.join(frame.get('tags', [])),
            ]).lower()

            query_words = query.lower().split()
            if not any(w in title_domain_tags for w in query_words):
                continue  # No match found

        # ── Compute relevance score ─────────────────────
        score = score_frame(frame, query=query, tags=tags)
        results.append((score, kf_id, frame))

    # ── Sort results ─────────────────────────────────────
    if sort_by == "rating":
        results.sort(key=lambda x: x[2].get('rating') or 0, reverse=True)
    elif sort_by == "date":
        results.sort(key=lambda x: x[2].get('published', '') or '', reverse=True)
    elif sort_by == "title":
        results.sort(key=lambda x: x[2].get('title', '').lower())
    else:  # relevance (default)
        results.sort(key=lambda x: x[0], reverse=True)

    return results[:limit]


def format_results(results: list, verbose: bool = False) -> str:
    """Format search results for terminal display."""
    if not results:
        return "No results found."

    lines = [f"\n📚 Found {len(results)} result(s):\n{'─' * 60}"]

    for rank, (score, kf_id, frame) in enumerate(results, 1):
        rating = frame.get('rating')
        rating_str = f"{'★' * int(rating)}{'☆' * (10 - int(rating))} ({rating}/10)" if rating else "Not rated"

        lines.append(f"\n  [{rank}] {frame.get('title', 'Untitled')}")
        lines.append(f"       ID: {kf_id}  |  Score: {score:.2f}  |  {rating_str}")
        lines.append(f"       Domain: {frame.get('domain')} / {frame.get('category')}")
        lines.append(f"       Template: {frame.get('template')}  |  Author: {frame.get('author')}")
        lines.append(f"       Tags: {', '.join(frame.get('tags', [])[:5])}")

        if verbose:
            lines.append(f"       Path: {frame.get('path')}")

    lines.append(f"\n{'─' * 60}")
    return '\n'.join(lines)


def show_top_tags(limit: int = 10):
    """Show top N tags by frequency across the vault."""
    index = load_index()
    tag_count = {}

    for frame in index.values():
        for tag in frame.get('tags', []):
            tag_count[tag] = tag_count.get(tag, 0) + 1

    sorted_tags = sorted(tag_count.items(), key=lambda x: x[1], reverse=True)
    print(f"\n🏷️  Top {limit} Tags:\n")
    for tag, count in sorted_tags[:limit]:
        bar = '█' * min(count, 20)
        print(f"  {tag:<40} {bar} {count}")
    print()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Search your KOS vault")
    parser.add_argument("query", nargs="?", help="Search query (keywords)")
    parser.add_argument("--tag", "-t", action="append", dest="tags", help="Filter by tag")
    parser.add_argument("--domain", "-d", help="Filter by domain")
    parser.add_argument("--category", "-c", help="Filter by category")
    parser.add_argument("--template", help="Filter by template type")
    parser.add_argument("--author", "-a", help="Filter by author")
    parser.add_argument("--rating-min", type=int, help="Minimum rating (1-10)")
    parser.add_argument("--rating-max", type=int, help="Maximum rating (1-10)")
    parser.add_argument("--date-from", help="Published after date (YYYY-MM-DD)")
    parser.add_argument("--date-to", help="Published before date (YYYY-MM-DD)")
    parser.add_argument("--sort", choices=["relevance", "rating", "date", "title"],
                        default="relevance", help="Sort order")
    parser.add_argument("--limit", "-n", type=int, default=20, help="Max results")
    parser.add_argument("--verbose", "-v", action="store_true", help="Show file paths")
    parser.add_argument("--top-tags", action="store_true", help="Show top tags instead of searching")

    args = parser.parse_args()

    if args.top_tags:
        show_top_tags()
    else:
        results = search(
            query=args.query,
            tags=args.tags,
            domain=args.domain,
            category=args.category,
            template=args.template,
            author=args.author,
            rating_min=args.rating_min,
            rating_max=args.rating_max,
            date_from=args.date_from,
            date_to=args.date_to,
            sort_by=args.sort,
            limit=args.limit,
        )
        print(format_results(results, verbose=args.verbose))
