"""
API Extractor - YouTube Data API v3 Layer
============================================================================
Layer 1 of the metadata fallback chain using the official YouTube Data API.

Features
--------
- Fetches duration, likes, comments, audio language, upload date, and region
  restrictions from `videos.list`.
- Classifies video type, channel type, and collaboration via `metadata.detector`.
- Parses ISO 8601 durations with `isodate`.
- Returns structured errors instead of raising on API failures.
- Redacts the API key and credential query parameters from errors.
- Bounds API network requests and pip installs with timeouts.

Dependencies
------------
- Internal: `config`, `metadata.detector`, `metadata.schema`,
  `metadata.redaction`, `utils`.
- External: `subprocess`, `sys` (stdlib), `isodate`, `googleapiclient`,
  `httplib2`.
- Downstream: `metadata.extractors.__init__`, `metadata.orchestrator`.

Requirements
------------
- Python 3.10+
- `google-api-python-client`, `isodate` (auto-installed when missing).

Notes
-----
- Requires a valid `YOUTUBE_API_KEY` passed by the orchestrator.
- Video ID extraction uses the shared `utils.extract_video_id` helper so IDs
  longer than 11 characters are rejected instead of truncated.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import subprocess
import sys

from ..detector import (
    detect_channel_type,
    detect_collaboration,
    detect_video_type,
    parse_upload_season,
)
from ..schema import empty_metadata
from ..redaction import sanitize_error
from ...config import NETWORK_TIMEOUT, PIP_INSTALL_TIMEOUT, logger
from ...utils import extract_video_id


# ============================================================================
# LAYER 1 EXTRACTOR
# ============================================================================
def fetch_metadata_via_api(url: str, artists_csv: str, api_key: str) -> dict:
    """
    Fetch video metadata using the YouTube Data API v3.

    Parameters
    ----------
    url : str
        Full YouTube video URL.
    artists_csv : str
        Raw `Artist Names` string for collaboration detection.
    api_key : str
        YouTube Data API v3 key.

    Returns
    -------
    dict
        Populated metadata dict; on failure `error` is non-empty and other
        fields remain at zero defaults.
    """
    # Ensure `isodate` is available for ISO 8601 duration parsing.
    try:
        import isodate
    except ImportError:
        logger.info("   📦 Installing isodate...")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "isodate"],
            timeout=PIP_INSTALL_TIMEOUT,
        )
        import isodate

    from googleapiclient.discovery import build

    metadata = empty_metadata()

    video_id = extract_video_id(url)
    if not video_id:
        metadata["error"] = "API: could not extract video_id from URL"
        return metadata

    try:
        build_kwargs = {"developerKey": api_key}
        try:
            import httplib2
            build_kwargs["http"] = httplib2.Http(timeout=NETWORK_TIMEOUT)
        except ImportError:
            # googleapiclient bundles httplib2 in production; fall back only
            # when a lightweight test stub omits it.
            pass
        youtube = build("youtube", "v3", **build_kwargs)
        response = youtube.videos().list(
            part="snippet,contentDetails,statistics",
            id=video_id,
        ).execute()

        if not response.get("items"):
            metadata["error"] = "API: video not found"
            return metadata

        video = response["items"][0]
        snippet = video.get("snippet", {})
        stats = video.get("statistics", {})
        content = video.get("contentDetails", {})

        # Parse ISO 8601 duration such as PT3M47S into total seconds.
        iso_dur = content.get("duration", "")
        if iso_dur:
            dur_s = int(isodate.parse_duration(iso_dur).total_seconds())
            metadata["Duration (s)"] = dur_s
            metadata["duration (m:s)"] = f"{dur_s // 60}:{dur_s % 60:02d}"

        metadata["likes"] = int(stats.get("likeCount", 0))
        metadata["comment_count"] = int(stats.get("commentCount", 0))

        lang = snippet.get("defaultAudioLanguage", "")
        metadata["audio_language"] = lang[:2].upper() if lang else ""

        region = content.get("regionRestriction", {})
        metadata["region_restricted"] = bool(
            region.get("blocked") or region.get("allowed")
        )

        pub_date = snippet.get("publishedAt", "")[:10]
        if pub_date:
            metadata["upload_date"] = pub_date
            metadata.update(parse_upload_season(pub_date))

        title_api = snippet.get("title", "")
        desc_api = snippet.get("description", "")
        channel_api = snippet.get("channelTitle", "")

        metadata.update(detect_video_type(title_api, desc_api))
        metadata.update(detect_channel_type(channel_api))
        metadata.update(detect_collaboration(title_api, artists_csv))

        return metadata

    except Exception as e:
        metadata["error"] = f"API error: {sanitize_error(e, (api_key,))}"
        return metadata
