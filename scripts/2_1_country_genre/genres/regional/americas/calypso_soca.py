"""
Calypso / Soca
============================================================================
Trinidadian calypso, soca, and Eastern Caribbean carnival music.

Metadata
--------
MACRO       : "Calypso / Soca"
LEVEL       : "regional"
REGION      : "Americas"
COUNTRY     : "Trinidad and Tobago"
DIASPORA    : ["Trinidad and Tobago", "United States", "Spain", "Mexico", "Brazil",
                "Colombia"]
LANGUAGE    : ["Spanish", "Portuguese", "English"]
ERA         : "1900s–present"

Features
--------
- Maps aliases and spelling variants of "Calypso / Soca" to the canonical (`Calypso / Soca`, canonical genre, original variant) tuple.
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
# CALYPSO / SOCA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Calypso / Soca (Caribbean)
    ###############################################################################

    ## Calypso
    'calypso': ('Calypso / Soca', 'Calypso', 'calypso'),
    'calypso music': ('Calypso / Soca', 'Calypso', 'calypso music'),
    'calypso caribeño': ('Calypso / Soca', 'Calypso', 'calypso caribeño'),
    'calypso tradicional': ('Calypso / Soca', 'Calypso', 'calypso tradicional'),
    'traditional calypso': ('Calypso / Soca', 'Calypso', 'traditional calypso'),
    'calypso trinidad': ('Calypso / Soca', 'Calypso', 'calypso trinidad'),
    'soca': ('Calypso / Soca', 'Calypso', 'soca'),
    'soca music': ('Calypso / Soca', 'Calypso', 'soca music'),
    'soca caribeña': ('Calypso / Soca', 'Calypso', 'soca caribeña'),
    'soca trinidad': ('Calypso / Soca', 'Calypso', 'soca trinidad'),

    ## Classic soca
    'soca clásica': ('Calypso / Soca', 'Classic Soca', 'soca clásica'),
    'classic soca': ('Calypso / Soca', 'Classic Soca', 'classic soca'),
    'soca tradicional': ('Calypso / Soca', 'Classic Soca', 'soca tradicional'),
    'old school soca': ('Calypso / Soca', 'Classic Soca', 'old school soca'),

    ## Power soca
    'power soca': ('Calypso / Soca', 'Power Soca', 'power soca'),
    'power soca music': ('Calypso / Soca', 'Power Soca', 'power soca music'),
    'soca power': ('Calypso / Soca', 'Power Soca', 'soca power'),

    ## Groovy soca
    'groovy soca': ('Calypso / Soca', 'Groovy Soca', 'groovy soca'),
    'groove soca': ('Calypso / Soca', 'Groovy Soca', 'groove soca'),
    'soca groovy': ('Calypso / Soca', 'Groovy Soca', 'soca groovy'),

    ## Chutney soca
    'chutney soca': ('Calypso / Soca', 'Chutney Soca', 'chutney soca'),
    'soca chutney': ('Calypso / Soca', 'Chutney Soca', 'soca chutney'),
    'chutney soca fusion': ('Calypso / Soca', 'Chutney Soca', 'chutney soca fusion'),

    ## Rapso
    'rapso': ('Calypso / Soca', 'Rapso', 'rapso'),
    'rapso music': ('Calypso / Soca', 'Rapso', 'rapso music'),
    'rapso trinidad': ('Calypso / Soca', 'Rapso', 'rapso trinidad'),

    ## Extempo
    'extempo': ('Calypso / Soca', 'Extempo', 'extempo'),
    'extempo calypso': ('Calypso / Soca', 'Extempo', 'extempo calypso'),
    'calypso extempo': ('Calypso / Soca', 'Extempo', 'calypso extempo'),

    ## Parang soca
    'parang soca': ('Calypso / Soca', 'Parang Soca', 'parang soca'),
    'soca parang': ('Calypso / Soca', 'Parang Soca', 'soca parang'),
    'parang soca music': ('Calypso / Soca', 'Parang Soca', 'parang soca music'),

    ## Bouyon soca (Dominica)
    'bouyon soca': ('Calypso / Soca', 'Bouyon Soca (Dominica)', 'bouyon soca'),
    'bouyon': ('Calypso / Soca', 'Bouyon Soca (Dominica)', 'bouyon'),
    'bouyon music': ('Calypso / Soca', 'Bouyon Soca (Dominica)', 'bouyon music'),
    'bouyon soca dominica': ('Calypso / Soca', 'Bouyon Soca (Dominica)', 'bouyon soca dominica'),
    'dominica bouyon': ('Calypso / Soca', 'Bouyon Soca (Dominica)', 'dominica bouyon'),

    ## Modern / Contemporary soca
    'soca moderna': ('Calypso / Soca', 'Modern / Contemporary Soca', 'soca moderna'),
    'modern soca': ('Calypso / Soca', 'Modern / Contemporary Soca', 'modern soca'),
    'soca contemporánea': ('Calypso / Soca', 'Modern / Contemporary Soca', 'soca contemporánea'),
    'contemporary soca': ('Calypso / Soca', 'Modern / Contemporary Soca', 'contemporary soca'),

    ## Soca fusions
    'soca fusion': ('Calypso / Soca', 'Soca Fusions', 'soca fusion'),
    'soca fusión': ('Calypso / Soca', 'Soca Fusions', 'soca fusión'),
    'soca pop': ('Calypso / Soca', 'Soca Fusions', 'soca pop'),
    'pop soca': ('Calypso / Soca', 'Soca Fusions', 'pop soca'),
    'soca reggae': ('Calypso / Soca', 'Soca Fusions', 'soca reggae'),
    'reggae soca': ('Calypso / Soca', 'Soca Fusions', 'reggae soca'),
    'soca dancehall': ('Calypso / Soca', 'Soca Fusions', 'soca dancehall'),
    'dancehall soca': ('Calypso / Soca', 'Soca Fusions', 'dancehall soca'),

    ## Soca by region
    'soca trinitaria': ('Calypso / Soca', 'Soca By Region', 'soca trinitaria'),
    'trinidad soca': ('Calypso / Soca', 'Soca By Region', 'trinidad soca'),
    'soca tobago': ('Calypso / Soca', 'Soca By Region', 'soca tobago'),
    'soca barbados': ('Calypso / Soca', 'Soca By Region', 'soca barbados'),
    'soca grenada': ('Calypso / Soca', 'Soca By Region', 'soca grenada'),
    'soca san vicente': ('Calypso / Soca', 'Soca By Region', 'soca san vicente'),
    'soca caribe oriental': ('Calypso / Soca', 'Soca By Region', 'soca caribe oriental'),

    ## Calypso by era
    'calypso 50s': ('Calypso / Soca', 'Calypso By Era', 'calypso 50s'),
    'calypso 60s': ('Calypso / Soca', 'Calypso By Era', 'calypso 60s'),
    'calypso 70s': ('Calypso / Soca', 'Calypso By Era', 'calypso 70s'),
    'calypso 80s': ('Calypso / Soca', 'Calypso By Era', 'calypso 80s'),
    'calypso moderno': ('Calypso / Soca', 'Calypso By Era', 'calypso moderno'),

    ## Carnival / Festival
    'carnival soca': ('Calypso / Soca', 'Carnival / Festival', 'carnival soca'),
    'soca carnival': ('Calypso / Soca', 'Carnival / Festival', 'soca carnival'),
    'road march': ('Calypso / Soca', 'Carnival / Festival', 'road march'),
    'soca road march': ('Calypso / Soca', 'Carnival / Festival', 'soca road march'),
    'carnival calypso': ('Calypso / Soca', 'Carnival / Festival', 'carnival calypso'),
}
