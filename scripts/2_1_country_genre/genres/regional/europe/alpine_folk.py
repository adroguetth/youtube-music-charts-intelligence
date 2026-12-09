"""
Alpine Folk
============================================================================
Alpine folk and brass traditions from Austria, Switzerland, and neighbouring regions.

Metadata
--------
MACRO       : "Alpine Folk"
LEVEL       : "regional"
REGION      : "Europe"
COUNTRY     : "Austria"
DIASPORA    : ["Austria", "United Kingdom", "Germany", "France", "Spain", "Italy"]
LANGUAGE    : ["German", "Alpine dialects"]
ERA         : "1800s–present"

Features
--------
- Maps aliases and spelling variants of "Alpine Folk" to the canonical (`Alpine Folk`, canonical genre, original variant) tuple.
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
# ALPINE FOLK — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Central Europe and Alps
    ###############################################################################

    ## Oberkrainer / Alpine Folk (Alps)
    'oberkrainer': ('Alpine Folk', 'Oberkrainer / Alpine Folk (Alps)', 'oberkrainer'),
    'alpenrock': ('Alpine Folk', 'Oberkrainer / Alpine Folk (Alps)', 'alpenrock'),
    'volkstümliche musik': ('Alpine Folk', 'Oberkrainer / Alpine Folk (Alps)', 'volkstümliche musik'),
    'österreichische volksmusik': ('Alpine Folk', 'Oberkrainer / Alpine Folk (Alps)', 'österreichische volksmusik'),
    'schweizer volksmusik': ('Alpine Folk', 'Oberkrainer / Alpine Folk (Alps)', 'schweizer volksmusik'),
    'südtiroler musik': ('Alpine Folk', 'Oberkrainer / Alpine Folk (Alps)', 'südtiroler musik'),
    'alpenpop': ('Alpine Folk', 'Oberkrainer / Alpine Folk (Alps)', 'alpenpop'),
    'volksrock': ('Alpine Folk', 'Oberkrainer / Alpine Folk (Alps)', 'volksrock'),
}
