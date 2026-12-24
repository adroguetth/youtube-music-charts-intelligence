"""
Detector - Video Metadata Classification Helpers
============================================================================
Pure heuristics that classify YouTube video attributes from text and API data.

Features
--------
- Video type detection: official, lyric, live, special version.
- Collaboration detection from title patterns and CSV delimiter counts.
- Channel type classification: VEVO, Topic, Label/Studio, Artist, User, General.
- Upload season derivation mapping publish dates to Q1-Q4.
- Region restriction detection from API `contentDetails`.

Dependencies
------------
- Internal: None.
- External: `re`, `datetime` (stdlib).
- Downstream: `metadata.extractors.api_extractor`, `ytdlp_extractor`,
  `selenium_extractor`, and `metadata.selenium`.

Requirements
------------
- Python 3.10+

Notes
-----
- All functions are deterministic and side-effect free: no I/O, network, or
  database access.
- Text inputs tolerate `None` and non-string values by coercing them before
  calling string methods.
- Video type detection scans title and description for official/live keywords,
  but only the title for lyric/special-version keywords to reduce false
  positives from descriptions.
- `artist_count` is capped at 10 to prevent outlier values from malformed CSV.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re
from datetime import datetime


# ============================================================================
# INPUT COERCION
# ============================================================================
def _as_text(value) -> str:
    """Coerce a possibly NULL or non-string value to text."""
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    return str(value)


# ============================================================================
# VIDEO TYPE DETECTION
# ============================================================================
def detect_video_type(title: str, description: str = "") -> dict:
    """
    Classify video type flags by scanning title and description keywords.

    Parameters
    ----------
    title : str
        YouTube video title.
    description : str, optional
        Video description text; improves accuracy when provided.

    Returns
    -------
    dict
        Boolean flags: `is_official_video`, `is_lyric_video`,
        `is_live_performance`, `is_special_version`.
    """
    title_lower = _as_text(title).lower()
    description_lower = _as_text(description).lower()
    full_text = f"{title_lower} {description_lower}"

    is_official = any(kw in full_text for kw in [
        "official", "video oficial", "official video",
        "official music video", "vídeo oficial",
    ])
    is_lyric = any(kw in title_lower for kw in [
        "lyric", "lyrics", "letra", "letras", "karaoke",
        "lyric video", "letra oficial",
    ]) or "lyric" in full_text

    is_live = any(kw in full_text for kw in [
        "live", "en vivo", "concert", "performance", "show",
        "live performance", "en concierto", "directo",
    ])
    is_special = any(kw in title_lower for kw in [
        "remix", "version", "edit", "mix", "bootleg", "rework",
        "sped up", "slowed", "reverb", "acoustic", "acústico",
        "piano version", "instrumental",
    ])

    return {
        "is_official_video": is_official,
        "is_lyric_video": is_lyric,
        "is_live_performance": is_live,
        "is_special_version": is_special,
    }


# ============================================================================
# COLLABORATION DETECTION
# ============================================================================
def detect_collaboration(title: str, artists_csv: str) -> dict:
    """
    Detect multi-artist collaborations from title patterns and CSV delimiters.

    Parameters
    ----------
    title : str
        YouTube video title.
    artists_csv : str
        Raw `Artist Names` string from the chart row.

    Returns
    -------
    dict
        `is_collaboration` (bool) and `artist_count` (int, capped at 10).
    """
    title_lower = _as_text(title).lower()
    artists_text = _as_text(artists_csv)
    collab_patterns = [
        r"\sft\.\s", r"\sfeat\.\s", r"\sfeaturing\s", r"\sft\s",
        r"\scon\s", r"\swith\s", r"\s&\s", r"\sx\s", r"\s×\s",
        r"\(feat\.", r"\(ft\.", r"\(with", r"\[feat\.", r"\[ft\.",
    ]
    is_collab = any(re.search(p, title_lower, re.IGNORECASE) for p in collab_patterns)

    if artists_text:
        artist_count = artists_text.count("&") + artists_text.count(",") + 1
    else:
        artist_count = 1
        if is_collab:
            # Fallback heuristic when the CSV artist field is missing.
            artist_count = 2 + title_lower.count(" & ") + title_lower.count(" x ")

    return {
        "is_collaboration": is_collab,
        "artist_count": min(artist_count, 10),
    }


# ============================================================================
# CHANNEL TYPE DETECTION
# ============================================================================
def detect_channel_type(channel_title: str) -> dict:
    """
    Classify the YouTube channel type from its display name.

    Categories: `VEVO`, `Topic`, `Label/Studio`, `Artist Channel`,
    `User Channel`, and `General` (or `unknown` for empty input).

    Parameters
    ----------
    channel_title : str
        Channel display name.

    Returns
    -------
    dict
        `channel_type` key with the resolved category string.
    """
    channel_text = _as_text(channel_title)
    if not channel_text:
        return {"channel_type": "unknown"}

    ch = channel_text.lower()

    if "vevo" in ch:
        return {"channel_type": "VEVO"}
    if "topic" in ch:
        return {"channel_type": "Topic"}
    if any(w in ch for w in [
        "records", "music", "label", "entertainment",
        "studios", "production", "presents", "network",
    ]):
        return {"channel_type": "Label/Studio"}
    if any(w in ch for w in [
        "official", "oficial", "artist", "band", "singer",
        "musician", "rapper", "dj", "producer",
    ]):
        return {"channel_type": "Artist Channel"}
    if any(w in ch for w in ["channel", "tv", "hd", "video", "videos"]):
        return {"channel_type": "User Channel"}

    # Structured names like "Artist - Topic" often include separators.
    if " - " in channel_text or " | " in channel_text:
        return {"channel_type": "Artist Channel"}

    return {"channel_type": "General"}


# ============================================================================
# UPLOAD SEASON DETECTION
# ============================================================================
def parse_upload_season(publish_date: str) -> dict:
    """
    Derive the calendar quarter from an ISO date string.

    Parameters
    ----------
    publish_date : str
        Date in `YYYY-MM-DD` format; only the first 10 characters are used.

    Returns
    -------
    dict
        `upload_season` key with value `Q1`-`Q4` or `unknown`.
    """
    date_text = _as_text(publish_date)
    if len(date_text) < 10:
        return {"upload_season": "unknown"}

    try:
        date = datetime.strptime(date_text[:10], "%Y-%m-%d")
        quarter = (date.month - 1) // 3 + 1
        return {"upload_season": f"Q{quarter}"}
    except Exception:
        return {"upload_season": "unknown"}


# ============================================================================
# REGION RESTRICTION DETECTION
# ============================================================================
def detect_region_restrictions(content_details: dict) -> dict:
    """
    Flag videos carrying regional restriction metadata.

    A video is restricted when `contentDetails.regionRestriction` includes a
    `blocked` or `allowed` region list, both of which indicate geo-gating.

    Parameters
    ----------
    content_details : dict
        `contentDetails` sub-object from the YouTube API response.

    Returns
    -------
    dict
        `region_restricted` (bool).
    """
    if not content_details:
        return {"region_restricted": False}

    region = content_details.get("regionRestriction", {})
    return {
        "region_restricted": bool(region.get("blocked") or region.get("allowed"))
    }
