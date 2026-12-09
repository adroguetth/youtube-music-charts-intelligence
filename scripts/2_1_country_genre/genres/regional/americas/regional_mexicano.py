"""
Regional Mexicano
============================================================================
Mexican regional music: banda, norteño, corridos, mariachi, and ranchera.

Metadata
--------
MACRO       : "Regional Mexicano"
LEVEL       : "regional"
REGION      : "Americas"
COUNTRY     : "Mexico"
DIASPORA    : ["United States", "Spain", "Mexico", "Brazil", "Colombia"]
LANGUAGE    : ["Spanish", "Portuguese", "English"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Regional Mexicano" to the canonical (`Regional Mexicano`, canonical genre, original variant) tuple.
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
# REGIONAL MEXICANO — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Regional Mexican
    ###############################################################################

    ## General
    'regional mexicano': ('Regional Mexicano', 'Regional Mexicano', 'regional mexicano'),
    'mexican regional': ('Regional Mexicano', 'Mexican Regional', 'mexican regional'),
    'música regional mexicana': ('Regional Mexicano', 'Música Regional Mexicana', 'música regional mexicana'),
    'regional music mexicano': ('Regional Mexicano', 'Regional Music Mexicano', 'regional music mexicano'),

    ## Banda
    'banda': ('Regional Mexicano', 'Banda', 'banda'),
    'banda sinaloense': ('Regional Mexicano', 'Banda', 'banda sinaloense'),
    'banda music': ('Regional Mexicano', 'Banda', 'banda music'),
    'banda mexicana': ('Regional Mexicano', 'Banda', 'banda mexicana'),
    'banda de viento': ('Regional Mexicano', 'Banda', 'banda de viento'),
    'banda sinaloa': ('Regional Mexicano', 'Banda', 'banda sinaloa'),

    ## Norteño
    'norteño': ('Regional Mexicano', 'Norteño', 'norteño'),
    'musica norteña': ('Regional Mexicano', 'Norteño', 'musica norteña'),
    'norteño music': ('Regional Mexicano', 'Norteño', 'norteño music'),
    'norteño mexicano': ('Regional Mexicano', 'Norteño', 'norteño mexicano'),
    'norteño tradicional': ('Regional Mexicano', 'Norteño', 'norteño tradicional'),
    'norteño con acordeón': ('Regional Mexicano', 'Norteño', 'norteño con acordeón'),

    ## Corridos
    'corridos': ('Regional Mexicano', 'Corridos', 'corridos'),
    'corrido': ('Regional Mexicano', 'Corridos', 'corrido'),
    'corridos mexicanos': ('Regional Mexicano', 'Corridos', 'corridos mexicanos'),
    'corridos tradicionales': ('Regional Mexicano', 'Corridos', 'corridos tradicionales'),
    'corridos tumbados': ('Regional Mexicano', 'Corridos', 'corridos tumbados'),
    'tumbados': ('Regional Mexicano', 'Corridos', 'tumbados'),
    'corridos bélicos': ('Regional Mexicano', 'Corridos', 'corridos bélicos'),
    'corridos de la sierra': ('Regional Mexicano', 'Corridos', 'corridos de la sierra'),

    ## Mariachi / Ranchera
    'mariachi': ('Regional Mexicano', 'Mariachi / Ranchera', 'mariachi'),
    'mariachi music': ('Regional Mexicano', 'Mariachi / Ranchera', 'mariachi music'),
    'mariachi tradicional': ('Regional Mexicano', 'Mariachi / Ranchera', 'mariachi tradicional'),
    'mariachi moderno': ('Regional Mexicano', 'Mariachi / Ranchera', 'mariachi moderno'),
    'ranchera': ('Regional Mexicano', 'Mariachi / Ranchera', 'ranchera'),
    'rancheras': ('Regional Mexicano', 'Mariachi / Ranchera', 'rancheras'),
    'música ranchera': ('Regional Mexicano', 'Mariachi / Ranchera', 'música ranchera'),
    'ranchera mexicana': ('Regional Mexicano', 'Mariachi / Ranchera', 'ranchera mexicana'),

    ## Sierreño
    'sierreño': ('Regional Mexicano', 'Sierreño', 'sierreño'),
    'sierreño music': ('Regional Mexicano', 'Sierreño', 'sierreño music'),
    'sierreño mexicano': ('Regional Mexicano', 'Sierreño', 'sierreño mexicano'),
    'sierreño con guitarra': ('Regional Mexicano', 'Sierreño', 'sierreño con guitarra'),
    'sierreño con acordeón': ('Regional Mexicano', 'Sierreño', 'sierreño con acordeón'),
    'sierreño tradicional': ('Regional Mexicano', 'Sierreño', 'sierreño tradicional'),

    ## Duranguense
    'duranguense': ('Regional Mexicano', 'Duranguense', 'duranguense'),
    'musica duranguense': ('Regional Mexicano', 'Duranguense', 'musica duranguense'),
    'duranguense music': ('Regional Mexicano', 'Duranguense', 'duranguense music'),
    'duranguense de durango': ('Regional Mexicano', 'Duranguense', 'duranguense de durango'),
    'pasito duranguense': ('Regional Mexicano', 'Duranguense', 'pasito duranguense'),

    ## Grupero
    'grupero': ('Regional Mexicano', 'Grupero', 'grupero'),
    'musica grupera': ('Regional Mexicano', 'Grupero', 'musica grupera'),
    'grupero music': ('Regional Mexicano', 'Grupero', 'grupero music'),
    'grupero mexicano': ('Regional Mexicano', 'Grupero', 'grupero mexicano'),
    'grupero romántico': ('Regional Mexicano', 'Grupero', 'grupero romántico'),

    ## Tejano / Tex-Mex
    'tejano': ('Regional Mexicano', 'Tejano / Tex-Mex', 'tejano'),
    'tejano music': ('Regional Mexicano', 'Tejano / Tex-Mex', 'tejano music'),
    'tex mex': ('Regional Mexicano', 'Tejano / Tex-Mex', 'tex mex'),
    'tex-mex': ('Regional Mexicano', 'Tejano / Tex-Mex', 'tex-mex'),
    'texas mexicano': ('Regional Mexicano', 'Tejano / Tex-Mex', 'texas mexicano'),
    'conjunto tejano': ('Regional Mexicano', 'Tejano / Tex-Mex', 'conjunto tejano'),

    ## Tamborazo
    'tamborazo': ('Regional Mexicano', 'Tamborazo', 'tamborazo'),
    'tamborazo zacatecano': ('Regional Mexicano', 'Tamborazo', 'tamborazo zacatecano'),
    'tamborazo music': ('Regional Mexicano', 'Tamborazo', 'tamborazo music'),
    'tamborazo tradicional': ('Regional Mexicano', 'Tamborazo', 'tamborazo tradicional'),

    ## Tierra Caliente
    'tierra caliente': ('Regional Mexicano', 'Tierra Caliente', 'tierra caliente'),
    'musica de tierra caliente': ('Regional Mexicano', 'Tierra Caliente', 'musica de tierra caliente'),
    'calentana': ('Regional Mexicano', 'Tierra Caliente', 'calentana'),
    'musica calentana': ('Regional Mexicano', 'Tierra Caliente', 'musica calentana'),

    ## Other regional subgenres
    'huapango': ('Regional Mexicano', 'Other Regional Subgenres', 'huapango'),
    'son huasteco': ('Regional Mexicano', 'Other Regional Subgenres', 'son huasteco'),
    'son jarocho': ('Regional Mexicano', 'Other Regional Subgenres', 'son jarocho'),
    'jarocho': ('Regional Mexicano', 'Other Regional Subgenres', 'jarocho'),
    'son calentano': ('Regional Mexicano', 'Other Regional Subgenres', 'son calentano'),
    'son mexicano': ('Regional Mexicano', 'Other Regional Subgenres', 'son mexicano'),
    'abajeño': ('Regional Mexicano', 'Other Regional Subgenres', 'abajeño'),

    ## Contemporary fusions
    'regional mexicano urbano': ('Regional Mexicano', 'Contemporary Fusions', 'regional mexicano urbano'),
    'regional fusion': ('Regional Mexicano', 'Contemporary Fusions', 'regional fusion'),
    'regional mexicano pop': ('Regional Mexicano', 'Contemporary Fusions', 'regional mexicano pop'),
    'pop regional mexicano': ('Regional Mexicano', 'Contemporary Fusions', 'pop regional mexicano'),
    'regional mexicano rock': ('Regional Mexicano', 'Contemporary Fusions', 'regional mexicano rock'),
    'rock regional mexicano': ('Regional Mexicano', 'Contemporary Fusions', 'rock regional mexicano'),
    'regional mexicano trap': ('Regional Mexicano', 'Contemporary Fusions', 'regional mexicano trap'),
    'trap regional mexicano': ('Regional Mexicano', 'Contemporary Fusions', 'trap regional mexicano'),

    ## By era
    'regional mexicano clasico': ('Regional Mexicano', 'Regional Mexicano Clasico', 'regional mexicano clasico'),
    'regional mexicano tradicional': ('Regional Mexicano', 'Regional Mexicano Tradicional', 'regional mexicano tradicional'),
    'regional mexicano moderno': ('Regional Mexicano', 'Regional Mexicano Moderno', 'regional mexicano moderno'),
    'regional mexicano contemporáneo': ('Regional Mexicano', 'Regional Mexicano Contemporáneo', 'regional mexicano contemporáneo'),
    'regional mexicano nuevo': ('Regional Mexicano', 'Regional Mexicano Nuevo', 'regional mexicano nuevo'),

    ## Instrumental
    'regional mexicano instrumental': ('Regional Mexicano', 'Instrumental', 'regional mexicano instrumental'),
    'instrumental regional mexicano': ('Regional Mexicano', 'Instrumental', 'instrumental regional mexicano'),
    'musica de acordeon': ('Regional Mexicano', 'Instrumental', 'musica de acordeon'),
    'acordeon regional': ('Regional Mexicano', 'Instrumental', 'acordeon regional'),
}
