"""
Pipeline Runtime - Console Feedback and Dependency Checks
============================================================================
Provides runtime helpers shared by pipeline phases.

Features
--------
- Ensures `yt-dlp` is importable, installing it on demand with a timeout.
- Formats compact console status badges from metadata and catalog values.

Dependencies
------------
- Internal: `config`.
- External: `subprocess`, `sys` (stdlib).
- Downstream: `pipeline.orchestrator`, `pipeline.phases.enrich`.

Requirements
------------
- Python 3.10+
- `yt-dlp` (auto-installed when missing).

Notes
-----
- Auto-install uses pip in the active interpreter; CI images should preinstall
  dependencies to avoid network variance.
- Status badges intentionally use short field snippets to keep one line per
  song in console output.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import subprocess
import sys

from ..config import PIP_INSTALL_TIMEOUT, logger


# ============================================================================
# DEPENDENCY CHECKS
# ============================================================================
def ensure_ytdlp() -> None:
    """Ensure the `yt-dlp` package is importable, installing it if missing."""
    try:
        import yt_dlp  # noqa: F401
        logger.info("   ✅ yt-dlp available")
    except ImportError:
        logger.info("   📦 Installing yt-dlp...")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "yt-dlp"],
            timeout=PIP_INSTALL_TIMEOUT,
        )
        logger.info("   ✅ yt-dlp installed")


# ============================================================================
# CONSOLE FORMATTING
# ============================================================================
def format_status_badges(metadata: dict, artist_country: str, song_id: int | None) -> str:
    """
    Build a compact inline status string for console feedback.

    Parameters
    ----------
    metadata : dict
        Metadata dict returned by `fetch_video_metadata`.
    artist_country : str
        Country resolved from the song catalog.
    song_id : int | None
        Catalog song ID when matched.

    Returns
    -------
    str
        Compact badge string, or an error snippet when no data was retrieved.
    """
    badges = []
    if metadata["Duration (s)"] > 0:
        badges.append(f"⏱️{metadata['duration (m:s)']}")
    if metadata["is_official_video"]:
        badges.append("📀")
    if metadata["is_lyric_video"]:
        badges.append("📝")
    if metadata["is_live_performance"]:
        badges.append("🎤")
    if metadata["is_collaboration"]:
        badges.append(f"👥{metadata['artist_count']}")
    if artist_country not in ["Unknown", "Multi-country"]:
        badges.append(f"🌍{artist_country[:2]}")
    elif artist_country == "Multi-country":
        badges.append("🌐")
    if song_id is not None:
        badges.append(f"🆔{song_id}")

    if badges:
        return f"({' '.join(badges)}) → {artist_country[:15]}, {metadata.get('_macro_genre', 'N/A')[:15]}"

    error_display = metadata["error"][:20] if metadata["error"] else "No data"
    return f"({error_display})"
