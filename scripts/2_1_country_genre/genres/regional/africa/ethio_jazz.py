"""
Ethio-jazz
============================================================================
Ethiopian Ethio-jazz and the Addis Ababa fusion tradition.

Metadata
--------
MACRO       : "Ethio-jazz"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Ethiopia"
DIASPORA    : ["Ethiopia", "Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania",
                "Angola"]
LANGUAGE    : ["Amharic"]
ERA         : "1960s–present"

Features
--------
- Maps aliases and spelling variants of "Ethio-jazz" to the canonical (`Ethio-jazz`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Africa) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# ETHIO-JAZZ — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # ETHIO-JAZZ (Ethiopia)
    ###############################################################################

    ## Ethio-jazz General (English / Amharic)
    'ethio jazz': ('Ethio-jazz', 'Ethio-Jazz General (English / Amharic)', 'ethio jazz'),
    'ethiojazz': ('Ethio-jazz', 'Ethio-Jazz General (English / Amharic)', 'ethiojazz'),
    'ethiopian jazz': ('Ethio-jazz', 'Ethio-Jazz General (English / Amharic)', 'ethiopian jazz'),
    'éthio-jazz': ('Ethio-jazz', 'Ethio-Jazz General (English / Amharic)', 'éthio-jazz'),

    ## Subgenres
    'ethio-jazz classique': ('Ethio-jazz', 'Ethio-Jazz Classique', 'ethio-jazz classique'),
    'ethio-jazz moderne': ('Ethio-jazz', 'Ethio-Jazz Moderne', 'ethio-jazz moderne'),
    'ethio-funk': ('Ethio-jazz', 'Ethio-Funk', 'ethio-funk'),
    'ethio-groove': ('Ethio-jazz', 'Ethio-Groove', 'ethio-groove'),
    'ethio-soul': ('Ethio-jazz', 'Ethio-Soul', 'ethio-soul'),

    ## Fusion
    'ethio-jazz fusion': ('Ethio-jazz', 'Ethio-Jazz Fusion', 'ethio-jazz fusion'),
    'ethio-jazz hip hop': ('Ethio-jazz', 'Ethio-Jazz Hip Hop', 'ethio-jazz hip hop'),
    'ethio-jazz electronic': ('Ethio-jazz', 'Ethio-Jazz Electronic', 'ethio-jazz electronic'),

    ## By region
    'addis ababa jazz': ('Ethio-jazz', 'Addis Ababa Jazz', 'addis ababa jazz'),
    'gondar jazz': ('Ethio-jazz', 'Gondar Jazz', 'gondar jazz'),

    ## In Amharic
    'yä ityopya jazz': ('Ethio-jazz', 'In Amharic', 'yä ityopya jazz'),
}
