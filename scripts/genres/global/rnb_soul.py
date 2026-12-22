"""
R&B/Soul/Gospel
============================================================================
Rhythm and blues, soul, gospel,  funk, and contemporary urban balladry.

Metadata
--------
MACRO       : "R&B/Soul"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Spanish", "Portuguese", "French"]
ERA         : "1940s–present"

Features
--------
- Maps aliases and spelling variants of "R&B/Soul" to the canonical (`R&B/Soul`, canonical genre, original variant) tuple.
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
- **Classification**: global (supranational) because the category applies across regions and is not tied to a single country.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# R&B/SOUL — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # R&B / Soul / Funk (Anglo)
    ###############################################################################

    ## General R&B
    'rnb': ('R&B/Soul', 'R&B', 'rnb'),
    'r&b': ('R&B/Soul', 'R&B', 'r&b'),
    'r and b': ('R&B/Soul', 'R&B', 'r and b'),
    'rhythm and blues': ('R&B/Soul', 'R&B', 'rhythm and blues'),
    'rhythm & blues': ('R&B/Soul', 'R&B', 'rhythm & blues'),

    ## Funk
        ## NOTE: This section covers Anglo/American funk only.
        ## For Brazilian funk, see "Funk Brasileiro".
    'funk music': ('R&B/Soul', 'Funk', 'funk music'),
    'anglo funk': ('R&B/Soul', 'Funk', 'anglo funk'),
    'american funk': ('R&B/Soul', 'Funk', 'american funk'),
    'p-funk': ('R&B/Soul', 'P-Funk', 'p-funk'),

    ## General Soul
    'soul': ('R&B/Soul', 'Soul', 'soul'),
    'soul music': ('R&B/Soul', 'Soul', 'soul music'),
    'soul clásico': ('R&B/Soul', 'General Soul', 'soul clásico'),
    'classic soul': ('R&B/Soul', 'General Soul', 'classic soul'),

    ## Contemporary R&B
    'contemporary r&b': ('R&B/Soul', 'Contemporary R&B', 'contemporary r&b'),
    'contemporary rnb': ('R&B/Soul', 'Contemporary R&B', 'contemporary rnb'),
    'r&b contemporáneo': ('R&B/Soul', 'Contemporary R&B', 'r&b contemporáneo'),

    ## Neo-soul
    'neo soul': ('R&B/Soul', 'Neo-Soul', 'neo soul'),
    'neo-soul': ('R&B/Soul', 'Neo-Soul', 'neo-soul'),
    'neosoul': ('R&B/Soul', 'Neo-Soul', 'neosoul'),

    ## Alternative R&B
    'alternative r&b': ('R&B/Soul', 'Alternative R&B', 'alternative r&b'),
    'alternative rnb': ('R&B/Soul', 'Alternative R&B', 'alternative rnb'),
    'alt r&b': ('R&B/Soul', 'Alternative R&B', 'alt r&b'),
    'r&b alternativo': ('R&B/Soul', 'Alternative R&B', 'r&b alternativo'),
    'pbr&b': ('R&B/Soul', 'Alternative R&B', 'pbr&b'),

    ## Quiet storm
    'quiet storm': ('R&B/Soul', 'Quiet Storm', 'quiet storm'),

    ## New jack swing
    'new jack swing': ('R&B/Soul', 'New Jack Swing', 'new jack swing'),
    'new jack': ('R&B/Soul', 'New Jack Swing', 'new jack'),
    'jack swing': ('R&B/Soul', 'New Jack Swing', 'jack swing'),

    ## Funk soul
    'funk soul': ('R&B/Soul', 'Funk Soul', 'funk soul'),
    'soul funk': ('R&B/Soul', 'Funk Soul', 'soul funk'),

    ## Psychedelic soul
    'psychedelic soul': ('R&B/Soul', 'Psychedelic Soul', 'psychedelic soul'),
    'soul psicodélico': ('R&B/Soul', 'Psychedelic Soul', 'soul psicodélico'),

    ## Blue-eyed soul
    'blue eyed soul': ('R&B/Soul', 'Blue-Eyed Soul', 'blue eyed soul'),
    'blue-eyed soul': ('R&B/Soul', 'Blue-Eyed Soul', 'blue-eyed soul'),

    ## Trap soul
    'trap soul': ('R&B/Soul', 'Trap Soul', 'trap soul'),
    'trap r&b': ('R&B/Soul', 'Trap Soul', 'trap r&b'),

    ## Latin R&B
    'r&b latino': ('R&B/Soul', 'Latin R&B', 'r&b latino'),
    'latin r&b': ('R&B/Soul', 'Latin R&B', 'latin r&b'),
    'rnb latino': ('R&B/Soul', 'Latin R&B', 'rnb latino'),

    ## Northern soul
    'northern soul': ('R&B/Soul', 'Northern Soul', 'northern soul'),

    ## Southern soul
    'southern soul': ('R&B/Soul', 'Southern Soul', 'southern soul'),

    ## Motown soul
    'motown': ('R&B/Soul', 'Motown Soul', 'motown'),
    'motown soul': ('R&B/Soul', 'Motown Soul', 'motown soul'),
    'motown sound': ('R&B/Soul', 'Motown Soul', 'motown sound'),

    ## Philly soul
    'philly soul': ('R&B/Soul', 'Philly Soul', 'philly soul'),
    'philadelphia soul': ('R&B/Soul', 'Philly Soul', 'philadelphia soul'),

    ## Chicago soul
    'chicago soul': ('R&B/Soul', 'Chicago Soul', 'chicago soul'),

    ## Memphis soul
    'memphis soul': ('R&B/Soul', 'Memphis Soul', 'memphis soul'),

    ## Deep soul
    'deep soul': ('R&B/Soul', 'Deep Soul', 'deep soul'),

    ## Smooth soul
    'smooth soul': ('R&B/Soul', 'Smooth Soul', 'smooth soul'),

    ## Urban contemporary
    'urban contemporary': ('R&B/Soul', 'Urban Contemporary', 'urban contemporary'),
    'urban r&b': ('R&B/Soul', 'Urban Contemporary', 'urban r&b'),

    ## Slow jam
    'slow jam': ('R&B/Soul', 'Slow Jam', 'slow jam'),
    'slow jams': ('R&B/Soul', 'Slow Jam', 'slow jams'),


    ###############################################################################
    # Gospel
    ###############################################################################

    ## General Gospel (Western)
    'gospel': ('R&B/Soul', 'Gospel', 'gospel'),
    'gospel music': ('R&B/Soul', 'Gospel', 'gospel music'),
    'música gospel': ('R&B/Soul', 'Gospel', 'música gospel'),
    'musica gospel': ('R&B/Soul', 'Gospel', 'musica gospel'),

    'contemporary gospel': ('R&B/Soul', 'Gospel', 'contemporary gospel'),
    'traditional gospel': ('R&B/Soul', 'Gospel', 'traditional gospel'),
    'southern gospel': ('R&B/Soul', 'Gospel', 'southern gospel'),
    'gospel choir': ('R&B/Soul', 'Gospel', 'gospel choir'),
    'gospel pop': ('R&B/Soul', 'Gospel', 'gospel pop'),
    'gospel soul': ('R&B/Soul', 'Gospel', 'gospel soul'),
    'gospel rock': ('R&B/Soul', 'Gospel', 'gospel rock'),
    'gospel blues': ('R&B/Soul', 'Gospel', 'gospel blues'),
    'gospel jazz': ('R&B/Soul', 'Gospel', 'gospel jazz'),
}
