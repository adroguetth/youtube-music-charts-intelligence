"""
Reggaetón/Trap Latino
============================================================================
Latin urban music rooted in reggaetón, Latin trap, and dembow.

Metadata
--------
MACRO       : "Reggaetón/Trap Latino"
LEVEL       : "regional"
REGION      : "Americas"
COUNTRY     : "Puerto Rico"
DIASPORA    : ["Puerto Rico", "United States", "Spain", "Mexico", "Brazil", "Colombia"]
LANGUAGE    : ["Spanish", "Portuguese", "English"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and spelling variants of "Reggaetón/Trap Latino" to the canonical (`Reggaetón/Trap Latino`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Americas) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# REGGAETÓN/TRAP LATINO — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # AMERICA - Regional scenes (non-global)
    ###############################################################################

    ###############################################################################
    # Reggaetón/Latin Trap
    ###############################################################################

    ## General reggaeton
    'reggaeton': ('Reggaetón/Trap Latino', 'General Reggaeton', 'reggaeton'),
    'reggaetón': ('Reggaetón/Trap Latino', 'General Reggaeton', 'reggaetón'),
    'regueton': ('Reggaetón/Trap Latino', 'General Reggaeton', 'regueton'),
    'reguetón': ('Reggaetón/Trap Latino', 'General Reggaeton', 'reguetón'),

    ## Latin trap
    'trap latino': ('Reggaetón/Trap Latino', 'Latin Trap', 'trap latino'),
    'latin trap': ('Reggaetón/Trap Latino', 'Latin Trap', 'latin trap'),

    ## Latin urban music
    'urbano': ('Reggaetón/Trap Latino', 'Latin Urban Music', 'urbano'),
    'música urbana': ('Reggaetón/Trap Latino', 'Latin Urban Music', 'música urbana'),
    'latin urban': ('Reggaetón/Trap Latino', 'Latin Urban Music', 'latin urban'),

    ## Subgenres and styles
    'dembow': ('Reggaetón/Trap Latino', 'Dembow', 'dembow'),
    'perreo': ('Reggaetón/Trap Latino', 'Perreo', 'perreo'),
    'malianteo': ('Reggaetón/Trap Latino', 'Malianteo', 'malianteo'),
    'rkt': ('Reggaetón/Trap Latino', 'Rkt', 'rkt'),
    'neoperreo': ('Reggaetón/Trap Latino', 'Neoperreo', 'neoperreo'),

    ## Reggaeton by theme
    'reggaeton romántico': ('Reggaetón/Trap Latino', 'Reggaeton By Theme', 'reggaeton romántico'),
    'reggaetón romántico': ('Reggaetón/Trap Latino', 'Reggaeton By Theme', 'reggaetón romántico'),
    'trap romántico': ('Reggaetón/Trap Latino', 'Reggaeton By Theme', 'trap romántico'),
    'reggaeton consciente': ('Reggaetón/Trap Latino', 'Reggaeton By Theme', 'reggaeton consciente'),
    'reggaetón consciente': ('Reggaetón/Trap Latino', 'Reggaeton By Theme', 'reggaetón consciente'),
    'trap pesado': ('Reggaetón/Trap Latino', 'Reggaeton By Theme', 'trap pesado'),

    ## Classic / old school reggaeton
    'reggaeton clásico': ('Reggaetón/Trap Latino', 'Classic / Old School Reggaeton', 'reggaeton clásico'),
    'reggaetón clásico': ('Reggaetón/Trap Latino', 'Classic / Old School Reggaeton', 'reggaetón clásico'),
    'old school reggaeton': ('Reggaetón/Trap Latino', 'Classic / Old School Reggaeton', 'old school reggaeton'),

    ## Fusions and derivatives
    'reggaeton pop': ('Reggaetón/Trap Latino', 'Fusions and Derivatives', 'reggaeton pop'),
    'pop reggaeton': ('Reggaetón/Trap Latino', 'Fusions and Derivatives', 'pop reggaeton'),
    'trap pop': ('Reggaetón/Trap Latino', 'Fusions and Derivatives', 'trap pop'),

    ## Regional scenes
    'reggaeton puertorriqueño': ('Reggaetón/Trap Latino', 'Reggaeton Puertorriqueño', 'reggaeton puertorriqueño'),
    'reggaeton colombiano': ('Reggaetón/Trap Latino', 'Reggaeton Colombiano', 'reggaeton colombiano'),
    'reggaeton argentino': ('Reggaetón/Trap Latino', 'Reggaeton Argentino', 'reggaeton argentino'),
    'trap argentino': ('Reggaetón/Trap Latino', 'Trap Argentino', 'trap argentino'),
    'trap chileno': ('Reggaetón/Trap Latino', 'Trap Chileno', 'trap chileno'),
    'trap español': ('Reggaetón/Trap Latino', 'Trap Español', 'trap español'),

    ## Underground / Alternative
    'underground reggaeton': ('Reggaetón/Trap Latino', 'Underground / Alternative', 'underground reggaeton'),
    'alternativo urbano': ('Reggaetón/Trap Latino', 'Underground / Alternative', 'alternativo urbano'),

    ## Marathons / perreo intenso
    'perreo intenso': ('Reggaetón/Trap Latino', 'Marathons / Perreo Intenso', 'perreo intenso'),
    'perreo pesado': ('Reggaetón/Trap Latino', 'Marathons / Perreo Intenso', 'perreo pesado'),
}
