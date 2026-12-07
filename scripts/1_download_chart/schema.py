"""
Canonical Chart Schema
============================================================================
Column order and source aliases for every chart row, independent of the
filesystem and runtime configuration.

Features
--------
- Canonical column order shared by CSV, SQLite and the typed model.
- Alias table that maps extractor keys and export headers to canonical names.
- Leaf module with no imports, safe to use from any layer.

Dependencies
------------
- Internal: none.
- External: none.
- Downstream: config, models.chart, persistence.

Requirements
------------
- Python 3.10+

Notes
-----
- A schema change belongs here only; every consumer imports the same lists.
- Metadata columns (``week_id``, ``timestamp``, ``is_synthetic``) are added by
  the persistence layer and are not part of the CSV schema.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations


# ============================================================================
# CANONICAL SCHEMA
# ============================================================================
CANONICAL_COLUMNS = [
    "Rank",
    "Previous Rank",
    "Track Name",
    "Artist Names",
    "Periods on Chart",
    "Views",
    "Views Raw",
    "Growth",
    "YouTube URL",
]

COLUMN_ALIASES = {
    "title": "Track Name",
    "song": "Track Name",
    "track": "Track Name",
    "track name": "Track Name",
    "track_name": "Track Name",
    "artist": "Artist Names",
    "artists": "Artist Names",
    "artist names": "Artist Names",
    "artist_names": "Artist Names",
    "rank": "Rank",
    "position": "Rank",
    "pos": "Rank",
    "previous rank": "Previous Rank",
    "previous_rank": "Previous Rank",
    "prev rank": "Previous Rank",
    "periods on chart": "Periods on Chart",
    "weeks on chart": "Periods on Chart",
    "views": "Views",
    "view count": "Views",
    "growth": "Growth",
    "youtube url": "YouTube URL",
    "url": "YouTube URL",
    "link": "YouTube URL",
    "video url": "YouTube URL",
}


