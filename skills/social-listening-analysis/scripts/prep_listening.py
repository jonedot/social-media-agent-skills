#!/usr/bin/env python3
"""
Deterministic pre-processor for social-listening-analysis (Level 2 / optional).

Handles:
- Flexible CSV header aliasing (post_id, text, timestamp, platform, source_type, author_hash/username, etc.)
- Per-run salted SHA-256 pseudonymization (raw handles are NEVER written to the LLM CSV)
- Composite-key deduplication on (author_hash, text_clean, post_id)
- emoji_only pre-guard BEFORE language routing
- Noise / non-organic segregation (giveaways, tag-a-friend chains, promo/reseller links)
- JSON QA summary for Section 3 of templates/report-brief.md

Optional opt-out: Users who prefer not to use Python can run webchat-only hygiene
(or spreadsheet deduping) and log `prep_script: skipped (manual/LLM hygiene)` in Section 3.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import secrets
import sys
import unicodedata
from pathlib import Path
from typing import Any

# Flexible column aliases so exports from IG/TikTok/Sheets map cleanly
COLUMN_ALIASES: dict[str, list[str]] = {
    "post_id": ["post_id", "post_shortcode", "shortcode", "thread_id", "post_url", "content_id"],
    "text": ["text", "comment", "comment_text", "body", "message", "caption"],
    "timestamp": ["timestamp", "created_at", "date", "time", "published_at"],
    "platform": ["platform", "channel", "source", "network"],
    "source_type": ["source_type", "type", "origin", "mention_type"],
    "author": ["author_hash", "author_handle", "username", "user", "handle", "author"],
    "existing_sentiment": ["existing_sentiment", "sentiment", "label", "vendor_sentiment"],
    "shares": ["shares", "share_count", "reposts"],
    "saves": ["saves", "save_count", "bookmarks"],
    "views": ["views", "view_count", "impressions", "plays"],
}

EMOJI_CHAR_RE = re.compile(
    "["
    "\U0001F300-\U0001FAFF"  # Misc symbols, pictographs, emoticons, transport, extended-A
    "\U00002600-\U000027BF"  # Misc symbols & dingbats
    "\U0001F1E6-\U0001F1FF"  # Regional indicators / flags
    "]"
)
VARIATION_SELECTOR_RE = re.compile(r"[\uFE00-\uFE0F\u200D]")
WHITESPACE_RE = re.compile(r"\s+")
URL_RE = re.compile(r"https?://\S+|www\.\S+", re.IGNORECASE)
MENTION_RE = re.compile(r"@[\w.]+")

NOISE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "giveaway",
        re.compile(
            r"\b(giveaway|ga\b|ikutan|mau dong|done min|cek dm|syarat ga|quiz)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "promo_reseller",
        re.compile(
            r"\b(cek keranjang|open reseller|jastip|diskon|kode promo|wa 08|linktr\.ee|shopee\.co\.id|tokopedia\.com)\b",
            re.IGNORECASE,
        ),
    ),
]


def resolve_columns(fieldnames: list[str] | None) -> dict[str, str | None]:
    if not fieldnames:
        return {k: None for k in COLUMN_ALIASES}
    lower_map = {name.strip().lower(): name for name in fieldnames}
    resolved: dict[str, str | None] = {}
    for canonical, aliases in COLUMN_ALIASES.items():
        match = None
        for alias in aliases:
            if alias in lower_map:
                match = lower_map[alias]
                break
        resolved[canonical] = match
    return resolved


def clean_text(raw: str) -> str:
    text = unicodedata.normalize("NFKC", raw or "")
    text = VARIATION_SELECTOR_RE.sub("", text)
    text = WHITESPACE_RE.sub(" ", text).strip()
    return text


def is_emoji_only(text: str) -> bool:
    stripped = text.strip()
    if not stripped:
        return False
    without_emoji = EMOJI_CHAR_RE.sub("", stripped)
    without_emoji = re.sub(r"[\s\W_]+", "", without_emoji, flags=re.UNICODE)
    return len(without_emoji) == 0 and bool(EMOJI_CHAR_RE.search(stripped))


def classify_noise(text: str, mentions_count: int) -> str | None:
    if mentions_count >= 3:
        return "tag_a_friend_chain"
    for label, pattern in NOISE_PATTERNS:
        if pattern.search(text):
            return label
    return None


def hash_author(raw_author: str, salt: str, index: int) -> str:
    value = (raw_author or "").strip()
    if not value:
        return f"anon_{index:05d}"
    if value.lower().startswith(("usr_", "user_", "anon_")):
        return value
    digest = hashlib.sha256(f"{salt}:{value.lower()}".encode("utf-8")).hexdigest()[:12]
    return f"usr_{digest}"


def detect_language_stub(text: str, emoji_only: bool) -> str:
    if emoji_only:
        return "emoji_only"
    # Lightweight heuristic fallback; use `lingua` in Lane B transformer pipelines.
    lower = text.lower()
    id_markers = (
        "yang", "banget", "gak", "nggak", "aja", "nih", "sih", "dong",
        "min", "parah", "beli", "mahal", "murah", "enak", "rusak", "nunggu",
    )
    if any(re.search(rf"\b{re.escape(tok)}\b", lower) for tok in id_markers):
        return "id"
    if re.search(r"\b(the|and|is|are|for|with|this|that|worth|price)\b", lower):
        return "en"
    return "unknown"


def safe_int(val: str | None) -> int | None:
    if val is None:
        return None
    cleaned = re.sub(r"[^\d-]", "", val.strip())
    if not cleaned:
        return None
    try:
        return int(cleaned)
    except ValueError:
        return None


def run_prep(
    input_path: Path,
    output_csv: Path,
    summary_json: Path,
    salt: str,
    drop_noise: bool,
    keep_text_links: bool,
) -> dict[str, Any]:
    with input_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        cols = resolve_columns(reader.fieldnames)
        if not cols["text"]:
            raise ValueError("Input CSV must contain a text/comment column.")

        seen_keys: set[tuple[str, str, str]] = set()
        rows_out: list[dict[str, Any]] = []

        raw_rows = 0
        duplicate_rows = 0
        emoji_only_rows = 0
        noise_counts: dict[str, int] = {}
        platform_counts: dict[str, int] = {}
        lang_counts: dict[str, int] = {}

        for idx, row in enumerate(reader, start=1):
            raw_rows += 1
            raw_text = row.get(cols["text"] or "", "") or ""
            text_clean = clean_text(raw_text)
            if not text_clean:
                continue

            post_id = (row.get(cols["post_id"] or "", "") or "unknown_post").strip()
            timestamp = (row.get(cols["timestamp"] or "", "") or "").strip()
            platform = (row.get(cols["platform"] or "", "") or "unknown").strip().lower()
            source_type = (row.get(cols["source_type"] or "", "") or "unknown").strip().lower()
            raw_author = row.get(cols["author"] or "", "") or ""
            author_hash = hash_author(raw_author, salt=salt, index=idx)

            dedupe_key = (author_hash, text_clean.lower(), post_id.lower())
            if dedupe_key in seen_keys:
                duplicate_rows += 1
                continue
            seen_keys.add(dedupe_key)

            mentions_count = len(MENTION_RE.findall(text_clean))
            emoji_flag = is_emoji_only(text_clean)
            if emoji_flag:
                emoji_only_rows += 1

            noise_reason = classify_noise(text_clean, mentions_count)
            if noise_reason:
                noise_counts[noise_reason] = noise_counts.get(noise_reason, 0) + 1