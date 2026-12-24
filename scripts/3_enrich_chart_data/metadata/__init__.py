"""
Metadata Package - Public Metadata API
============================================================================
Exposes the metadata retrieval entry point and in-memory cache helpers.

Features
--------
- Re-exports `fetch_video_metadata` for pipeline callers.
- Re-exports video-ID extraction and cache management helpers.
- Keeps Selenium imports lazy so the package imports without Selenium.

Dependencies
------------
- Internal: `metadata.orchestrator`, `metadata.cache`.
- External: None at import time.
- Downstream: package root, `pipeline.phases.enrich`, and tests.

Requirements
------------
- Python 3.10+

Notes
-----
- Importing this package does not import `selenium`, `yt_dlp`, or
  `googleapiclient`; those are loaded only when a retrieval layer runs.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

# ============================================================================
# PUBLIC API
# ============================================================================
from .orchestrator import fetch_video_metadata
from .cache import extract_video_id, get_cached, set_cached, clear_cache, cache_size

__all__ = [
    "fetch_video_metadata",
    "extract_video_id",
    "get_cached",
    "set_cached",
    "clear_cache",
    "cache_size",
]
