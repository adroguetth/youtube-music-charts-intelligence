"""
Brazilian Regional
============================================================================
Brazilian regional styles such as sertanejo, forró, axé, pagode, and MPB-adjacent scenes.

Metadata
--------
MACRO       : "Brazilian Regional"
LEVEL       : "regional"
REGION      : "Americas"
COUNTRY     : "Brazil"
DIASPORA    : ["United States", "Spain", "Mexico", "Brazil", "Colombia"]
LANGUAGE    : ["Spanish", "Portuguese", "English"]
ERA         : "1950s–present"

Features
--------
- Maps aliases and spelling variants of "Brazilian Regional" to the canonical (`Brazilian Regional`, canonical genre, original variant) tuple.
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
# BRAZILIAN REGIONAL — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Brazilian Regional (Sertanejo, Forró, Axé, Pagode, etc.)
    ###############################################################################
    # NOTE: "Funk Brasileiro" is NOT included in this block.
    # It has its own dedicated macro-genre ("Funk Brasileiro") to maintain
    # the distinction between regional acoustic/traditional music and
    # urban/electronic funk from Rio and São Paulo.

    ## General Sertanejo
    'sertanejo': ('Brazilian Regional', 'General Sertanejo', 'sertanejo'),
    'música sertaneja': ('Brazilian Regional', 'General Sertanejo', 'música sertaneja'),
    'sertanejo music': ('Brazilian Regional', 'General Sertanejo', 'sertanejo music'),
    'sertanejo brasileiro': ('Brazilian Regional', 'General Sertanejo', 'sertanejo brasileiro'),
    'brazilian sertanejo': ('Brazilian Regional', 'General Sertanejo', 'brazilian sertanejo'),
    'sertanejo contemporâneo': ('Brazilian Regional', 'General Sertanejo', 'sertanejo contemporâneo'),

    ## Sertanejo raiz / Traditional
    'sertanejo raiz': ('Brazilian Regional', 'Sertanejo Raiz / Traditional', 'sertanejo raiz'),
    'sertanejo tradicional': ('Brazilian Regional', 'Sertanejo Raiz / Traditional', 'sertanejo tradicional'),
    'traditional sertanejo': ('Brazilian Regional', 'Sertanejo Raiz / Traditional', 'traditional sertanejo'),
    'sertanejo raíz': ('Brazilian Regional', 'Sertanejo Raiz / Traditional', 'sertanejo raíz'),
    'sertanejo clássico': ('Brazilian Regional', 'Sertanejo Raiz / Traditional', 'sertanejo clássico'),
    'classic sertanejo': ('Brazilian Regional', 'Sertanejo Raiz / Traditional', 'classic sertanejo'),
    'sertanejo antigo': ('Brazilian Regional', 'Sertanejo Raiz / Traditional', 'sertanejo antigo'),
    'old school sertanejo': ('Brazilian Regional', 'Sertanejo Raiz / Traditional', 'old school sertanejo'),

    ## Sertanejo universitário
    'sertanejo universitário': ('Brazilian Regional', 'Sertanejo Universitário', 'sertanejo universitário'),
    'sertanejo universitaria': ('Brazilian Regional', 'Sertanejo Universitário', 'sertanejo universitaria'),
    'university sertanejo': ('Brazilian Regional', 'Sertanejo Universitário', 'university sertanejo'),
    'sertanejo jovem': ('Brazilian Regional', 'Sertanejo Universitário', 'sertanejo jovem'),
    'young sertanejo': ('Brazilian Regional', 'Sertanejo Universitário', 'young sertanejo'),
    'sertanejo moderno': ('Brazilian Regional', 'Sertanejo Universitário', 'sertanejo moderno'),
    'modern sertanejo': ('Brazilian Regional', 'Sertanejo Universitário', 'modern sertanejo'),

    ## Romantic sertanejo
    'sertanejo romântico': ('Brazilian Regional', 'Romantic Sertanejo', 'sertanejo romântico'),
    'romantic sertanejo': ('Brazilian Regional', 'Romantic Sertanejo', 'romantic sertanejo'),
    'sertanejo de amor': ('Brazilian Regional', 'Romantic Sertanejo', 'sertanejo de amor'),
    'sertanejo apaixonado': ('Brazilian Regional', 'Romantic Sertanejo', 'sertanejo apaixonado'),

    ## Sertanejo pop / Comercial
    'sertanejo pop': ('Brazilian Regional', 'Sertanejo Pop / Comercial', 'sertanejo pop'),
    'pop sertanejo': ('Brazilian Regional', 'Sertanejo Pop / Comercial', 'pop sertanejo'),
    'sertanejo comercial': ('Brazilian Regional', 'Sertanejo Pop / Comercial', 'sertanejo comercial'),
    'commercial sertanejo': ('Brazilian Regional', 'Sertanejo Pop / Comercial', 'commercial sertanejo'),
    'sertanejo mainstream': ('Brazilian Regional', 'Sertanejo Pop / Comercial', 'sertanejo mainstream'),

    ## Sertanejo by region
    'sertanejo goiano': ('Brazilian Regional', 'Sertanejo By Region', 'sertanejo goiano'),
    'goiano sertanejo': ('Brazilian Regional', 'Sertanejo By Region', 'goiano sertanejo'),
    'sertanejo paulista': ('Brazilian Regional', 'Sertanejo By Region', 'sertanejo paulista'),
    'paulista sertanejo': ('Brazilian Regional', 'Sertanejo By Region', 'paulista sertanejo'),
    'sertanejo mineiro': ('Brazilian Regional', 'Sertanejo By Region', 'sertanejo mineiro'),
    'mineiro sertanejo': ('Brazilian Regional', 'Sertanejo By Region', 'mineiro sertanejo'),
    'sertanejo mato-grossense': ('Brazilian Regional', 'Sertanejo By Region', 'sertanejo mato-grossense'),

    ## Sertanejo by era
    'sertanejo 80s': ('Brazilian Regional', 'Sertanejo By Era', 'sertanejo 80s'),
    'sertanejo 90s': ('Brazilian Regional', 'Sertanejo By Era', 'sertanejo 90s'),
    'sertanejo 2000s': ('Brazilian Regional', 'Sertanejo By Era', 'sertanejo 2000s'),
    'sertanejo 2010s': ('Brazilian Regional', 'Sertanejo By Era', 'sertanejo 2010s'),
    'sertanejo 2020s': ('Brazilian Regional', 'Sertanejo By Era', 'sertanejo 2020s'),
    'sertanejo atual': ('Brazilian Regional', 'Sertanejo By Era', 'sertanejo atual'),
    'current sertanejo': ('Brazilian Regional', 'Sertanejo By Era', 'current sertanejo'),

    ## Sertanejo subgenres
    'feminejo': ('Brazilian Regional', 'Sertanejo Subgenres', 'feminejo'),
    'sertanejo feminino': ('Brazilian Regional', 'Sertanejo Subgenres', 'sertanejo feminino'),
    'female sertanejo': ('Brazilian Regional', 'Sertanejo Subgenres', 'female sertanejo'),
    'sertanejo mulheres': ('Brazilian Regional', 'Sertanejo Subgenres', 'sertanejo mulheres'),
    'sertanejo gospel': ('Brazilian Regional', 'Sertanejo Subgenres', 'sertanejo gospel'),
    'gospel sertanejo': ('Brazilian Regional', 'Sertanejo Subgenres', 'gospel sertanejo'),
    'sertanejo cristão': ('Brazilian Regional', 'Sertanejo Subgenres', 'sertanejo cristão'),
    'sertanejo instrumental': ('Brazilian Regional', 'Sertanejo Subgenres', 'sertanejo instrumental'),
    'instrumental sertanejo': ('Brazilian Regional', 'Sertanejo Subgenres', 'instrumental sertanejo'),
    'dupla sertaneja': ('Brazilian Regional', 'Sertanejo Subgenres', 'dupla sertaneja'),
    'sertanejo dupla': ('Brazilian Regional', 'Sertanejo Subgenres', 'sertanejo dupla'),
    'duplas sertanejas': ('Brazilian Regional', 'Sertanejo Subgenres', 'duplas sertanejas'),

    ## Música caipira / Viola
    'música caipira': ('Brazilian Regional', 'Música Caipira / Viola', 'música caipira'),
    'caipira': ('Brazilian Regional', 'Música Caipira / Viola', 'caipira'),
    'musica caipira': ('Brazilian Regional', 'Música Caipira / Viola', 'musica caipira'),
    'caipira music': ('Brazilian Regional', 'Música Caipira / Viola', 'caipira music'),
    'sertanejo caipira': ('Brazilian Regional', 'Música Caipira / Viola', 'sertanejo caipira'),
    'moda caipira': ('Brazilian Regional', 'Música Caipira / Viola', 'moda caipira'),
    'moda de viola': ('Brazilian Regional', 'Música Caipira / Viola', 'moda de viola'),
    'sertanejo com viola': ('Brazilian Regional', 'Música Caipira / Viola', 'sertanejo com viola'),
    'sertanejo de viola': ('Brazilian Regional', 'Música Caipira / Viola', 'sertanejo de viola'),
    'viola sertaneja': ('Brazilian Regional', 'Música Caipira / Viola', 'viola sertaneja'),
    'sertanejo acústico': ('Brazilian Regional', 'Música Caipira / Viola', 'sertanejo acústico'),
    'acoustic sertanejo': ('Brazilian Regional', 'Música Caipira / Viola', 'acoustic sertanejo'),
    'sertanejo viola caipira': ('Brazilian Regional', 'Música Caipira / Viola', 'sertanejo viola caipira'),
    'viola caipira': ('Brazilian Regional', 'Música Caipira / Viola', 'viola caipira'),
    'violeiro': ('Brazilian Regional', 'Música Caipira / Viola', 'violeiro'),
    'violeiros': ('Brazilian Regional', 'Música Caipira / Viola', 'violeiros'),

    ## Arrocha / Pisadinha / Piseiro
    'arrocha': ('Brazilian Regional', 'Arrocha / Pisadinha / Piseiro', 'arrocha'),
    'arrocha sertanejo': ('Brazilian Regional', 'Arrocha / Pisadinha / Piseiro', 'arrocha sertanejo'),
    'sertanejo arrocha': ('Brazilian Regional', 'Arrocha / Pisadinha / Piseiro', 'sertanejo arrocha'),
    'arrocha romântico': ('Brazilian Regional', 'Arrocha / Pisadinha / Piseiro', 'arrocha romântico'),
    'piseiro': ('Brazilian Regional', 'Arrocha / Pisadinha / Piseiro', 'piseiro'),
    'pisadinha': ('Brazilian Regional', 'Arrocha / Pisadinha / Piseiro', 'pisadinha'),
    'pisadinha baiana': ('Brazilian Regional', 'Arrocha / Pisadinha / Piseiro', 'pisadinha baiana'),
    'piseiro romântico': ('Brazilian Regional', 'Arrocha / Pisadinha / Piseiro', 'piseiro romântico'),

    ## Fusion sertanejo
    'sertanejo fusion': ('Brazilian Regional', 'Fusion Sertanejo', 'sertanejo fusion'),
    'sertanejo fusão': ('Brazilian Regional', 'Fusion Sertanejo', 'sertanejo fusão'),
    'sertanejo rock': ('Brazilian Regional', 'Fusion Sertanejo', 'sertanejo rock'),
    'rock sertanejo': ('Brazilian Regional', 'Fusion Sertanejo', 'rock sertanejo'),
    'sertanejo eletrônico': ('Brazilian Regional', 'Fusion Sertanejo', 'sertanejo eletrônico'),
    'eletrônico sertanejo': ('Brazilian Regional', 'Fusion Sertanejo', 'eletrônico sertanejo'),
    'sertanejo reggae': ('Brazilian Regional', 'Fusion Sertanejo', 'sertanejo reggae'),
    'reggae sertanejo': ('Brazilian Regional', 'Fusion Sertanejo', 'reggae sertanejo'),

    ## Forró
    'forro': ('Brazilian Regional', 'Forró', 'forro'),
    'forró': ('Brazilian Regional', 'Forró', 'forró'),
    'forro tradicional': ('Brazilian Regional', 'Forró', 'forro tradicional'),
    'forro eletronico': ('Brazilian Regional', 'Forró', 'forro eletronico'),
    'forro eletrônico': ('Brazilian Regional', 'Forró', 'forro eletrônico'),
    'forro universitario': ('Brazilian Regional', 'Forró', 'forro universitario'),
    'forro universitário': ('Brazilian Regional', 'Forró', 'forro universitário'),
    'forro de vaquejada': ('Brazilian Regional', 'Forró', 'forro de vaquejada'),

    ## Axé / Pagode / Samba
    'axe': ('Brazilian Regional', 'Axé / Pagode / Samba', 'axe'),
    'axé': ('Brazilian Regional', 'Axé / Pagode / Samba', 'axé'),
    'pagode': ('Brazilian Regional', 'Axé / Pagode / Samba', 'pagode'),
    'pagode baiano': ('Brazilian Regional', 'Axé / Pagode / Samba', 'pagode baiano'),
    'pagode romantico': ('Brazilian Regional', 'Axé / Pagode / Samba', 'pagode romantico'),
    'samba': ('Brazilian Regional', 'Axé / Pagode / Samba', 'samba'),
    'samba enredo': ('Brazilian Regional', 'Axé / Pagode / Samba', 'samba enredo'),
    'samba de raiz': ('Brazilian Regional', 'Axé / Pagode / Samba', 'samba de raiz'),
    'samba rock': ('Brazilian Regional', 'Axé / Pagode / Samba', 'samba rock'),

    ## MPB / Bossa Nova / Choro
    'mpb': ('Brazilian Regional', 'MPB / Bossa Nova / Choro', 'mpb'),
    'musica popular brasileira': ('Brazilian Regional', 'MPB / Bossa Nova / Choro', 'musica popular brasileira'),
    'bossa nova': ('Brazilian Regional', 'MPB / Bossa Nova / Choro', 'bossa nova'),
    'choro': ('Brazilian Regional', 'MPB / Bossa Nova / Choro', 'choro'),
    'chorinho': ('Brazilian Regional', 'MPB / Bossa Nova / Choro', 'chorinho'),

    ## Brega / Tecnobrega / Tecnomelody
    'brega': ('Brazilian Regional', 'Brega / Tecnobrega / Tecnomelody', 'brega'),
    'brega romantico': ('Brazilian Regional', 'Brega / Tecnobrega / Tecnomelody', 'brega romantico'),
    'tecnobrega': ('Brazilian Regional', 'Brega / Tecnobrega / Tecnomelody', 'tecnobrega'),
    'tecnomelody': ('Brazilian Regional', 'Brega / Tecnobrega / Tecnomelody', 'tecnomelody'),
    'melody': ('Brazilian Regional', 'Brega / Tecnobrega / Tecnomelody', 'melody'),

    ## Modão / Raiz
    'modao': ('Brazilian Regional', 'Modão / Raiz', 'modao'),
    'modão': ('Brazilian Regional', 'Modão / Raiz', 'modão'),
    'moda sertaneja': ('Brazilian Regional', 'Modão / Raiz', 'moda sertaneja'),
    'sertanejo de raiz': ('Brazilian Regional', 'Modão / Raiz', 'sertanejo de raiz'),
}
