"""
Metadata Cache - In-Memory Video ID Cache
============================================================================
Caches metadata results by YouTube video ID for one pipeline run.

Features
--------
- O(1) lookup keyed by 11-character YouTube video ID.
- Stores both successful and failed results to avoid repeated work.
- Returns defensive copies so callers cannot mutate cached entries.
- Provides clear and size helpers for tests.

Dependencies
------------
- Internal: `config`, `utils`.
- External: `typing` (stdlib).
- Downstream: `metadata.orchestrator`, `metadata.__init__`.

Requirements
------------
- Python 3.10+

Notes
-----
- The cache is process-local and intentionally not persisted; every pipeline
  run starts with a clean cache.
- `extract_video_id` is re-exported from `utils` to keep URL parsing in one
  place.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Optional

from ..config import logger
from ..utils import extract_video_id


# ============================================================================
# CACHE STORAGE
# ============================================================================
# Process-local metadata cache: video_id -> metadata dict.
_metadata_cache: dict[str, dict] = {}


# ============================================================================
# CACHE OPERATIONS
# ============================================================================
def get_cached(video_id: str) -> Optional[dict]:
    """
    Retrieve cached metadata for a video ID.

    Returns a shallow copy to prevent mutation of cached data.
    """
    if video_id and video_id in _metadata_cache:
        logger.debug(f"   💾 Cache hit for video_id: {video_id}")
        return _metadata_cache[video_id].copy()
    return None


def set_cached(video_id: Optional[str], metadata: dict) -> None:
    """Store metadata in the cache when a valid video ID is available."""
    if video_id:
        _metadata_cache[video_id] = metadata.copy()


def clear_cache() -> None:
    """Clear all cache entries; intended for tests and fresh runs."""
    _metadata_cache.clear()


def cache_size() -> int:
    """Return the number of cached video entries."""
    return len(_metadata_cache)


# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    "extract_video_id",
    "get_cached",
    "set_cached",
    "clear_cache",
    "cache_size",
]
