"""
Zim Dancehall
============================================================================
Zimbabwean Zim Dancehall and the local dancehall scene.

Metadata
--------
MACRO       : "Zim Dancehall"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Zimbabwe"
DIASPORA    : ["Zimbabwe", "Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania",
                "Angola"]
LANGUAGE    : ["Shona", "English"]
ERA         : "2010s–present"

Features
--------
- Maps aliases and spelling variants of "Zim Dancehall" to the canonical (`Zim Dancehall`, canonical genre, original variant) tuple.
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
# ZIM DANCEHALL — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # ZIM DANCEHALL (Zimbabwe)
    ###############################################################################

    ## Zim Dancehall General (English / Shona / Ndebele)
    'zim dancehall': ('Zim Dancehall', 'Zim Dancehall', 'zim dancehall'),
    'zimbabwe dancehall': ('Zim Dancehall', 'Zimbabwe Dancehall', 'zimbabwe dancehall'),
    'zimdancehall': ('Zim Dancehall', 'Zimdancehall', 'zimdancehall'),
    'dancehall zimbabwe': ('Zim Dancehall', 'Dancehall Zimbabwe', 'dancehall zimbabwe'),

    ## Subgenres
    'zim dancehall clásico': ('Zim Dancehall', 'Zim Dancehall Clásico', 'zim dancehall clásico'),
    'zim dancehall classic': ('Zim Dancehall', 'Zim Dancehall Classic', 'zim dancehall classic'),
    'urban grooves': ('Zim Dancehall', 'Urban Grooves', 'urban grooves'),
    'zim hip hop': ('Zim Dancehall', 'Zim Hip Hop', 'zim hip hop'),
    'zim rap': ('Zim Dancehall', 'Zim Rap', 'zim rap'),
    'zim reggae': ('Zim Dancehall', 'Zim Reggae', 'zim reggae'),
    'zim r&b': ('Zim Dancehall', 'Zim R&B', 'zim r&b'),

    ## Influential traditional styles
    'sungura': ('Zim Dancehall', 'Influential Traditional Styles', 'sungura'),
    'sungura music': ('Zim Dancehall', 'Influential Traditional Styles', 'sungura music'),
    'chimurenga': ('Zim Dancehall', 'Influential Traditional Styles', 'chimurenga'), # Influence, although it's a separate genre
    'jit': ('Zim Dancehall', 'Influential Traditional Styles', 'jit'),

    ## Fusions
    'zim dancehall pop': ('Zim Dancehall', 'Zim Dancehall Pop', 'zim dancehall pop'),
    'zim dancehall afrobeat': ('Zim Dancehall', 'Zim Dancehall Afrobeat', 'zim dancehall afrobeat'),
    'zim dancehall reggae': ('Zim Dancehall', 'Zim Dancehall Reggae', 'zim dancehall reggae'),

    ## By region
    'harare dancehall': ('Zim Dancehall', 'Harare Dancehall', 'harare dancehall'),
    'bulawayo dancehall': ('Zim Dancehall', 'Bulawayo Dancehall', 'bulawayo dancehall'),
    'mutare dancehall': ('Zim Dancehall', 'Mutare Dancehall', 'mutare dancehall'),

    ## In local languages
    'dancehall yemuZimbabwe': ('Zim Dancehall', 'dancehall yemuZimbabwe', 'dancehall yemuZimbabwe'), # Shona/English
    'mimhanzi yeZimbabwe': ('Zim Dancehall', 'mimhanzi yeZimbabwe', 'mimhanzi yeZimbabwe'), # Shona
    'umculo weZimbabwe': ('Zim Dancehall', 'umculo weZimbabwe', 'umculo weZimbabwe'), # Ndebele
}
