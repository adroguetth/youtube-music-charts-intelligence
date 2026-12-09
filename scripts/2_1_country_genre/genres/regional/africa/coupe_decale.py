"""
Coupé-Décalé
============================================================================
Ivorian coupé-décalé and the Ivorian/French diaspora scene.

Metadata
--------
MACRO       : "Coupé-Décalé"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "Ivory Coast"
DIASPORA    : ["Ivory Coast", "Nigeria", "Ghana", "South Africa", "Kenya", "Tanzania",
                "Angola"]
LANGUAGE    : ["French", "Nouchi"]
ERA         : "2000s–present"

Features
--------
- Maps aliases and spelling variants of "Coupé-Décalé" to the canonical (`Coupé-Décalé`, canonical genre, original variant) tuple.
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
# COUPÉ-DÉCALÉ — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # COUPÉ-DÉCALÉ (Ivory Coast)
    ###############################################################################

    ## Coupé-Décalé General (English / French)
    'coupé décalé': ('Coupé-Décalé', 'Coupé-Décalé General (English / French)', 'coupé décalé'),
    'coupe decale': ('Coupé-Décalé', 'Coupé-Décalé General (English / French)', 'coupe decale'),
    'coupé-décalé': ('Coupé-Décalé', 'Coupé-Décalé General (English / French)', 'coupé-décalé'),
    'ivoirian pop': ('Coupé-Décalé', 'Coupé-Décalé General (English / French)', 'ivoirian pop'),
    'musique ivoirienne': ('Coupé-Décalé', 'Coupé-Décalé General (English / French)', 'musique ivoirienne'),

    ## Subgenres
    'coupé décalé classique': ('Coupé-Décalé', 'Coupé Décalé Classique', 'coupé décalé classique'),
    'coupé décalé moderne': ('Coupé-Décalé', 'Coupé Décalé Moderne', 'coupé décalé moderne'),
    'coupé décalé dance': ('Coupé-Décalé', 'Coupé Décalé Dance', 'coupé décalé dance'),

    ## Related styles
    'zouglou': ('Coupé-Décalé', 'Zouglou', 'zouglou'),  # Precursor
    'mapouka': ('Coupé-Décalé', 'Mapouka', 'mapouka'),

    ## Fusions
    'coupé décalé pop': ('Coupé-Décalé', 'Coupé Décalé Pop', 'coupé décalé pop'),
    'coupé décalé hip hop': ('Coupé-Décalé', 'Coupé Décalé Hip Hop', 'coupé décalé hip hop'),
    'coupé décalé r&b': ('Coupé-Décalé', 'Coupé Décalé R&B', 'coupé décalé r&b'),

    ## By region
    'abidjan coupé décalé': ('Coupé-Décalé', 'Abidjan Coupé Décalé', 'abidjan coupé décalé'),
    'bouaké coupé décalé': ('Coupé-Décalé', 'Bouaké Coupé Décalé', 'bouaké coupé décalé'),
    'yamoussoukro coupé décalé': ('Coupé-Décalé', 'Yamoussoukro Coupé Décalé', 'yamoussoukro coupé décalé'),

    ## In French / Nouchi
    'coupé décalé nouchi': ('Coupé-Décalé', 'In French / Nouchi', 'coupé décalé nouchi'),  # Abidjan slang
    'débrouillard music': ('Coupé-Décalé', 'In French / Nouchi', 'débrouillard music'),
}
