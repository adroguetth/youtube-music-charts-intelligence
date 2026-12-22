"""
Resolution
============================================================================
Genre-first resolution cascade for multi-artist tracks.

Features
--------
- Resolves any number of raw genre labels with optional source metadata.
- Accepts Script 2.1 detailed genres and macro-genre labels.
- Applies majority and weighted-leader rules in order.
- Derives `macro_genre` and `genre_scene` from the resolved genre.
- Reports unknown labels as `UNKNOWN:<label>` without using them as evidence.

Dependencies
------------
- Internal: `..` (`GENRE_TO_MACRO`, `MACRO_REGIONS`), `.constants`,
  `.macro_levels`, `.normalization`, `.voting`.
- External: typing (stdlib).
- Downstream: `report`, `resolver`.

Requirements
------------
- `sources`, when provided, must align with `raw_genres`.

Notes
-----
- Resolution order: canonical majority, weighted genre leader, leading-macro
  representative, `Multi-genre`.
- `macro_genre` is never voted; it is derived through `GENRE_TO_MACRO`.
- A macro tie has no winner, so a balanced collaboration stays
  `Multi-genre`.
- Country selection remains in `resolver.resolve_country_and_genre`; this
  module resolves only the genre of the selected country's artists.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

# ============================================================================
# PUBLIC API
# ============================================================================
from .constants import (
    COLLABORATOR_WEIGHT,
    MAIN_ARTIST_WEIGHT,
    MULTI_GENRE,
    MULTI_SCENE,
    RESOLUTION_VERSION,
    SOURCE_MULTIPLIERS,
)
from .resolution import resolve, scene_of_macro
from .normalization import canonicalize, canonicalize_metadata
from .validation import validate_taxonomy

__all__ = [
    "COLLABORATOR_WEIGHT",
    "MAIN_ARTIST_WEIGHT",
    "MULTI_GENRE",
    "MULTI_SCENE",
    "RESOLUTION_VERSION",
    "SOURCE_MULTIPLIERS",
    "resolve",
    "scene_of_macro",
    "canonicalize",
    "canonicalize_metadata",
    "validate_taxonomy",
]