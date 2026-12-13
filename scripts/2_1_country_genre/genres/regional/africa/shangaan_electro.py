"""
Shangaan Electro
============================================================================
South African electronic dance genre originating in Limpopo, rooted in
traditional Shangaan/Tsonga music and characterized by accelerated tempos.

Metadata
--------
MACRO       : "Shangaan Electro"
LEVEL       : "regional"
REGION      : "Africa"
COUNTRY     : "South Africa"
DIASPORA    : ["South Africa", "Mozambique", "Zimbabwe", "United Kingdom",
               "Germany", "France", "Japan"]
LANGUAGE    : ["Shangaan", "Tsonga", "English"]
ERA         : "2000s–present"

Features
--------
- Maps aliases and synonyms of "shangaan electro" and associated scenes
  (shangaan electro, electro shangaan, tsonga electro, xitsonga electro).
- Includes subgenres: classic shangaan electro, modern shangaan electro,
  wedding shangaan electro, shangaan electro remix.
- Accepted aliases: "Electronic/Dance" (when the AI returns the generic
  macro), "Afro-soul" (when the AI prioritizes the African root),
  "Amapiano" (when the AI confuses the South African scene).
- Normalizes variants in English, Shangaan/Tsonga, and Spanish.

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
- **Classification**: regional (Southern Africa), not local, because its
  scene and influence cross South Africa, Mozambique, Zimbabwe, and the
  diaspora (UK, Germany, France, Japan). Although the country of origin is
  South Africa, it shares an ecosystem with Amapiano, Kwaito, and Gqom.
- **Aliases**: if the AI returns "Electronic/Dance" for a South African
  shangaan electro artist, it is accepted as an alias (see
  SUBGENRE_ALIASES). If it returns "Amapiano", it is also accepted
  (South African scene). If it returns "Afro-soul", it is accepted as an
  alias.
- **Multi-country**: in the six-country phase, this macro activates when
  `country == "South Africa"` (or Mozambique/Zimbabwe) or when the AI
  returns it explicitly. If the artist is from another Southern African
  country, it is remapped to that country's regional macro (Amapiano,
  Kwaito) via REGIONAL_MACROS.
- **Excludes**: Amapiano, Kwaito, Gqom. They are sibling macros in the
  South African scene, not Shangaan Electro subgenres.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# SHANGAAN ELECTRO — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # SHANGAAN ELECTRO (South Africa / Mozambique)
    ###############################################################################

    ## Shangaan Electro General (English / Tsonga)
    'shangaan electro': ('Shangaan Electro', 'Shangaan Electro', 'shangaan electro'),
    'shangaan electronic': ('Shangaan Electro', 'Shangaan Electro General (English / Tsonga)', 'shangaan electronic'),
    'shangaan beats': ('Shangaan Electro', 'Shangaan Electro General (English / Tsonga)', 'shangaan beats'),
    'tsonga electro': ('Shangaan Electro', 'Shangaan Electro Classic', 'tsonga electro'),
    'shangaan-electro': ('Shangaan Electro', 'Shangaan Electro Classic', 'shangaan-electro'),
    'electro shangaan': ('Shangaan Electro', 'Shangaan Electro Classic', 'electro shangaan'),
    'xitsonga electro': ('Shangaan Electro', 'Shangaan Electro Classic', 'xitsonga electro'),
    'electro tsonga': ('Shangaan Electro', 'Shangaan Electro Classic', 'electro tsonga'),
    'shangaan electro clasico': ('Shangaan Electro', 'Shangaan Electro Classic', 'shangaan electro clasico'),
    'classic shangaan electro': ('Shangaan Electro', 'Shangaan Electro Classic', 'classic shangaan electro'),
    'shangaan electro tradicional': ('Shangaan Electro', 'Shangaan Electro Classic', 'shangaan electro tradicional'),
    'shangaan electro moderno': ('Shangaan Electro', 'Shangaan Electro Moderno', 'shangaan electro moderno'),
    'modern shangaan electro': ('Shangaan Electro', 'Shangaan Electro Moderno', 'modern shangaan electro'),
    'shangaan electro contemporaneo': ('Shangaan Electro', 'Shangaan Electro Moderno', 'shangaan electro contemporaneo'),
    'shangaan electro de boda': ('Shangaan Electro', 'Shangaan Electro de Boda', 'shangaan electro de boda'),
    'wedding shangaan electro': ('Shangaan Electro', 'Shangaan Electro de Boda', 'wedding shangaan electro'),
    'shangaan electro nupcial': ('Shangaan Electro', 'Shangaan Electro de Boda', 'shangaan electro nupcial'),
    'shangaan electro remix': ('Shangaan Electro', 'Shangaan Electro Remix', 'shangaan electro remix'),
    'shangaan remix': ('Shangaan Electro', 'Shangaan Electro Remix', 'shangaan remix'),
    'electro shangaan remix': ('Shangaan Electro', 'Shangaan Electro Remix', 'electro shangaan remix'),
    'shangaan electro sudafricano': ('Shangaan Electro', 'Shangaan Electro Classic', 'shangaan electro sudafricano'),
    'sudafrican shangaan electro': ('Shangaan Electro', 'Shangaan Electro Classic', 'sudafrican shangaan electro'),
    'shangaan electro sud-africain': ('Shangaan Electro', 'Shangaan Electro Classic', 'shangaan electro sud-africain'),

    ## Subgenres
    'shangaan electro classic': ('Shangaan Electro', 'Shangaan Electro Classic', 'shangaan electro classic'),
    'shangaan electro modern': ('Shangaan Electro', 'Shangaan Electro Modern', 'shangaan electro modern'),
    'shangaan dance': ('Shangaan Electro', 'Shangaan Dance', 'shangaan dance'),

    ## Fusion
    'shangaan electro pop': ('Shangaan Electro', 'Shangaan Electro Pop', 'shangaan electro pop'),
    'shangaan electro house': ('Shangaan Electro', 'Shangaan Electro House', 'shangaan electro house'),

    ## By region
    'johannesburg shangaan': ('Shangaan Electro', 'Johannesburg Shangaan', 'johannesburg shangaan'),
    'maputo shangaan': ('Shangaan Electro', 'Maputo Shangaan', 'maputo shangaan'),
    'limpopo shangaan': ('Shangaan Electro', 'Limpopo Shangaan', 'limpopo shangaan'),

    ## In Tsonga
    'mintirho ya shangaan': ('Shangaan Electro', 'Mintirho ya Shangaan', 'mintirho ya shangaan'),
    'xibelani dance music': ('Shangaan Electro', 'Xibelani Dance Music', 'xibelani dance music'),
}
