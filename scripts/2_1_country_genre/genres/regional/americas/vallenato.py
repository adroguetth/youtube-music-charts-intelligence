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
    'vallenato': ('Vallenato', 'Vallenato', 'vallenato'),
    'música vallenata': ('Vallenato', 'Vallenato', 'música vallenata'),
    'vallenato music': ('Vallenato', 'Vallenato', 'vallenato music'),
    'vallenato colombiano': ('Vallenato', 'Vallenato', 'vallenato colombiano'),
    'colombian vallenato': ('Vallenato', 'Vallenato', 'colombian vallenato'),
    'vallenato de colombia': ('Vallenato', 'Vallenato', 'vallenato de colombia'),

    ## Traditional vallenato
    'vallenato tradicional': ('Vallenato', 'Traditional Vallenato', 'vallenato tradicional'),
    'traditional vallenato': ('Vallenato', 'Traditional Vallenato', 'traditional vallenato'),
    'vallenato clásico': ('Vallenato', 'Traditional Vallenato', 'vallenato clásico'),
    'classic vallenato': ('Vallenato', 'Traditional Vallenato', 'classic vallenato'),
    'vallenato de la costa': ('Vallenato', 'Vallenato de la Costa', 'vallenato de la costa'),
    'vallenato costeño': ('Vallenato', 'Vallenato de la Costa', 'vallenato costeño'),
    'vallenato auténtico': ('Vallenato', 'Vallenato auténtico', 'vallenato auténtico'),

    ## Romantic vallenato
    'vallenato romántico': ('Vallenato', 'Vallenato Romántico', 'vallenato romántico'),
    'romantic vallenato': ('Vallenato', 'Vallenato Romántico', 'romantic vallenato'),
    'vallenato de amor': ('Vallenato', 'Vallenato Romántico', 'vallenato de amor'),
    'vallenato enamorado': ('Vallenato', 'Vallenato Romántico', 'vallenato enamorado'),
    'vallenato sentimental': ('Vallenato', 'Vallenato Romántico', 'vallenato sentimental'),

    ## Pop vallenato / Commercial vallenato
    'vallenato pop': ('Vallenato', 'Pop Vallenato', 'vallenato pop'),
    'pop vallenato': ('Vallenato', 'Pop Vallenato', 'pop vallenato'),
    'vallenato comercial': ('Vallenato', 'Pop Vallenato', 'vallenato comercial'),
    'commercial vallenato': ('Vallenato', 'Pop Vallenato', 'commercial vallenato'),
    'vallenato moderno': ('Vallenato', 'Pop Vallenato', 'vallenato moderno'),
    'modern vallenato': ('Vallenato', 'Pop Vallenato', 'modern vallenato'),
    'vallenato contemporáneo': ('Vallenato', 'Pop Vallenato', 'vallenato contemporáneo'),

    ## Vallenato with accordion
    'vallenato con acordeón': ('Vallenato', 'Vallenato con acordeón', 'vallenato con acordeón'),
    'vallenato acordeón': ('Vallenato', 'Vallenato con acordeón', 'vallenato acordeón'),
    'acordeón vallenato': ('Vallenato', 'Vallenato con acordeón', 'acordeón vallenato'),
    'vallenato de acordeoneros': ('Vallenato', 'Vallenato con acordeón', 'vallenato de acordeoneros'),
    'acordeon vallenato': ('Vallenato', 'Vallenato con acordeón', 'acordeon vallenato'),
    'vallenato instrumental': ('Vallenato', 'Vallenato con acordeón', 'vallenato instrumental'),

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
    'son vallenato': ('Vallenato', 'Son Vallenato', 'son vallenato'),
    'puya vallenata': ('Vallenato', 'Puya Vallenato', 'puya vallenata'),
    'puya': ('Vallenato', 'Puya Vallenato', 'puya'),
    'paseo vallenato tradicional': ('Vallenato', 'Paseo', 'paseo vallenato tradicional'),

    ## Vallenato by instrument
    'vallenato con caja': ('Vallenato', 'Vallenato con Caja', 'vallenato con caja'),
    'vallenato con guacharaca': ('Vallenato', 'Vallenato con Guacharaca', 'vallenato con guacharaca'),
    'vallenato con guitarra': ('Vallenato', 'Vallenato con Guitarra', 'vallenato con guitarra'),
    'vallenato con bajo': ('Vallenato', 'Vallenato con bajo', 'vallenato con bajo'),

    ## Vallenato by region
    'vallenato cesarense': ('Vallenato', 'Vallenato cesarense', 'vallenato cesarense'),
    'vallenato guajiro': ('Vallenato', 'Vallenato Guajiro', 'vallenato guajiro'),
    'vallenato samario': ('Vallenato', 'Vallenato Samario', 'vallenato samario'),
    'vallenato de la costa caribe': ('Vallenato', 'Vallenato de la Costa', 'vallenato de la costa caribe'),
    'vallenato del magdalena': ('Vallenato', 'Vallenato del Magdalena', 'vallenato del magdalena'),

    ## Vallenato by era
    'vallenato 80s': ('Vallenato', 'Vallenato 80s', 'vallenato 80s'),
    'vallenato 90s': ('Vallenato', 'Vallenato 90s', 'vallenato 90s'),
    'vallenato 2000s': ('Vallenato', 'Vallenato 2000s', 'vallenato 2000s'),
    'vallenato actual': ('Vallenato', 'Vallenato Actual', 'vallenato actual'),
    'vallenato nuevo': ('Vallenato', 'Vallenato Nuevo', 'vallenato nuevo'),
    'vallenato de antes': ('Vallenato', 'Vallenato de Antes', 'vallenato de antes'),

    ## Fusion vallenato
    'vallenato fusion': ('Vallenato', 'Fusion Vallenato', 'vallenato fusion'),
    'vallenato fusión': ('Vallenato', 'Fusion Vallenato', 'vallenato fusión'),
    'vallenato rock': ('Vallenato', 'Vallenato Rock', 'vallenato rock'),
    'rock vallenato': ('Vallenato', 'Vallenato Rock', 'rock vallenato'),
    'vallenato pop rock': ('Vallenato', 'Vallenato Rock Pop', 'vallenato pop rock'),
    'vallenato electrónico': ('Vallenato', 'Vallenato Electrónico', 'vallenato electrónico'),
    'vallenato tropical': ('Vallenato', 'Vallenato Tropical', 'vallenato tropical'),

    ## Christian vallenato
    'vallenato cristiano': ('Vallenato', 'Christian Vallenato', 'vallenato cristiano'),
    'christian vallenato': ('Vallenato', 'Christian Vallenato', 'christian vallenato'),
    'vallenato gospel': ('Vallenato', 'Christian Vallenato', 'vallenato gospel'),

    ## Vallenato Festival
    'festival vallenato': ('Vallenato', 'Vallenato Festival', 'festival vallenato'),
    'vallenato festival': ('Vallenato', 'Vallenato Festival', 'vallenato festival'),
    'rey de reyes vallenato': ('Vallenato', 'Vallenato Festival', 'rey de reyes vallenato'),

    ## Vallenato lyrics / themes
    'vallenato social': ('Vallenato', 'Vallenato Social', 'vallenato social'),
    'vallenato costumbrista': ('Vallenato', 'Vallenato Costumbrista', 'vallenato costumbrista'),
    'vallenato folclórico': ('Vallenato', 'Vallenato Folclórico', 'vallenato folclórico'),
    'vallenato de protesta': ('Vallenato', 'Vallenato de Protesta', 'vallenato de protesta'),
}
