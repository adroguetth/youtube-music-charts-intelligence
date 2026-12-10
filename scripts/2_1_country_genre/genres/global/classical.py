"""
Classical
============================================================================
Western art music, orchestral repertoire, and academic composition.

Metadata
--------
MACRO       : "Classical"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["Instrumental", "Latin", "Italian", "German", "French"]
ERA         : "Medieval–present"

Features
--------
- Maps aliases and spelling variants of "Classical" to the canonical (`Classical`, canonical genre, original variant) tuple.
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
# CLASSICAL — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Classical / Academic Music
    ###############################################################################

    ## General
    'classical': ('Classical', 'Classical', 'classical'),
    'classical music': ('Classical', 'Classical Music', 'classical music'),
    'música clásica': ('Classical', 'Música Clásica', 'música clásica'),
    'musica clasica': ('Classical', 'Musica Clasica', 'musica clasica'),
    'academic music': ('Classical', 'Academic Music', 'academic music'),
    'música académica': ('Classical', 'Música Académica', 'música académica'),

    ## Symphonic / Orchestral
    'symphonic': ('Classical', 'Symphonic / Orchestral', 'symphonic'),
    'symphony': ('Classical', 'Symphonic / Orchestral', 'symphony'),
    'orchestral': ('Classical', 'Symphonic / Orchestral', 'orchestral'),
    'sinfónica': ('Classical', 'Symphonic / Orchestral', 'sinfónica'),
    'orquestal': ('Classical', 'Symphonic / Orchestral', 'orquestal'),

    ## Opera
    'opera': ('Classical', 'Opera', 'opera'),
    'ópera': ('Classical', 'Opera', 'ópera'),
    'operatic': ('Classical', 'Opera', 'operatic'),

    ## Chamber music
    'chamber music': ('Classical', 'Chamber Music', 'chamber music'),
    'música de cámara': ('Classical', 'Chamber Music', 'música de cámara'),

    ## Baroque
    'baroque': ('Classical', 'Baroque', 'baroque'),
    'barroco': ('Classical', 'Baroque', 'barroco'),

    ## Classicism
    'classicism': ('Classical', 'Classicism', 'classicism'),
    'clasicismo': ('Classical', 'Classicism', 'clasicismo'),

    ## Romanticism
    'romanticism': ('Classical', 'Romanticism', 'romanticism'),
    'romanticismo': ('Classical', 'Romanticism', 'romanticismo'),

    ## Contemporary / Modern
    'contemporary classical': ('Classical', 'Contemporary / Modern', 'contemporary classical'),
    'modern classical': ('Classical', 'Contemporary / Modern', 'modern classical'),
    'clásica contemporánea': ('Classical', 'Contemporary / Modern', 'clásica contemporánea'),
    'clásica moderna': ('Classical', 'Contemporary / Modern', 'clásica moderna'),

    ## Choral / Vocal
    'choral': ('Classical', 'Choral / Vocal', 'choral'),
    'vocal classical': ('Classical', 'Choral / Vocal', 'vocal classical'),
    'coral': ('Classical', 'Choral / Vocal', 'coral'),
    'música coral': ('Classical', 'Choral / Vocal', 'música coral'),

    ## Zarzuela
    'zarzuela': ('Classical', 'Zarzuela', 'zarzuela'),

    ## Operetta
    'operetta': ('Classical', 'Operetta', 'operetta'),
    'opereta': ('Classical', 'Operetta', 'opereta'),

    ## Other common English terms
    'classical period': ('Classical', 'Classical Period', 'classical period'),
    'early music': ('Classical', 'Early Music', 'early music'),
    'renaissance music': ('Classical', 'Renaissance Music', 'renaissance music'),
    'medieval music': ('Classical', 'Medieval Music', 'medieval music'),
}
