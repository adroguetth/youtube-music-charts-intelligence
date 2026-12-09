"""
Roma Music
============================================================================
Romani music across Europe and the Balkans, including brass and vocal traditions.

Metadata
--------
MACRO       : "Roma Music"
LEVEL       : "regional"
REGION      : "Europe"
COUNTRY     : None
DIASPORA    : ["United Kingdom", "Germany", "France", "Spain", "Italy"]
LANGUAGE    : ["Romani", "Serbian", "Romanian", "Hungarian"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Roma Music" to the canonical (`Roma Music`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Europe) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# ROMA MUSIC — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Eastern Europe and Jewish
    ###############################################################################

    ## Roma / Gypsy Music (Eastern Europe)
    'romani music': ('Roma Music', 'Roma / Gypsy Music (Eastern Europe)', 'romani music'),
    'gypsy music': ('Roma Music', 'Roma / Gypsy Music (Eastern Europe)', 'gypsy music'),
    'muzică țigănească': ('Roma Music', 'Roma / Gypsy Music (Eastern Europe)', 'muzică țigănească'),
    'cigányzene': ('Roma Music', 'Roma / Gypsy Music (Eastern Europe)', 'cigányzene'),
    'ромска музика': ('Roma Music', 'Roma / Gypsy Music (Eastern Europe)', 'ромска музика'),
    'gypsy brass': ('Roma Music', 'Roma / Gypsy Music (Eastern Europe)', 'gypsy brass'),
    'gypsy jazz': ('Roma Music', 'Roma / Gypsy Music (Eastern Europe)', 'gypsy jazz'),
    'gypsy punk': ('Roma Music', 'Roma / Gypsy Music (Eastern Europe)', 'gypsy punk'),
    'gypsy swing': ('Roma Music', 'Roma / Gypsy Music (Eastern Europe)', 'gypsy swing'),
    'serbian roma music': ('Roma Music', 'Roma / Gypsy Music (Eastern Europe)', 'serbian roma music'),
    'hungarian roma music': ('Roma Music', 'Roma / Gypsy Music (Eastern Europe)', 'hungarian roma music'),
    'romanian roma music': ('Roma Music', 'Roma / Gypsy Music (Eastern Europe)', 'romanian roma music'),
    'spanish roma music': ('Roma Music', 'Roma / Gypsy Music (Eastern Europe)', 'spanish roma music'),
}
