"""
Pacific Electronica
============================================================================
Pacific Electronica/Island EDM across Oceania.

Metadata
--------
MACRO       : "Pacific Electronica"
LEVEL       : "regional"
REGION      : "Oceania"
COUNTRY     : None
DIASPORA    : ["Australia", "New Zealand", "Papua New Guinea", "Fiji", "Samoa"]
LANGUAGE    : ["English", "Samoan", "Māori"]
ERA         : "2010s–present"

Features
--------
- Maps aliases and spelling variants of "Pacific Electronica" to the canonical (`Pacific Electronica`, canonical genre, original variant) tuple.
- Covers scene-specific subgenres, regional spellings, and diaspora usage where applicable.
- Normalizes English, Spanish, and source-language labels when present.

Dependencies
------------
- Internal: none (leaf data module).
- External: none (pure Python).
- Downstream: `genres/__init__.py` (merge), `genre_detector` (via
  `GENRE_MAPPINGS`).

Requirements
------------
- None.

Notes
-----
- **Classification**: regional (Oceania) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# PACIFIC ELECTRONICA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Pacific Electronica / Island EDM (all Oceania)
    ###############################################################################

    ## Pacific Electronica General
    'pacific electronica': ('Pacific Electronica', 'Pacific Electronica', 'pacific electronica'),
    'island edm': ('Pacific Electronica', 'Pacific EDM', 'island edm'),
    'pacific edm': ('Pacific Electronica', 'Pacific EDM', 'pacific edm'),
    'oceania electronica': ('Pacific Electronica', 'Pacific Electronica', 'oceania electronica'),
    'tropical house pacific': ('Pacific Electronica', 'Pacific House', 'tropical house pacific'),

    ## Subgenres
    'pacific house': ('Pacific Electronica', 'Pacific House', 'pacific house'),
    'pacific techno': ('Pacific Electronica', 'Pacific Techno', 'pacific techno'),
    'pacific trance': ('Pacific Electronica', 'Pacific Trance', 'pacific trance'),
    'pacific ambient': ('Pacific Electronica', 'Pacific Ambient', 'pacific ambient'),
    'pacific chill': ('Pacific Electronica', 'Pacific Chill', 'pacific chill'),

    ## Fusion with traditional elements
    'pacific tribal house': ('Pacific Electronica', 'Fusion House', 'pacific tribal house'),
    'pacific ethno electronica': ('Pacific Electronica', 'Fusion Ethno Electronica', 'pacific ethno electronica'),
    'didgeridoo electronica': ('Pacific Electronica', 'Didgeridoo Electronica', 'didgeridoo electronica'),
    'pacific drum and bass': ('Pacific Electronica', 'Pacific Drum and Bass', 'pacific drum and bass'),

    ## By region
    'hawaiian electronica': ('Pacific Electronica', 'Hawaiian Electronica', 'hawaiian electronica'),
    'maori electronica': ('Pacific Electronica', 'Maori Electronica', 'maori electronica'),
    'fiji electronica': ('Pacific Electronica', 'Fiji Electronica', 'fiji electronica'),
    'png electronica': ('Pacific Electronica', 'Png Electronica', 'png electronica'),
    'samoa electronica': ('Pacific Electronica', 'Samoa Electronica', 'samoa electronica'),
    'tahitian electronica': ('Pacific Electronica', 'Tahitian Electronica', 'tahitian electronica'),

    ## Pacific DJ / Festival culture
    'pacific dj': ('Pacific Electronica', 'Pacific DJ / Festival Culture', 'pacific dj'),
    'island festival music': ('Pacific Electronica', 'Pacific DJ / Festival Culture', 'island festival music'),
    'pacific beach house': ('Pacific Electronica', 'Pacific DJ / Festival Culture', 'pacific beach house'),
}
