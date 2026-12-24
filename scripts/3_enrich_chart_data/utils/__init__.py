"""
Shared Utilities Package - Generic Helpers
============================================================================
Provides small, dependency-free helpers reused across the pipeline.

Features
--------
- SQLite identifier quoting for safe dynamic SQL interpolation.
- YouTube video ID extraction from common URL formats.
- Strict allowlist validation and canonicalization of YouTube URLs.

Dependencies
------------
- Internal: None.
- External: `re`, `urllib.parse` (stdlib).
- Downstream: storage and metadata layers that need URL or SQL helpers.

Requirements
------------
- Python 3.10+

Notes
-----
- Helpers here must stay free of project-specific imports to avoid cycles.
- `extract_video_id` mirrors the URL formats accepted by the metadata cache.
- `normalize_youtube_url` only accepts http/https URLs on allowlisted YouTube
  hosts and returns a canonical `https://www.youtube.com/watch?v=<id>` URL.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re
from urllib.parse import parse_qs, urlsplit


# ============================================================================
# SQL IDENTIFIER HELPERS
# ============================================================================
def quote_identifier(identifier: str) -> str:
    """Quote a SQLite identifier for safe interpolation into SQL."""
    return '"' + identifier.replace('"', '""') + '"'


# ============================================================================
# YOUTUBE URL HELPERS
# ============================================================================
_VIDEO_ID_PATTERN = re.compile(r"^[0-9A-Za-z_-]{11}$")
_YOUTUBE_HOSTS = frozenset({
    "youtube.com",
    "www.youtube.com",
    "m.youtube.com",
    "music.youtube.com",
    "youtu.be",
    "www.youtu.be",
})
_YOUTUBE_PATH_PREFIXES = frozenset({"shorts", "embed", "live", "v"})


def extract_video_id(url: str) -> str | None:
    """Extract the 11-character YouTube video ID from a URL."""
    if not url:
        return None
    match = re.search(r"(?:v=|\/)([0-9A-Za-z_-]{11})(?:[^\w-]|$)", url)
    return match.group(1) if match else None


def normalize_youtube_url(url: str) -> str | None:
    """Validate a YouTube URL and return its canonical watch URL, or None."""
    if not isinstance(url, str):
        return None
    raw = url.strip()
    if not raw:
        return None
    try:
        parts = urlsplit(raw)
        port = parts.port
    except ValueError:
        return None
    if parts.scheme.lower() not in {"http", "https"}:
        return None
    if parts.username is not None or parts.password is not None:
        return None
    if port is not None:
        return None
    host = (parts.hostname or "").lower().rstrip(".")
    if host not in _YOUTUBE_HOSTS:
        return None

    segments = [segment for segment in parts.path.split("/") if segment]
    video_id = None
    if host in {"youtu.be", "www.youtu.be"}:
        if len(segments) == 1 and _VIDEO_ID_PATTERN.fullmatch(segments[0]):
            video_id = segments[0]
    elif segments == ["watch"]:
        values = parse_qs(parts.query).get("v", [])
        if len(values) == 1 and _VIDEO_ID_PATTERN.fullmatch(values[0]):
            video_id = values[0]
    elif (
        len(segments) == 2
        and segments[0] in _YOUTUBE_PATH_PREFIXES
        and _VIDEO_ID_PATTERN.fullmatch(segments[1])
    ):
        video_id = segments[1]
    if video_id is None:
        return None
    return f"https://www.youtube.com/watch?v={video_id}"


# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    "quote_identifier",
    "extract_video_id",
    "normalize_youtube_url",
]
