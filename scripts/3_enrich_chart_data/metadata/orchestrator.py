"""
Metadata Orchestrator - Three-Layer Fallback Coordination
============================================================================
Coordinates metadata retrieval across API, yt-dlp, and Selenium layers.

Features
--------
- YouTube Data API v3 layer when an API key is provided.
- yt-dlp layer with player-client rotation as the second fallback.
- Selenium headless browser layer as the last-resort fallback.
- In-memory cache keyed by YouTube video ID, including failure caching.
- Aggregates per-layer errors for diagnostics when all layers fail.
- Rejects non-YouTube and malformed URLs before any extractor runs.
- Sanitizes layer errors before caching, persisting, or logging them.

Dependencies
------------
- Internal: `config`, `metadata.schema`, `metadata.cache`,
  `metadata.extractors`, `metadata.redaction`.
- External: `typing` (stdlib).
- Downstream: `metadata.__init__`, package root, `pipeline.phases.enrich`.

Requirements
------------
- Python 3.10+

Notes
-----
- Layer 1 requires `api_key`; without it the chain starts at Layer 2.
- All layers are imported lazily at module level through extractors; optional
  external packages are imported inside extractor functions.
- Failures are cached for the run to avoid retrying known-bad URLs across
  charts.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Optional

from ..config import IN_GITHUB_ACTIONS, logger
from ..utils import normalize_youtube_url
from .redaction import sanitize_error
from .schema import empty_metadata, is_valid_result
from .cache import extract_video_id, get_cached, set_cached

from .extractors import (
    fetch_metadata_via_api,
    fetch_metadata_via_ytdlp,
    fetch_metadata_via_selenium,
)


# ============================================================================
# METADATA RETRIEVAL
# ============================================================================
def fetch_video_metadata(
    url: str,
    artists_csv: str = "",
    api_key: Optional[str] = None,
) -> dict:
    """
    Retrieve video metadata using the three-layer fallback strategy.

    Layers
    ------
    Layer 1: YouTube Data API v3 (requires `api_key`)
        Full metadata: duration, likes, comments, language, date, restrictions.
    Layer 2: yt-dlp with player-client rotation
        Tries android, ios, android_web, then web clients in order.
    Layer 3: Selenium headless browser
        Partial metadata: duration, channel type, date, video type flags.

    Results are cached by YouTube video ID; repeated appearances of a video in
    multiple charts reuse the first result for the rest of the pipeline run.

    Parameters
    ----------
    url : str
        Full YouTube video URL; may be empty or invalid.
    artists_csv : str, optional
        Raw `Artist Names` string for collaboration detection.
    api_key : str, optional
        YouTube Data API v3 key; when absent, Layer 1 is skipped.

    Returns
    -------
    dict
        Populated metadata dict; `error` is non-empty if all layers fail.
    """
    # ========================================================================
    # INPUT VALIDATION
    # ========================================================================
    if not url or not isinstance(url, str) or not url.strip():
        metadata = empty_metadata()
        metadata["error"] = "Invalid input: URL is empty, None, or not a string"
        if IN_GITHUB_ACTIONS:
            logger.warning("⚠️  Metadata error: invalid URL input")
        return metadata

    safe_url = normalize_youtube_url(url)
    if safe_url is None:
        metadata = empty_metadata()
        metadata["error"] = "Invalid input: URL is not an allowed YouTube URL"
        if IN_GITHUB_ACTIONS:
            logger.warning("⚠️  Metadata error: rejected non-YouTube URL")
        return metadata

    # ========================================================================
    # CACHE LOOKUP
    # ========================================================================
    video_id = extract_video_id(safe_url)
    if not video_id:
        metadata = empty_metadata()
        metadata["error"] = "Invalid input: could not extract a valid YouTube video ID"
        if IN_GITHUB_ACTIONS:
            logger.warning("⚠️  Metadata error: invalid YouTube video ID")
        return metadata

    cached = get_cached(video_id)
    if cached is not None:
        return cached

    # ========================================================================
    # FALLBACK CHAIN
    # ========================================================================
    metadata = empty_metadata()
    errors = []

    # LAYER 1: YouTube Data API v3
    if api_key:
        try:
            api_metadata = fetch_metadata_via_api(safe_url, artists_csv, api_key)
            if is_valid_result(api_metadata):
                set_cached(video_id, api_metadata)
                return api_metadata
            errors.append(sanitize_error(
                api_metadata.get("error", "API returned incomplete data"),
                (api_key,),
            ))
        except Exception as e:
            errors.append(f"API layer exception: {sanitize_error(e, (api_key,))}")

    # LAYER 2: yt-dlp
    try:
        ytdlp_metadata = fetch_metadata_via_ytdlp(safe_url, artists_csv)
        if is_valid_result(ytdlp_metadata):
            metadata.update(ytdlp_metadata)
            set_cached(video_id, metadata)
            return metadata
        errors.append(sanitize_error(
            ytdlp_metadata.get("error", "yt-dlp returned no data (empty dict)"),
            (api_key,) if api_key else (),
        ))
    except Exception as e:
        errors.append(
            f"yt-dlp layer exception: {sanitize_error(e, (api_key,) if api_key else ())}"
        )

    # LAYER 3: Selenium
    try:
        sel_metadata = fetch_metadata_via_selenium(safe_url, artists_csv)
        if is_valid_result(sel_metadata):
            metadata.update(sel_metadata)
            set_cached(video_id, metadata)
            return metadata
        errors.append(sanitize_error(
            sel_metadata.get("error", "Selenium returned no data"),
            (api_key,) if api_key else (),
        ))
    except Exception as e:
        errors.append(
            f"Selenium layer exception: {sanitize_error(e, (api_key,) if api_key else ())}"
        )

    # ========================================================================
    # FAILURE AGGREGATION AND CACHING
    # ========================================================================
    if errors:
        metadata["error"] = sanitize_error(
            " | ".join(errors), (api_key,) if api_key else ()
        )
        if IN_GITHUB_ACTIONS:
            logger.warning(f"⚠️  Metadata error for {safe_url}: {metadata['error']}")

    # Cache failures to avoid retrying known-bad URLs in the same run.
    set_cached(video_id, metadata)
    return metadata
