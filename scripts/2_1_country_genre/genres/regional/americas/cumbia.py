"""
Cumbia
============================================================================
Colombian cumbia and its pan-Latin regional and digital derivatives.

Metadata
--------
MACRO       : "Cumbia"
LEVEL       : "regional"
REGION      : "Americas"
COUNTRY     : "Colombia"
DIASPORA    : ["United States", "Spain", "Mexico", "Brazil", "Colombia"]
LANGUAGE    : ["Spanish", "Portuguese", "English"]
ERA         : "1940s–present"

Features
--------
- Maps aliases and spelling variants of "Cumbia" to the canonical (`Cumbia`, canonical genre, original variant) tuple.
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
# CUMBIA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Cumbia
    ###############################################################################

    ## General Cumbia
    'cumbia': ('Cumbia', 'General Cumbia', 'cumbia'),
    'cumbia music': ('Cumbia', 'General Cumbia', 'cumbia music'),
    'música cumbia': ('Cumbia', 'General Cumbia', 'música cumbia'),

    ## Colombian cumbia (traditional)
    'cumbia colombiana': ('Cumbia', 'Colombian Cumbia (Traditional)', 'cumbia colombiana'),
    'colombian cumbia': ('Cumbia', 'Colombian Cumbia (Traditional)', 'colombian cumbia'),
    'cumbia tradicional': ('Cumbia', 'Colombian Cumbia (Traditional)', 'cumbia tradicional'),
    'traditional cumbia': ('Cumbia', 'Colombian Cumbia (Traditional)', 'traditional cumbia'),
    'cumbia clásica': ('Cumbia', 'Colombian Cumbia (Traditional)', 'cumbia clásica'),
    'cumbia original': ('Cumbia', 'Colombian Cumbia (Traditional)', 'cumbia original'),
    'cumbia de Colombia': ('Cumbia', 'cumbia de Colombia', 'cumbia de Colombia'),

    ## Cumbia villera (Argentina)
    'cumbia villera': ('Cumbia', 'Cumbia Villera (Argentina)', 'cumbia villera'),
    'villera': ('Cumbia', 'Cumbia Villera (Argentina)', 'villera'),
    'cumbia argentina': ('Cumbia', 'Cumbia Villera (Argentina)', 'cumbia argentina'),
    'argentine cumbia': ('Cumbia', 'Cumbia Villera (Argentina)', 'argentine cumbia'),
    'cumbia villera argentina': ('Cumbia', 'Cumbia Villera (Argentina)', 'cumbia villera argentina'),

    ## Andean / Peruvian cumbia
    'cumbia andina': ('Cumbia', 'Andean / Peruvian Cumbia', 'cumbia andina'),
    'andean cumbia': ('Cumbia', 'Andean / Peruvian Cumbia', 'andean cumbia'),
    'cumbia peruana': ('Cumbia', 'Andean / Peruvian Cumbia', 'cumbia peruana'),
    'peruvian cumbia': ('Cumbia', 'Andean / Peruvian Cumbia', 'peruvian cumbia'),
    'cumbia andina peruana': ('Cumbia', 'Andean / Peruvian Cumbia', 'cumbia andina peruana'),
    'chicha': ('Cumbia', 'Andean / Peruvian Cumbia', 'chicha'),
    'chicha peruana': ('Cumbia', 'Andean / Peruvian Cumbia', 'chicha peruana'),

    ## Mexican / Sonidera cumbia
    'cumbia mexicana': ('Cumbia', 'Mexican / Sonidera Cumbia', 'cumbia mexicana'),
    'mexican cumbia': ('Cumbia', 'Mexican / Sonidera Cumbia', 'mexican cumbia'),
    'cumbia sonidera': ('Cumbia', 'Mexican / Sonidera Cumbia', 'cumbia sonidera'),
    'sonidera': ('Cumbia', 'Mexican / Sonidera Cumbia', 'sonidera'),
    'cumbia sonidero': ('Cumbia', 'Mexican / Sonidera Cumbia', 'cumbia sonidero'),
    'cumbia de México': ('Cumbia', 'cumbia de México', 'cumbia de México'),

    ## Tecnocumbia
    'tecnocumbia': ('Cumbia', 'Tecnocumbia', 'tecnocumbia'),
    'tecno cumbia': ('Cumbia', 'Tecnocumbia', 'tecno cumbia'),
    'techno cumbia': ('Cumbia', 'Tecnocumbia', 'techno cumbia'),
    'cumbia electrónica': ('Cumbia', 'Tecnocumbia', 'cumbia electrónica'),
    'electronic cumbia': ('Cumbia', 'Tecnocumbia', 'electronic cumbia'),

    ## Cumbia pop
    'cumbia pop': ('Cumbia', 'Cumbia Pop', 'cumbia pop'),
    'pop cumbia': ('Cumbia', 'Cumbia Pop', 'pop cumbia'),
    'cumbia pop latina': ('Cumbia', 'Cumbia Pop', 'cumbia pop latina'),
    'cumbia comercial': ('Cumbia', 'Cumbia Pop', 'cumbia comercial'),

    ## Santa Fe cumbia
    'cumbia santafesina': ('Cumbia', 'Santa Fe Cumbia', 'cumbia santafesina'),
    'santafesina': ('Cumbia', 'Santa Fe Cumbia', 'santafesina'),
    'cumbia de santa fe': ('Cumbia', 'Santa Fe Cumbia', 'cumbia de santa fe'),

    ## Slowed cumbia
    'cumbia rebajada': ('Cumbia', 'Slowed Cumbia', 'cumbia rebajada'),
    'rebajada': ('Cumbia', 'Slowed Cumbia', 'rebajada'),
    'cumbia slowed': ('Cumbia', 'Slowed Cumbia', 'cumbia slowed'),
    'cumbia chopped': ('Cumbia', 'Slowed Cumbia', 'cumbia chopped'),

    ## Psychedelic cumbia / Chicha
    'cumbia psicodélica': ('Cumbia', 'Psychedelic Cumbia / Chicha', 'cumbia psicodélica'),
    'psychedelic cumbia': ('Cumbia', 'Psychedelic Cumbia / Chicha', 'psychedelic cumbia'),
    'cumbia chicha': ('Cumbia', 'Psychedelic Cumbia / Chicha', 'cumbia chicha'),

    ## Tropical cumbia
    'cumbia tropical': ('Cumbia', 'Tropical Cumbia', 'cumbia tropical'),
    'tropical cumbia': ('Cumbia', 'Tropical Cumbia', 'tropical cumbia'),
    'cumbia tropical latina': ('Cumbia', 'Tropical Cumbia', 'cumbia tropical latina'),

    ## Cumbia by additional regions
    'cumbia boliviana': ('Cumbia', 'Cumbia By Additional Regions', 'cumbia boliviana'),
    'bolivian cumbia': ('Cumbia', 'Cumbia By Additional Regions', 'bolivian cumbia'),
    'cumbia chilena': ('Cumbia', 'Cumbia By Additional Regions', 'cumbia chilena'),
    'chilean cumbia': ('Cumbia', 'Cumbia By Additional Regions', 'chilean cumbia'),
    'cumbia ecuatoriana': ('Cumbia', 'Cumbia By Additional Regions', 'cumbia ecuatoriana'),
    'ecuadorian cumbia': ('Cumbia', 'Cumbia By Additional Regions', 'ecuadorian cumbia'),
    'cumbia paraguaya': ('Cumbia', 'Cumbia By Additional Regions', 'cumbia paraguaya'),
    'paraguayan cumbia': ('Cumbia', 'Cumbia By Additional Regions', 'paraguayan cumbia'),
    'cumbia uruguaya': ('Cumbia', 'Cumbia By Additional Regions', 'cumbia uruguaya'),
    'uruguayan cumbia': ('Cumbia', 'Cumbia By Additional Regions', 'uruguayan cumbia'),
    'cumbia venezolana': ('Cumbia', 'Cumbia By Additional Regions', 'cumbia venezolana'),
    'venezuelan cumbia': ('Cumbia', 'Cumbia By Additional Regions', 'venezuelan cumbia'),

    ## Fusion cumbia
    'cumbia fusion': ('Cumbia', 'Fusion Cumbia', 'cumbia fusion'),
    'cumbia fusión': ('Cumbia', 'Fusion Cumbia', 'cumbia fusión'),
    'cumbia rock': ('Cumbia', 'Fusion Cumbia', 'cumbia rock'),
    'rock cumbia': ('Cumbia', 'Fusion Cumbia', 'rock cumbia'),
    'cumbia reggae': ('Cumbia', 'Fusion Cumbia', 'cumbia reggae'),
    'reggae cumbia': ('Cumbia', 'Fusion Cumbia', 'reggae cumbia'),
    'cumbia ska': ('Cumbia', 'Fusion Cumbia', 'cumbia ska'),
    'ska cumbia': ('Cumbia', 'Fusion Cumbia', 'ska cumbia'),

    ## Instrumental cumbia
    'cumbia instrumental': ('Cumbia', 'Instrumental Cumbia', 'cumbia instrumental'),
    'instrumental cumbia': ('Cumbia', 'Instrumental Cumbia', 'instrumental cumbia'),

    ## Romantic cumbia
    'cumbia romántica': ('Cumbia', 'Romantic Cumbia', 'cumbia romántica'),
    'romantic cumbia': ('Cumbia', 'Romantic Cumbia', 'romantic cumbia'),

    ## Cumbia by era
    'cumbia 80s': ('Cumbia', 'Cumbia By Era', 'cumbia 80s'),
    'cumbia 90s': ('Cumbia', 'Cumbia By Era', 'cumbia 90s'),
    'cumbia 2000s': ('Cumbia', 'Cumbia By Era', 'cumbia 2000s'),
    'cumbia actual': ('Cumbia', 'Cumbia By Era', 'cumbia actual'),
    'modern cumbia': ('Cumbia', 'Cumbia By Era', 'modern cumbia'),

    ## Underground / Alternative cumbia
    'cumbia underground': ('Cumbia', 'Underground / Alternative Cumbia', 'cumbia underground'),
    'underground cumbia': ('Cumbia', 'Underground / Alternative Cumbia', 'underground cumbia'),
    'cumbia alternativa': ('Cumbia', 'Underground / Alternative Cumbia', 'cumbia alternativa'),
    'alternative cumbia': ('Cumbia', 'Underground / Alternative Cumbia', 'alternative cumbia'),
}
