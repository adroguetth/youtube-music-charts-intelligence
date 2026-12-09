"""
Bachata
============================================================================
Dominican bachata and its romantic, urban, and fusion variants.

Metadata
--------
MACRO       : "Bachata"
LEVEL       : "regional"
REGION      : "Americas"
COUNTRY     : "Dominican Republic"
DIASPORA    : ["Dominican Republic", "United States", "Spain", "Mexico", "Brazil",
                "Colombia"]
LANGUAGE    : ["Spanish", "Portuguese", "English"]
ERA         : "1960s–present"

Features
--------
- Maps aliases and spelling variants of "Bachata" to the canonical (`Bachata`, canonical genre, original variant) tuple.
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
# BACHATA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Bachata (Central America)
    ###############################################################################

    ## General Bachata
    'bachata': ('Bachata', 'General Bachata', 'bachata'),
    'bachata music': ('Bachata', 'General Bachata', 'bachata music'),
    'música bachata': ('Bachata', 'General Bachata', 'música bachata'),

    ## Traditional bachata
    'bachata tradicional': ('Bachata', 'Traditional Bachata', 'bachata tradicional'),
    'traditional bachata': ('Bachata', 'Traditional Bachata', 'traditional bachata'),
    'bachata clásica': ('Bachata', 'Traditional Bachata', 'bachata clásica'),
    'classic bachata': ('Bachata', 'Traditional Bachata', 'classic bachata'),
    'bachata original': ('Bachata', 'Traditional Bachata', 'bachata original'),
    'bachata del campo': ('Bachata', 'Traditional Bachata', 'bachata del campo'),

    ## Romantic bachata
    'bachata romántica': ('Bachata', 'Romantic Bachata', 'bachata romántica'),
    'romantic bachata': ('Bachata', 'Romantic Bachata', 'romantic bachata'),
    'bachata amorosa': ('Bachata', 'Romantic Bachata', 'bachata amorosa'),
    'bachata de amor': ('Bachata', 'Romantic Bachata', 'bachata de amor'),

    ## Urban bachata
    'bachata urbana': ('Bachata', 'Urban Bachata', 'bachata urbana'),
    'urban bachata': ('Bachata', 'Urban Bachata', 'urban bachata'),
    'bachata callejera': ('Bachata', 'Urban Bachata', 'bachata callejera'),
    'bachata moderna': ('Bachata', 'Urban Bachata', 'bachata moderna'),
    'modern bachata': ('Bachata', 'Urban Bachata', 'modern bachata'),

    ## Sensual bachata
    'bachata sensual': ('Bachata', 'Sensual Bachata', 'bachata sensual'),
    'sensual bachata': ('Bachata', 'Sensual Bachata', 'sensual bachata'),
    'bachata sexy': ('Bachata', 'Sensual Bachata', 'bachata sexy'),

    ## Fusion bachata
    'bachata fusion': ('Bachata', 'Fusion Bachata', 'bachata fusion'),
    'bachata fusión': ('Bachata', 'Fusion Bachata', 'bachata fusión'),
    'bachata pop': ('Bachata', 'Fusion Bachata', 'bachata pop'),
    'pop bachata': ('Bachata', 'Fusion Bachata', 'pop bachata'),
    'bachata rock': ('Bachata', 'Fusion Bachata', 'bachata rock'),
    'rock bachata': ('Bachata', 'Fusion Bachata', 'rock bachata'),
    'bachata house': ('Bachata', 'Fusion Bachata', 'bachata house'),
    'bachata electronica': ('Bachata', 'Fusion Bachata', 'bachata electronica'),

    ## Guitar bachata
    'bachata con guitarra': ('Bachata', 'Guitar Bachata', 'bachata con guitarra'),
    'bachata guitar': ('Bachata', 'Guitar Bachata', 'bachata guitar'),
    'guitar bachata': ('Bachata', 'Guitar Bachata', 'guitar bachata'),
    'bachata acústica': ('Bachata', 'Guitar Bachata', 'bachata acústica'),
    'acoustic bachata': ('Bachata', 'Guitar Bachata', 'acoustic bachata'),

    ## Bachata by era
    'bachata 80s': ('Bachata', 'Bachata By Era', 'bachata 80s'),
    'bachata 90s': ('Bachata', 'Bachata By Era', 'bachata 90s'),
    'bachata 2000s': ('Bachata', 'Bachata By Era', 'bachata 2000s'),
    'bachata actual': ('Bachata', 'Bachata By Era', 'bachata actual'),

    ## Regional scenes
    'bachata dominicana': ('Bachata', 'Bachata Dominicana', 'bachata dominicana'),
    'dominican bachata': ('Bachata', 'Dominican Bachata', 'dominican bachata'),
    'bachata de república dominicana': ('Bachata', 'Bachata de República Dominicana', 'bachata de república dominicana'),
    'bachata puertorriqueña': ('Bachata', 'Bachata Puertorriqueña', 'bachata puertorriqueña'),
    'puerto rican bachata': ('Bachata', 'Puerto Rican Bachata', 'puerto rican bachata'),
    'bachata estadounidense': ('Bachata', 'Bachata Estadounidense', 'bachata estadounidense'),
    'us bachata': ('Bachata', 'Us Bachata', 'us bachata'),
    'bachata europea': ('Bachata', 'Bachata Europea', 'bachata europea'),
    'european bachata': ('Bachata', 'European Bachata', 'european bachata'),

    ## Instrumental bachata
    'bachata instrumental': ('Bachata', 'Instrumental Bachata', 'bachata instrumental'),
    'instrumental bachata': ('Bachata', 'Instrumental Bachata', 'instrumental bachata'),

    ## Specific subgenres
    'bachata amargue': ('Bachata', 'Specific Subgenres', 'bachata amargue'),
    'amargue': ('Bachata', 'Specific Subgenres', 'amargue'),
    'bachata de amargue': ('Bachata', 'Specific Subgenres', 'bachata de amargue'),
    'bachata caliente': ('Bachata', 'Specific Subgenres', 'bachata caliente'),
    'hot bachata': ('Bachata', 'Specific Subgenres', 'hot bachata'),

    ## Mainstream bachata
    'bachata mainstream': ('Bachata', 'Mainstream Bachata', 'bachata mainstream'),
    'commercial bachata': ('Bachata', 'Mainstream Bachata', 'commercial bachata'),
    'bachata comercial': ('Bachata', 'Mainstream Bachata', 'bachata comercial'),

    ## Underground bachata
    'bachata underground': ('Bachata', 'Underground Bachata', 'bachata underground'),
    'underground bachata': ('Bachata', 'Underground Bachata', 'underground bachata'),
    'bachata independiente': ('Bachata', 'Underground Bachata', 'bachata independiente'),
}
