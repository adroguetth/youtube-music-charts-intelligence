"""
Tropical/Salsa/Merengue/Bolero
============================================================================
Latin tropical ballroom styles: salsa, merengue, bolero, and related genres.

Metadata
--------
MACRO       : "Tropical/Salsa/Merengue/Bolero"
LEVEL       : "regional"
REGION      : "Americas"
COUNTRY     : "Cuba"
DIASPORA    : ["Cuba", "United States", "Spain", "Mexico", "Brazil", "Colombia"]
LANGUAGE    : ["Spanish", "Portuguese", "English"]
ERA         : "1920s–present"

Features
--------
- Maps aliases and spelling variants of "Tropical/Salsa/Merengue/Bolero" to the canonical (`Tropical/Salsa/Merengue/Bolero`, canonical genre, original variant) tuple.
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
# TROPICAL/SALSA/MERENGUE/BOLERO — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Tropical Music / Salsa / Merengue / Bolero
    ###############################################################################

    ## Salsa
    'salsa': ('Tropical/Salsa/Merengue/Bolero', 'Salsa', 'salsa'),
    'salsa music': ('Tropical/Salsa/Merengue/Bolero', 'Salsa', 'salsa music'),
    'salsa dura': ('Tropical/Salsa/Merengue/Bolero', 'Salsa', 'salsa dura'),
    'salsa romántica': ('Tropical/Salsa/Merengue/Bolero', 'Salsa', 'salsa romántica'),
    'salsa brava': ('Tropical/Salsa/Merengue/Bolero', 'Salsa', 'salsa brava'),
    'salsa gorda': ('Tropical/Salsa/Merengue/Bolero', 'Salsa', 'salsa gorda'),
    'salsa consciente': ('Tropical/Salsa/Merengue/Bolero', 'Salsa', 'salsa consciente'),
    'salsa tradicional': ('Tropical/Salsa/Merengue/Bolero', 'Salsa', 'salsa tradicional'),
    'salsa clásica': ('Tropical/Salsa/Merengue/Bolero', 'Salsa', 'salsa clásica'),
    'salsa cubana': ('Tropical/Salsa/Merengue/Bolero', 'Salsa', 'salsa cubana'),
    'salsa puertorriqueña': ('Tropical/Salsa/Merengue/Bolero', 'Salsa', 'salsa puertorriqueña'),
    'salsa neoyorquina': ('Tropical/Salsa/Merengue/Bolero', 'Salsa', 'salsa neoyorquina'),
    'salsa colombiana': ('Tropical/Salsa/Merengue/Bolero', 'Salsa', 'salsa colombiana'),
    'salsa venezolana': ('Tropical/Salsa/Merengue/Bolero', 'Salsa', 'salsa venezolana'),

    ## Merengue
    'merengue': ('Tropical/Salsa/Merengue/Bolero', 'Merengue', 'merengue'),
    'merengue dominicano': ('Tropical/Salsa/Merengue/Bolero', 'Merengue', 'merengue dominicano'),
    'merengue típico': ('Tropical/Salsa/Merengue/Bolero', 'Merengue', 'merengue típico'),
    'merengue de orquesta': ('Tropical/Salsa/Merengue/Bolero', 'Merengue', 'merengue de orquesta'),
    'merengue callejero': ('Tropical/Salsa/Merengue/Bolero', 'Merengue', 'merengue callejero'),
    'merengue mambo': ('Tropical/Salsa/Merengue/Bolero', 'Merengue', 'merengue mambo'),
    'merengue fusión': ('Tropical/Salsa/Merengue/Bolero', 'Merengue', 'merengue fusión'),
    'merengue electrónico': ('Tropical/Salsa/Merengue/Bolero', 'Merengue', 'merengue electrónico'),
    'merengue moderno': ('Tropical/Salsa/Merengue/Bolero', 'Merengue', 'merengue moderno'),
    'merengue clásico': ('Tropical/Salsa/Merengue/Bolero', 'Merengue', 'merengue clásico'),
    'perico ripiao': ('Tropical/Salsa/Merengue/Bolero', 'Merengue', 'perico ripiao'),
    'merengue con acordeón': ('Tropical/Salsa/Merengue/Bolero', 'Merengue', 'merengue con acordeón'),

    ## Bolero
    'bolero': ('Tropical/Salsa/Merengue/Bolero', 'Bolero', 'bolero'),
    'bolero music': ('Tropical/Salsa/Merengue/Bolero', 'Bolero', 'bolero music'),
    'bolero romántico': ('Tropical/Salsa/Merengue/Bolero', 'Bolero', 'bolero romántico'),
    'bolero clásico': ('Tropical/Salsa/Merengue/Bolero', 'Bolero', 'bolero clásico'),
    'bolero tradicional': ('Tropical/Salsa/Merengue/Bolero', 'Bolero', 'bolero tradicional'),
    'bolero cubano': ('Tropical/Salsa/Merengue/Bolero', 'Bolero', 'bolero cubano'),
    'bolero mexicano': ('Tropical/Salsa/Merengue/Bolero', 'Bolero', 'bolero mexicano'),
    'bolero puertorriqueño': ('Tropical/Salsa/Merengue/Bolero', 'Bolero', 'bolero puertorriqueño'),
    'bolero con guitarra': ('Tropical/Salsa/Merengue/Bolero', 'Bolero', 'bolero con guitarra'),
    'bolero con piano': ('Tropical/Salsa/Merengue/Bolero', 'Bolero', 'bolero con piano'),
    'bolero instrumental': ('Tropical/Salsa/Merengue/Bolero', 'Bolero', 'bolero instrumental'),
    'bolero moderno': ('Tropical/Salsa/Merengue/Bolero', 'Bolero', 'bolero moderno'),

    ## General Tropical Music
    'tropical': ('Tropical/Salsa/Merengue/Bolero', 'General Tropical Music', 'tropical'),
    'música tropical': ('Tropical/Salsa/Merengue/Bolero', 'General Tropical Music', 'música tropical'),
    'tropical music': ('Tropical/Salsa/Merengue/Bolero', 'General Tropical Music', 'tropical music'),
    'tropical latina': ('Tropical/Salsa/Merengue/Bolero', 'General Tropical Music', 'tropical latina'),
    'ritmos tropicales': ('Tropical/Salsa/Merengue/Bolero', 'General Tropical Music', 'ritmos tropicales'),

    ## Son Cubano
    'son cubano': ('Tropical/Salsa/Merengue/Bolero', 'Son Cubano', 'son cubano'),
    'son': ('Tropical/Salsa/Merengue/Bolero', 'Son Cubano', 'son'),
    'son montuno': ('Tropical/Salsa/Merengue/Bolero', 'Son Cubano', 'son montuno'),
    'son tradicional': ('Tropical/Salsa/Merengue/Bolero', 'Son Cubano', 'son tradicional'),
    'son oriental': ('Tropical/Salsa/Merengue/Bolero', 'Son Cubano', 'son oriental'),

    ## Timba
    'timba': ('Tropical/Salsa/Merengue/Bolero', 'Timba', 'timba'),
    'timba cubana': ('Tropical/Salsa/Merengue/Bolero', 'Timba', 'timba cubana'),
    'timba music': ('Tropical/Salsa/Merengue/Bolero', 'Timba', 'timba music'),
    'timba moderna': ('Tropical/Salsa/Merengue/Bolero', 'Timba', 'timba moderna'),

    ## Mambo
    'mambo': ('Tropical/Salsa/Merengue/Bolero', 'Mambo', 'mambo'),
    'mambo cubano': ('Tropical/Salsa/Merengue/Bolero', 'Mambo', 'mambo cubano'),
    'mambo music': ('Tropical/Salsa/Merengue/Bolero', 'Mambo', 'mambo music'),
    'mambo clásico': ('Tropical/Salsa/Merengue/Bolero', 'Mambo', 'mambo clásico'),

    ## Cha cha cha
    'cha cha cha': ('Tropical/Salsa/Merengue/Bolero', 'Cha Cha Cha', 'cha cha cha'),
    'chachachá': ('Tropical/Salsa/Merengue/Bolero', 'Cha Cha Cha', 'chachachá'),
    'cha cha cubano': ('Tropical/Salsa/Merengue/Bolero', 'Cha Cha Cha', 'cha cha cubano'),

    ## Guaracha
    'guaracha': ('Tropical/Salsa/Merengue/Bolero', 'Guaracha', 'guaracha'),
    'guaracha cubana': ('Tropical/Salsa/Merengue/Bolero', 'Guaracha', 'guaracha cubana'),
    'guaracha tradicional': ('Tropical/Salsa/Merengue/Bolero', 'Guaracha', 'guaracha tradicional'),

    ## Rumba
    'rumba': ('Tropical/Salsa/Merengue/Bolero', 'Rumba', 'rumba'),
    'rumba cubana': ('Tropical/Salsa/Merengue/Bolero', 'Rumba', 'rumba cubana'),

    ## Porro
    'porro': ('Tropical/Salsa/Merengue/Bolero', 'Porro', 'porro'),
    'porro colombiano': ('Tropical/Salsa/Merengue/Bolero', 'Porro', 'porro colombiano'),
    'porro tradicional': ('Tropical/Salsa/Merengue/Bolero', 'Porro', 'porro tradicional'),
    'porro costeño': ('Tropical/Salsa/Merengue/Bolero', 'Porro', 'porro costeño'),

    ## Festejo / Landó (Peru)
    'festejo': ('Tropical/Salsa/Merengue/Bolero', 'Festejo / Landó (Peru)', 'festejo'),
    'festejo peruano': ('Tropical/Salsa/Merengue/Bolero', 'Festejo / Landó (Peru)', 'festejo peruano'),
    'landó': ('Tropical/Salsa/Merengue/Bolero', 'Festejo / Landó (Peru)', 'landó'),
    'landó peruano': ('Tropical/Salsa/Merengue/Bolero', 'Festejo / Landó (Peru)', 'landó peruano'),

    ## Bomba / Plena (Puerto Rico)
    'bomba': ('Tropical/Salsa/Merengue/Bolero', 'Bomba / Plena (Puerto Rico)', 'bomba'),
    'bomba puertorriqueña': ('Tropical/Salsa/Merengue/Bolero', 'Bomba / Plena (Puerto Rico)', 'bomba puertorriqueña'),
    'plena': ('Tropical/Salsa/Merengue/Bolero', 'Bomba / Plena (Puerto Rico)', 'plena'),
    'plena puertorriqueña': ('Tropical/Salsa/Merengue/Bolero', 'Bomba / Plena (Puerto Rico)', 'plena puertorriqueña'),

    ## Compás / Méringue (Haiti)
    'compas': ('Tropical/Salsa/Merengue/Bolero', 'Compás / Méringue (Haiti)', 'compas'),
    'compas haitiano': ('Tropical/Salsa/Merengue/Bolero', 'Compás / Méringue (Haiti)', 'compas haitiano'),
    'méringue': ('Tropical/Salsa/Merengue/Bolero', 'Compás / Méringue (Haiti)', 'méringue'),

    ## Tropical fusions
    'tropical fusion': ('Tropical/Salsa/Merengue/Bolero', 'Tropical Fusions', 'tropical fusion'),
    'tropical pop': ('Tropical/Salsa/Merengue/Bolero', 'Tropical Fusions', 'tropical pop'),
    'pop tropical': ('Tropical/Salsa/Merengue/Bolero', 'Tropical Fusions', 'pop tropical'),
    'tropical rock': ('Tropical/Salsa/Merengue/Bolero', 'Tropical Fusions', 'tropical rock'),
    'rock tropical': ('Tropical/Salsa/Merengue/Bolero', 'Tropical Fusions', 'rock tropical'),
    'tropical electronica': ('Tropical/Salsa/Merengue/Bolero', 'Tropical Fusions', 'tropical electronica'),

    ## By era
    'tropical clasico': ('Tropical/Salsa/Merengue/Bolero', 'Tropical Clasico', 'tropical clasico'),
    'tropical 80s': ('Tropical/Salsa/Merengue/Bolero', 'Tropical 80s', 'tropical 80s'),
    'tropical 90s': ('Tropical/Salsa/Merengue/Bolero', 'Tropical 90s', 'tropical 90s'),
    'tropical moderno': ('Tropical/Salsa/Merengue/Bolero', 'Tropical Moderno', 'tropical moderno'),
    'tropical contemporáneo': ('Tropical/Salsa/Merengue/Bolero', 'Tropical Contemporáneo', 'tropical contemporáneo'),
}
