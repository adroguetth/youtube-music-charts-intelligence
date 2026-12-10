"""
Folklore/Raíces
============================================================================
Traditional, folk, roots, and acoustic music from Western and global traditions.

Metadata
--------
MACRO       : "Folklore/Raíces"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Spanish", "Portuguese", "French"]
ERA         : "Traditional–present"

Features
--------
- Maps aliases and spelling variants of "Folklore/Raíces" to the canonical (`Folklore/Raíces`, canonical genre, original variant) tuple.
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
# FOLKLORE/RAÍCES — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Folk / Roots
    ###############################################################################

    ## General Folk
    'folklore': ('Folklore/Raíces', 'General Folk', 'folklore'),
    'folk': ('Folklore/Raíces', 'General Folk', 'folk'),
    'folk music': ('Folklore/Raíces', 'General Folk', 'folk music'),
    'traditional folk': ('Folklore/Raíces', 'General Folk', 'traditional folk'),
    'folk tradicional': ('Folklore/Raíces', 'General Folk', 'folk tradicional'),

    ## Country folk
    'country folk': ('Folklore/Raíces', 'Country Folk', 'country folk'),

    ## Celtic folk
    'celtic': ('Folklore/Raíces', 'Celtic Folk', 'celtic'),
    'celtic folk': ('Folklore/Raíces', 'Celtic Folk', 'celtic folk'),
    'música celta': ('Folklore/Raíces', 'Celtic Folk', 'música celta'),
    'irish folk': ('Folklore/Raíces', 'Celtic Folk', 'irish folk'),
    'scottish folk': ('Folklore/Raíces', 'Celtic Folk', 'scottish folk'),
    'sean nós': ('Folklore/Raíces', 'Celtic Folk', 'sean nós'),
    'ceilidh': ('Folklore/Raíces', 'Celtic Folk', 'ceilidh'),
    'breton music': ('Folklore/Raíces', 'Celtic Folk', 'breton music'),
    'musique bretonne': ('Folklore/Raíces', 'Celtic Folk', 'musique bretonne'),
    'música galega': ('Folklore/Raíces', 'Celtic Folk', 'música galega'),
    'galician folk': ('Folklore/Raíces', 'Celtic Folk', 'galician folk'),
    'celtic rock': ('Folklore/Raíces', 'Celtic Folk', 'celtic rock'),

    ## Fado
    'fado': ('Folklore/Raíces', 'Fado', 'fado'),
    'fado de coimbra': ('Folklore/Raíces', 'Fado', 'fado de coimbra'),
    'fado de lisboa': ('Folklore/Raíces', 'Fado', 'fado de lisboa'),
    'fado vadio': ('Folklore/Raíces', 'Fado', 'fado vadio'),
    'fado fusion': ('Folklore/Raíces', 'Fado', 'fado fusion'),

    ## Nueva Canción / Nova Cançó
    'nueva canción': ('Folklore/Raíces', 'Nueva Canción / Nova Cançó', 'nueva canción'),
    'nova cançó': ('Folklore/Raíces', 'Nueva Canción / Nova Cançó', 'nova cançó'),
    'cantautor catalán': ('Folklore/Raíces', 'Nueva Canción / Nova Cançó', 'cantautor catalán'),
    'cantautor gallego': ('Folklore/Raíces', 'Nueva Canción / Nova Cançó', 'cantautor gallego'),
    'cantautor andaluz': ('Folklore/Raíces', 'Nueva Canción / Nova Cançó', 'cantautor andaluz'),
    'nueva canción rock': ('Folklore/Raíces', 'Nueva Canción / Nova Cançó', 'nueva canción rock'),

    ## Nordic folk
    'nordic folk': ('Folklore/Raíces', 'Nordic Folk', 'nordic folk'),
    'scandinavian folk': ('Folklore/Raíces', 'Nordic Folk', 'scandinavian folk'),

    ## World music
    'world music': ('Folklore/Raíces', 'World Music', 'world music'),
    'música del mundo': ('Folklore/Raíces', 'World Music', 'música del mundo'),

    ## Andean music
    'andina': ('Folklore/Raíces', 'Andean Music', 'andina'),
    'música andina': ('Folklore/Raíces', 'Andean Music', 'música andina'),
    'andean music': ('Folklore/Raíces', 'Andean Music', 'andean music'),

    ## Latin American folklore
    'folklore latinoamericano': ('Folklore/Raíces', 'Latin American Folklore', 'folklore latinoamericano'),
    'zamacueca': ('Folklore/Raíces', 'Latin American Folklore', 'zamacueca'),
    'cueca': ('Folklore/Raíces', 'Latin American Folklore', 'cueca'),
    'tonada': ('Folklore/Raíces', 'Latin American Folklore', 'tonada'),
    'milonga': ('Folklore/Raíces', 'Latin American Folklore', 'milonga'),
    'zamba': ('Folklore/Raíces', 'Latin American Folklore', 'zamba'),
    'chacarera': ('Folklore/Raíces', 'Latin American Folklore', 'chacarera'),

    ## Nueva canción / Nueva trova
    'nueva trova': ('Folklore/Raíces', 'Nueva Canción / Nueva Trova', 'nueva trova'),
    'cantautor folk': ('Folklore/Raíces', 'Nueva Canción / Nueva Trova', 'cantautor folk'),
    'trova': ('Folklore/Raíces', 'Nueva Canción / Nueva Trova', 'trova'),

    ## Contemporary folk
    'contemporary folk': ('Folklore/Raíces', 'Contemporary Folk', 'contemporary folk'),
    'folk contemporáneo': ('Folklore/Raíces', 'Contemporary Folk', 'folk contemporáneo'),
    'freak folk': ('Folklore/Raíces', 'Contemporary Folk', 'freak folk'),
}
