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
    'flamenco': ('Flamenco / Copla', 'Flamenco', 'flamenco'),
    'cante flamenco': ('Flamenco / Copla', 'Flamenco', 'cante flamenco'),
    'toque flamenco': ('Flamenco / Copla', 'Flamenco', 'toque flamenco'),
    'baile flamenco': ('Flamenco / Copla', 'Flamenco', 'baile flamenco'),
    'flamenco clásico': ('Flamenco / Copla', 'Flamenco Clásico', 'flamenco clásico'),
    'flamenco tradicional': ('Flamenco / Copla', 'Flamenco Clásico', 'flamenco tradicional'),
    'flamenco ortodoxo': ('Flamenco / Copla', 'Flamenco Ortodoxo', 'flamenco ortodoxo'),
    'flamenco puro': ('Flamenco / Copla', 'Flamenco Puro', 'flamenco puro'),
    'flamenco moderno': ('Flamenco / Copla', 'Flamenco / Copla', 'flamenco moderno'),
    'nuevo flamenco': ('Flamenco / Copla', 'Nuevo Flamenco', 'nuevo flamenco'),
    'flamenco contemporáneo': ('Flamenco / Copla', 'Nuevo Flamenco', 'flamenco contemporáneo'),
    'flamenco fusión': ('Flamenco / Copla', 'Flamenco Fusión', 'flamenco fusión'),
    'flamenco pop': ('Flamenco / Copla', 'Flamenco Pop', 'flamenco pop'),
    'flamenco rock': ('Flamenco / Copla', 'Flamenco Rock', 'flamenco rock'),
    'flamenco jazz': ('Flamenco / Copla', 'Flamenco Jazz', 'flamenco jazz'),
    'flamenco electrónico': ('Flamenco / Copla', 'Flamenco Electrónico', 'flamenco electrónico'),
    'flamenco chill': ('Flamenco / Copla', 'Flamenco Chill', 'flamenco chill'),
    'flamenco latino': ('Flamenco / Copla', 'Flamenco Latino', 'flamenco latino'),
    'copla': ('Flamenco / Copla', 'Copla', 'copla'),
    'canción española': ('Flamenco / Copla', 'Copla Española', 'canción española'),
    'copla andaluza': ('Flamenco / Copla', 'Copla Andaluza', 'copla andaluza'),
    'copla tradicional': ('Flamenco / Copla', 'Copla Clásica', 'copla tradicional'),
    'copla moderna': ('Flamenco / Copla', 'Copla Moderna', 'copla moderna'),
    'copla fusión': ('Flamenco / Copla', 'Copla Fusión', 'copla fusión'),
    'copla pop': ('Flamenco / Copla', 'Copla Pop', 'copla pop'),
    'jota': ('Flamenco / Copla', 'Jota', 'jota'),
    'pasodoble': ('Flamenco / Copla', 'Pasodoble', 'pasodoble'),
    'pasodoble flamenco': ('Flamenco / Copla', 'Pasodoble', 'pasodoble flamenco'),
    'sevillanas': ('Flamenco / Copla', 'Sevillanas', 'sevillanas'),
    'sevillanas flamencas': ('Flamenco / Copla', 'Sevillanas Flamencas', 'sevillanas flamencas'),
    'rumba flamenca': ('Flamenco / Copla', 'Rumba Flamenca', 'rumba flamenca'),
    'rumba catalana': ('Flamenco / Copla', 'Rumba Catalana', 'rumba catalana'),
    'rumba gitana': ('Flamenco / Copla', 'Rumba Gitana', 'rumba gitana'),
    'tanguillos': ('Flamenco / Copla', 'Tanguillos', 'tanguillos'),
    'alegrías': ('Flamenco / Copla', 'Alegrías', 'alegrías'),
    'bulerías': ('Flamenco / Copla', 'Bulerías', 'bulerías'),
    'soleá': ('Flamenco / Copla', 'Soleá', 'soleá'),
    'seguiriya': ('Flamenco / Copla', 'Seguiriya', 'seguiriya'),
    'fandango': ('Flamenco / Copla', 'Fandango', 'fandango'),
    'granaína': ('Flamenco / Copla', 'Granaína', 'granaína'),
    'cartagenera': ('Flamenco / Copla', 'Cartagenera', 'cartagenera'),
    'media granaína': ('Flamenco / Copla', 'Media Granaína', 'media granaína'),
    'guajira': ('Flamenco / Copla', 'Guajira', 'guajira'),
    'colombiana': ('Flamenco / Copla', 'Colombiana', 'colombiana'),
    'verdiales': ('Flamenco / Copla', 'Verdiales', 'verdiales'),
    'malagueña': ('Flamenco / Copla', 'Malagueña', 'malagueña'),
    'taranto': ('Flamenco / Copla', 'Taranta', 'taranto'),
    'taranta': ('Flamenco / Copla', 'Taranta', 'taranta'),
    'minera': ('Flamenco / Copla', 'Minera', 'minera'),
    'levantica': ('Flamenco / Copla', 'Levantina', 'levantica'),
    'saeta': ('Flamenco / Copla', 'Śaeta', 'saeta'),
    'fado flamenco': ('Flamenco / Copla', 'Fado Flamenco', 'fado flamenco'),  # fusion with Portugal
    'portuguese flamenco': ('Flamenco / Copla', 'Portuguese Flamenco', 'portuguese flamenco'),
}
