"""
Metadata Schema - Canonical Metadata Contract
============================================================================
Defines the metadata fields shared by all extraction layers.

Features
--------
- Canonical field tuple (`METADATA_FIELDS`) for schema alignment.
- Zero-default metadata factory (`empty_metadata`).
- Validity check requiring an empty `error` and positive duration.

Dependencies
------------
- Internal: None.
- External: `typing` (stdlib).
- Downstream: `metadata.orchestrator` and all metadata extractors.

Requirements
------------
- Python 3.10+

Notes
-----
- Every extractor must return the same keys as `empty_metadata`; adding a
  field requires updating all three layers.
- `Duration (s)` and `duration (m:s)` keep their historical mixed naming for
  compatibility with downstream output columns.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

# ============================================================================
# CANONICAL METADATA SCHEMA
# ============================================================================
METADATA_FIELDS = (
    "Duration (s)",
    "duration (m:s)",
    "upload_date",
    "likes",
    "comment_count",
    "audio_language",
    "is_official_video",
    "is_lyric_video",
    "is_live_performance",
    "is_special_version",
    "upload_season",
    "channel_type",
    "is_collaboration",
    "artist_count",
    "region_restricted",
    "error",
)


# ============================================================================
# SCHEMA FACTORY
# ============================================================================
def empty_metadata() -> dict:
    """
    Return a zeroed metadata dict used before any retrieval succeeds.

    This schema must match the defaults used by every extractor.
    """
    return {
        "Duration (s)": 0,
        "duration (m:s)": "0:00",
        "upload_date": "",
        "likes": 0,
        "comment_count": 0,
        "audio_language": "",
        "is_official_video": False,
        "is_lyric_video": False,
        "is_live_performance": False,
        "is_special_version": False,
        "upload_season": "unknown",
        "channel_type": "unknown",
        "is_collaboration": False,
        "artist_count": 1,
        "region_restricted": False,
        "error": "",
    }


# ============================================================================
# VALIDATION
# ============================================================================
def is_valid_result(metadata: dict) -> bool:
    """
    Determine whether a metadata dict represents a successful retrieval.

    A result is valid when `error` is empty and `Duration (s)` is positive.

    Parameters
    ----------
    metadata : dict
        Metadata dict returned by a retrieval layer.

    Returns
    -------
    bool
        True when the result is usable, False otherwise.
    """
    if not metadata:
        return False
    if metadata.get("error"):
        return False
    if metadata.get("Duration (s)", 0) <= 0:
        return False
    return True
