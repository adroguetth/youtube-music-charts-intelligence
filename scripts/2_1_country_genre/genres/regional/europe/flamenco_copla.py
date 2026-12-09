"""
Flamenco / Copla
============================================================================
Spanish flamenco, copla, and related Andalusian and popular traditions.

Metadata
--------
MACRO       : "Flamenco / Copla"
LEVEL       : "regional"
REGION      : "Europe"
COUNTRY     : "Spain"
DIASPORA    : ["United Kingdom", "Germany", "France", "Spain", "Italy"]
LANGUAGE    : ["Spanish"]
ERA         : "1800s–present"

Features
--------
- Maps aliases and spelling variants of "Flamenco / Copla" to the canonical (`Flamenco / Copla`, canonical genre, original variant) tuple.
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
- **Classification**: regional (Europe) because the scene's influence crosses national borders and diaspora communities.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# FLAMENCO / COPLA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Spain and Portugal (Flamenco / Copla)
    ###############################################################################

    ## Flamenco / Copla (Spain and Portugal)
    'flamenco': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'flamenco'),
    'cante flamenco': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'cante flamenco'),
    'toque flamenco': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'toque flamenco'),
    'baile flamenco': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'baile flamenco'),
    'flamenco clásico': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'flamenco clásico'),
    'flamenco tradicional': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'flamenco tradicional'),
    'flamenco ortodoxo': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'flamenco ortodoxo'),
    'flamenco puro': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'flamenco puro'),
    'flamenco moderno': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'flamenco moderno'),
    'nuevo flamenco': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'nuevo flamenco'),
    'flamenco contemporáneo': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'flamenco contemporáneo'),
    'flamenco fusión': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'flamenco fusión'),
    'flamenco pop': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'flamenco pop'),
    'flamenco rock': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'flamenco rock'),
    'flamenco jazz': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'flamenco jazz'),
    'flamenco electrónico': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'flamenco electrónico'),
    'flamenco chill': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'flamenco chill'),
    'flamenco latino': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'flamenco latino'),
    'copla': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'copla'),
    'canción española': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'canción española'),
    'copla andaluza': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'copla andaluza'),
    'copla tradicional': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'copla tradicional'),
    'copla moderna': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'copla moderna'),
    'copla fusión': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'copla fusión'),
    'copla pop': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'copla pop'),
    'jota': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'jota'),
    'pasodoble': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'pasodoble'),
    'pasodoble flamenco': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'pasodoble flamenco'),
    'sevillanas': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'sevillanas'),
    'sevillanas flamencas': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'sevillanas flamencas'),
    'rumba flamenca': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'rumba flamenca'),
    'rumba catalana': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'rumba catalana'),
    'rumba gitana': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'rumba gitana'),
    'tanguillos': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'tanguillos'),
    'alegrías': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'alegrías'),
    'bulerías': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'bulerías'),
    'soleá': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'soleá'),
    'seguiriya': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'seguiriya'),
    'fandango': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'fandango'),
    'granaína': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'granaína'),
    'cartagenera': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'cartagenera'),
    'media granaína': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'media granaína'),
    'guajira': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'guajira'),
    'colombiana': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'colombiana'),
    'verdiales': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'verdiales'),
    'malagueña': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'malagueña'),
    'taranto': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'taranto'),
    'taranta': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'taranta'),
    'minera': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'minera'),
    'levantica': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'levantica'),
    'saeta': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'saeta'),
    'fado flamenco': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'fado flamenco'),  # fusion with Portugal
    'portuguese flamenco': ('Flamenco / Copla', 'Flamenco / Copla (Spain and Portugal)', 'portuguese flamenco'),
}
