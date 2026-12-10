"""
Text Utils - Text Normalization and Artist Name Variations
============================================================================
Utility package for cleaning and transforming artist names to maximize
match rates across heterogeneous data sources.

The package is split into four focused modules:

- `normalization`: comparison-safe text normalization.
- `artist_identity`: stable artist keys and conservative duplicate matching.
- `variations`: typographic and prefix-stripped name variants.
- `script_detection`: writing-system detection for Wikipedia routing.

All functions are pure and deterministic; given the same input they always
return the same output.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from .artist_identity import (
    artist_key,
    artist_key_case,
    artist_name_quality,
    choose_artist_name,
    keys_are_similar,
)
from .normalization import normalize_text
from .script_detection import detect_script_from_name
from .variations import (
    generate_all_variations,
    generate_name_variations,
    remove_artist_prefixes,
)

__all__ = [
    "normalize_text",
    "artist_key",
    "artist_key_case",
    "keys_are_similar",
    "artist_name_quality",
    "choose_artist_name",
    "generate_name_variations",
    "remove_artist_prefixes",
    "generate_all_variations",
    "detect_script_from_name",
]
