"""
yt-dlp Extractor - yt-dlp Fallback Layer
============================================================================
Layer 2 of the metadata fallback chain using yt-dlp with client rotation.

Features
--------
- Rotates through android, ios, android_web, and web player clients.
- Extracts duration, upload date, title, description, and channel.
- Classifies video, channel, and collaboration attributes via `detector`.
- Rotates to the next client when a response lacks a valid duration.
- Bounds pip installs and yt-dlp socket operations with timeouts.
- Aggregates per-client failures into the metadata `error` field.

Dependencies
------------
- Internal: `config`, `metadata.detector`, `metadata.schema`.
- External: `subprocess`, `sys` (stdlib), `yt_dlp`.
- Downstream: `metadata.extractors.__init__`, `metadata.orchestrator`.

Requirements
------------
- Python 3.10+
- `yt-dlp` (auto-installed when missing).

Notes
-----
- Likes and comment counts are not reliably exposed by yt-dlp and remain at
  zero defaults unless Layer 1 succeeded earlier.
- Client rotation mitigates bot checks but does not guarantee availability.
- Partial `info` without a positive duration is treated as a failed attempt so
  the remaining clients still run.
- Only allowlisted YouTube URLs are passed to `extract_info`.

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
from ...config import NETWORK_TIMEOUT, PIP_INSTALL_TIMEOUT, logger
from ...utils import normalize_youtube_url


# ============================================================================
# LAYER 2 CONFIGURATION
# ============================================================================
# Client rotation order for anti-blocking fallback.
YT_DLP_CLIENTS = [
    "android",
    "ios",
    "android_web",
    "web",
]


# ============================================================================
# LAYER 2 EXTRACTOR
# ============================================================================
def fetch_metadata_via_ytdlp(url: str, artists_csv: str = "") -> dict:
    """
    Fetch video metadata using yt-dlp with player-client rotation.

    Parameters
    ----------
    url : str
        Full YouTube video URL.
    artists_csv : str, optional
        Raw `Artist Names` string for collaboration detection.

    Returns
    -------
    dict
        Populated metadata dict; on failure `error` is non-empty.
    """
    metadata = empty_metadata()
    safe_url = normalize_youtube_url(url)
    if safe_url is None:
        metadata["error"] = "yt-dlp: rejected non-YouTube URL"
        return metadata

    try:
        import yt_dlp  # noqa: F401
    except ImportError:
        logger.info("   📦 Installing yt-dlp...")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "yt-dlp"],
            timeout=PIP_INSTALL_TIMEOUT,
        )
        import yt_dlp  # noqa: F401

    errors = []

    for client in YT_DLP_CLIENTS:
        ydl_opts = {
            "quiet": True,
            "skip_download": True,
            "socket_timeout": NETWORK_TIMEOUT,
            "extractor_args": {"youtube": {"player_client": [client]}},
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(safe_url, download=False)

            if not info:
                errors.append(f"yt-dlp ({client}): no info returned")
                continue

            try:
                duration_s = int(info.get("duration") or 0)
            except (TypeError, ValueError):
                duration_s = 0
            if duration_s <= 0:
                errors.append(f"yt-dlp ({client}): missing or invalid duration")
                continue

            metadata["Duration (s)"] = duration_s
            metadata["duration (m:s)"] = f"{duration_s // 60}:{duration_s % 60:02d}"

            # Likes and comments remain at zero defaults; only Layer 1 sets them.

            upload_date = info.get("upload_date")
            if upload_date:
                # yt-dlp returns YYYYMMDD; normalize to YYYY-MM-DD.
                formatted = f"{upload_date[:4]}-{upload_date[4:6]}-{upload_date[6:8]}"
                metadata["upload_date"] = formatted
                metadata.update(parse_upload_season(formatted))

            title = info.get("title", "")
            description = info.get("description", "")
            channel = info.get("channel", "")

            metadata.update(detect_video_type(title, description))
            metadata.update(detect_channel_type(channel))
            metadata.update(detect_collaboration(title, artists_csv))

            return metadata

        except Exception as e:
            errors.append(f"yt-dlp ({client}): {e}")
            continue

    metadata["error"] = " | ".join(errors) if errors else "yt-dlp: all clients failed"
    return metadata
