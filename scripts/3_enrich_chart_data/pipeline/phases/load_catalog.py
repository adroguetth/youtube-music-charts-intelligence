"""
Phase 2 - Load Song Catalog
============================================================================
Loads the Script 2.2 `artist_track` catalog into an in-memory lookup dict.

Features
--------
- Delegates catalog loading to `CatalogRepository`.
- Logs the phase boundary to keep console output structured.

Dependencies
------------
- Internal: `config`, `storage.catalog_repository`.
- External: None.
- Downstream: `pipeline.orchestrator`, `pipeline.phases.enrich`.

Requirements
------------
- Python 3.10+

Notes
-----
- A missing catalog returns an empty lookup; enrichment then falls back to
  default country/genre/id values.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from ...config import logger
from ...storage.catalog_repository import CatalogRepository


# ============================================================================
# CATALOG LOADING
# ============================================================================
def load_song_catalog() -> dict:
    """
    Load the song catalog for ID, country, and genre mapping.

    Returns
    -------
    dict
        Mapping of `(artist_names, track_name)` to
        `(id, artist_country, genre, macro_genre, genre_scene, artists_found)`.
    """
    logger.info("\n2. 📀 LOADING SONG CATALOG...")
    repo = CatalogRepository()
    catalog_lookup = repo.load()
    return catalog_lookup
