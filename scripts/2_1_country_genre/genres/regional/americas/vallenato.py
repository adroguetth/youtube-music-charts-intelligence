"""
Vallenato
============================================================================
Colombian vallenato and its accordion-led regional variants.

Metadata
--------
MACRO       : "Vallenato"
LEVEL       : "regional"
REGION      : "Americas"
COUNTRY     : "Colombia"
DIASPORA    : ["United States", "Spain", "Mexico", "Brazil", "Colombia"]
LANGUAGE    : ["Spanish", "Portuguese", "English"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Vallenato" to the canonical (`Vallenato`, canonical genre, original variant) tuple.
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
# VALLENATO — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Vallenato (Colombia)
    ###############################################################################

    ## General Vallenato
    'vallenato': ('Vallenato', 'General Vallenato', 'vallenato'),
    'música vallenata': ('Vallenato', 'General Vallenato', 'música vallenata'),
    'vallenato music': ('Vallenato', 'General Vallenato', 'vallenato music'),
    'vallenato colombiano': ('Vallenato', 'General Vallenato', 'vallenato colombiano'),
    'colombian vallenato': ('Vallenato', 'General Vallenato', 'colombian vallenato'),
    'vallenato de colombia': ('Vallenato', 'General Vallenato', 'vallenato de colombia'),

    ## Traditional vallenato
    'vallenato tradicional': ('Vallenato', 'Traditional Vallenato', 'vallenato tradicional'),
    'traditional vallenato': ('Vallenato', 'Traditional Vallenato', 'traditional vallenato'),
    'vallenato clásico': ('Vallenato', 'Traditional Vallenato', 'vallenato clásico'),
    'classic vallenato': ('Vallenato', 'Traditional Vallenato', 'classic vallenato'),
    'vallenato de la costa': ('Vallenato', 'Traditional Vallenato', 'vallenato de la costa'),
    'vallenato costeño': ('Vallenato', 'Traditional Vallenato', 'vallenato costeño'),
    'vallenato auténtico': ('Vallenato', 'Traditional Vallenato', 'vallenato auténtico'),

    ## Romantic vallenato
    'vallenato romántico': ('Vallenato', 'Romantic Vallenato', 'vallenato romántico'),
    'romantic vallenato': ('Vallenato', 'Romantic Vallenato', 'romantic vallenato'),
    'vallenato de amor': ('Vallenato', 'Romantic Vallenato', 'vallenato de amor'),
    'vallenato enamorado': ('Vallenato', 'Romantic Vallenato', 'vallenato enamorado'),
    'vallenato sentimental': ('Vallenato', 'Romantic Vallenato', 'vallenato sentimental'),

    ## Pop vallenato / Commercial vallenato
    'vallenato pop': ('Vallenato', 'Pop Vallenato / Commercial Vallenato', 'vallenato pop'),
    'pop vallenato': ('Vallenato', 'Pop Vallenato / Commercial Vallenato', 'pop vallenato'),
    'vallenato comercial': ('Vallenato', 'Pop Vallenato / Commercial Vallenato', 'vallenato comercial'),
    'commercial vallenato': ('Vallenato', 'Pop Vallenato / Commercial Vallenato', 'commercial vallenato'),
    'vallenato moderno': ('Vallenato', 'Pop Vallenato / Commercial Vallenato', 'vallenato moderno'),
    'modern vallenato': ('Vallenato', 'Pop Vallenato / Commercial Vallenato', 'modern vallenato'),
    'vallenato contemporáneo': ('Vallenato', 'Pop Vallenato / Commercial Vallenato', 'vallenato contemporáneo'),

    ## Vallenato with accordion
    'vallenato con acordeón': ('Vallenato', 'Vallenato with Accordion', 'vallenato con acordeón'),
    'vallenato acordeón': ('Vallenato', 'Vallenato with Accordion', 'vallenato acordeón'),
    'acordeón vallenato': ('Vallenato', 'Vallenato with Accordion', 'acordeón vallenato'),
    'vallenato de acordeoneros': ('Vallenato', 'Vallenato with Accordion', 'vallenato de acordeoneros'),
    'acordeon vallenato': ('Vallenato', 'Vallenato with Accordion', 'acordeon vallenato'),
    'vallenato instrumental': ('Vallenato', 'Vallenato with Accordion', 'vallenato instrumental'),

    ## Vallenato - cumbia fusion
    'vallenato cumbia': ('Vallenato', 'Vallenato - Cumbia Fusion', 'vallenato cumbia'),
    'cumbia vallenato': ('Vallenato', 'Vallenato - Cumbia Fusion', 'cumbia vallenato'),
    'vallenato - cumbia': ('Vallenato', 'Vallenato - Cumbia Fusion', 'vallenato - cumbia'),
    'vallenato cumbia fusion': ('Vallenato', 'Vallenato - Cumbia Fusion', 'vallenato cumbia fusion'),
    'cumbia vallenata': ('Vallenato', 'Vallenato - Cumbia Fusion', 'cumbia vallenata'),
    'fusion vallenato cumbia': ('Vallenato', 'Vallenato - Cumbia Fusion', 'fusion vallenato cumbia'),

    ## Paseo
    'paseo': ('Vallenato', 'Paseo', 'paseo'),
    'paseo vallenato': ('Vallenato', 'Paseo', 'paseo vallenato'),
    'vallenato paseo': ('Vallenato', 'Paseo', 'vallenato paseo'),
    'paseo tradicional': ('Vallenato', 'Paseo', 'paseo tradicional'),
    'paseo costeño': ('Vallenato', 'Paseo', 'paseo costeño'),

    ## Merengue vallenato
    'merengue vallenato': ('Vallenato', 'Merengue Vallenato', 'merengue vallenato'),
    'vallenato merengue': ('Vallenato', 'Merengue Vallenato', 'vallenato merengue'),
    'merengue costeño': ('Vallenato', 'Merengue Vallenato', 'merengue costeño'),
    'merengue colombiano': ('Vallenato', 'Merengue Vallenato', 'merengue colombiano'),

    ## Vallenato rhythms (traditional)
    'son vallenato': ('Vallenato', 'Vallenato Rhythms (Traditional)', 'son vallenato'),
    'puya vallenata': ('Vallenato', 'Vallenato Rhythms (Traditional)', 'puya vallenata'),
    'puya': ('Vallenato', 'Vallenato Rhythms (Traditional)', 'puya'),
    'paseo vallenato tradicional': ('Vallenato', 'Vallenato Rhythms (Traditional)', 'paseo vallenato tradicional'),

    ## Vallenato by instrument
    'vallenato con caja': ('Vallenato', 'Vallenato By Instrument', 'vallenato con caja'),
    'vallenato con guacharaca': ('Vallenato', 'Vallenato By Instrument', 'vallenato con guacharaca'),
    'vallenato con guitarra': ('Vallenato', 'Vallenato By Instrument', 'vallenato con guitarra'),
    'vallenato con bajo': ('Vallenato', 'Vallenato By Instrument', 'vallenato con bajo'),

    ## Vallenato by region
    'vallenato cesarense': ('Vallenato', 'Vallenato By Region', 'vallenato cesarense'),
    'vallenato guajiro': ('Vallenato', 'Vallenato By Region', 'vallenato guajiro'),
    'vallenato samario': ('Vallenato', 'Vallenato By Region', 'vallenato samario'),
    'vallenato de la costa caribe': ('Vallenato', 'Vallenato By Region', 'vallenato de la costa caribe'),
    'vallenato del magdalena': ('Vallenato', 'Vallenato By Region', 'vallenato del magdalena'),

    ## Vallenato by era
    'vallenato 80s': ('Vallenato', 'Vallenato By Era', 'vallenato 80s'),
    'vallenato 90s': ('Vallenato', 'Vallenato By Era', 'vallenato 90s'),
    'vallenato 2000s': ('Vallenato', 'Vallenato By Era', 'vallenato 2000s'),
    'vallenato actual': ('Vallenato', 'Vallenato By Era', 'vallenato actual'),
    'vallenato nuevo': ('Vallenato', 'Vallenato By Era', 'vallenato nuevo'),
    'vallenato de antes': ('Vallenato', 'Vallenato By Era', 'vallenato de antes'),

    ## Fusion vallenato
    'vallenato fusion': ('Vallenato', 'Fusion Vallenato', 'vallenato fusion'),
    'vallenato fusión': ('Vallenato', 'Fusion Vallenato', 'vallenato fusión'),
    'vallenato rock': ('Vallenato', 'Fusion Vallenato', 'vallenato rock'),
    'rock vallenato': ('Vallenato', 'Fusion Vallenato', 'rock vallenato'),
    'vallenato pop rock': ('Vallenato', 'Fusion Vallenato', 'vallenato pop rock'),
    'vallenato electrónico': ('Vallenato', 'Fusion Vallenato', 'vallenato electrónico'),
    'vallenato tropical': ('Vallenato', 'Fusion Vallenato', 'vallenato tropical'),

    ## Christian vallenato
    'vallenato cristiano': ('Vallenato', 'Christian Vallenato', 'vallenato cristiano'),
    'christian vallenato': ('Vallenato', 'Christian Vallenato', 'christian vallenato'),
    'vallenato gospel': ('Vallenato', 'Christian Vallenato', 'vallenato gospel'),

    ## Vallenato Festival
    'festival vallenato': ('Vallenato', 'Vallenato Festival', 'festival vallenato'),
    'vallenato festival': ('Vallenato', 'Vallenato Festival', 'vallenato festival'),
    'rey de reyes vallenato': ('Vallenato', 'Vallenato Festival', 'rey de reyes vallenato'),

    ## Vallenato lyrics / themes
    'vallenato social': ('Vallenato', 'Vallenato Lyrics / Themes', 'vallenato social'),
    'vallenato costumbrista': ('Vallenato', 'Vallenato Lyrics / Themes', 'vallenato costumbrista'),
    'vallenato folclórico': ('Vallenato', 'Vallenato Lyrics / Themes', 'vallenato folclórico'),
    'vallenato de protesta': ('Vallenato', 'Vallenato Lyrics / Themes', 'vallenato de protesta'),
}
