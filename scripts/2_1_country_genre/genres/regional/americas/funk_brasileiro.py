"""
Funk Brasileiro
============================================================================
Brazilian funk, funk carioca, and São Paulo/Rio urban electronic variants.

Metadata
--------
MACRO       : "Funk Brasileiro"
LEVEL       : "regional"
REGION      : "Americas"
COUNTRY     : "Brazil"
DIASPORA    : ["United States", "Spain", "Mexico", "Brazil", "Colombia"]
LANGUAGE    : ["Spanish", "Portuguese", "English"]
ERA         : "1980s–present"

Features
--------
- Maps aliases and spelling variants of "Funk Brasileiro" to the canonical (`Funk Brasileiro`, canonical genre, original variant) tuple.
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
# FUNK BRASILEIRO — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Funk Brasileiro
    ###############################################################################

    ## General Brazilian Funk
    'funk brasileiro': ('Funk Brasileiro', 'General Brazilian Funk', 'funk brasileiro'),
    'brazilian funk': ('Funk Brasileiro', 'General Brazilian Funk', 'brazilian funk'),
    'funk br': ('Funk Brasileiro', 'General Brazilian Funk', 'funk br'),
    'funk nacional': ('Funk Brasileiro', 'General Brazilian Funk', 'funk nacional'),
    'funk do brasil': ('Funk Brasileiro', 'General Brazilian Funk', 'funk do brasil'),
    'funk carioca': ('Funk Brasileiro', 'General Brazilian Funk', 'funk carioca'),
    'funk brasileño': ('Funk Brasileiro', 'General Brazilian Funk', 'funk brasileño'),

    ## Funk carioca / Favela funk
    'carioca funk': ('Funk Brasileiro', 'Funk Carioca / Favela Funk', 'carioca funk'),
    'favela funk': ('Funk Brasileiro', 'Funk Carioca / Favela Funk', 'favela funk'),
    'funk do rio': ('Funk Brasileiro', 'Funk Carioca / Favela Funk', 'funk do rio'),
    'funk do rio de janeiro': ('Funk Brasileiro', 'Funk Carioca / Favela Funk', 'funk do rio de janeiro'),
    'funk carioca tradicional': ('Funk Brasileiro', 'Funk Carioca / Favela Funk', 'funk carioca tradicional'),

    ## Ostentação funk
    'funk ostentação': ('Funk Brasileiro', 'Ostentação Funk', 'funk ostentação'),
    'ostentação funk': ('Funk Brasileiro', 'Ostentação Funk', 'ostentação funk'),
    'funk ostentacao': ('Funk Brasileiro', 'Ostentação Funk', 'funk ostentacao'),
    'funk de luxo': ('Funk Brasileiro', 'Ostentação Funk', 'funk de luxo'),
    'luxury funk': ('Funk Brasileiro', 'Ostentação Funk', 'luxury funk'),

    ## Conscious funk
    'funk consciente': ('Funk Brasileiro', 'Conscious Funk', 'funk consciente'),
    'conscious funk': ('Funk Brasileiro', 'Conscious Funk', 'conscious funk'),
    'funk de mensagem': ('Funk Brasileiro', 'Conscious Funk', 'funk de mensagem'),
    'funk com consciência': ('Funk Brasileiro', 'Conscious Funk', 'funk com consciência'),
    'funk social': ('Funk Brasileiro', 'Conscious Funk', 'funk social'),

    ## Funk melody
    'funk melody': ('Funk Brasileiro', 'Funk Melody', 'funk melody'),
    'melody funk': ('Funk Brasileiro', 'Funk Melody', 'melody funk'),
    'funk romântico': ('Funk Brasileiro', 'Funk Melody', 'funk romântico'),
    'romantic funk': ('Funk Brasileiro', 'Funk Melody', 'romantic funk'),
    'funk melody romântico': ('Funk Brasileiro', 'Funk Melody', 'funk melody romântico'),

    ## Proibidão funk
    'funk proibidão': ('Funk Brasileiro', 'Proibidão Funk', 'funk proibidão'),
    'proibidão': ('Funk Brasileiro', 'Proibidão Funk', 'proibidão'),
    'funk proibido': ('Funk Brasileiro', 'Proibidão Funk', 'funk proibido'),
    'proibidao funk': ('Funk Brasileiro', 'Proibidão Funk', 'proibidao funk'),

    ## Brega funk
    'brega funk': ('Funk Brasileiro', 'Brega Funk', 'brega funk'),
    'funk brega': ('Funk Brasileiro', 'Brega Funk', 'funk brega'),
    'brega-funk': ('Funk Brasileiro', 'Brega Funk', 'brega-funk'),
    'brega funk brasileiro': ('Funk Brasileiro', 'Brega Funk', 'brega funk brasileiro'),

    ## Funk 150 BPM
    'funk 150 bpm': ('Funk Brasileiro', 'Funk 150 BPM', 'funk 150 bpm'),
    '150 bpm funk': ('Funk Brasileiro', 'Funk 150 BPM', '150 bpm funk'),
    'funk 150': ('Funk Brasileiro', 'Funk 150 BPM', 'funk 150'),
    'funk de 150': ('Funk Brasileiro', 'Funk 150 BPM', 'funk de 150'),

    ## Funk mandelão
    'funk mandelão': ('Funk Brasileiro', 'Funk Mandelão', 'funk mandelão'),
    'mandelão': ('Funk Brasileiro', 'Funk Mandelão', 'mandelão'),
    'funk mandelao': ('Funk Brasileiro', 'Funk Mandelão', 'funk mandelao'),
    'mandelao funk': ('Funk Brasileiro', 'Funk Mandelão', 'mandelao funk'),
    'funk pesado': ('Funk Brasileiro', 'Funk Mandelão', 'funk pesado'),
    'heavy funk': ('Funk Brasileiro', 'Funk Mandelão', 'heavy funk'),

    ## Paulista funk
    'funk paulista': ('Funk Brasileiro', 'Paulista Funk', 'funk paulista'),
    'paulista funk': ('Funk Brasileiro', 'Paulista Funk', 'paulista funk'),
    'funk de são paulo': ('Funk Brasileiro', 'Paulista Funk', 'funk de são paulo'),
    'funk sp': ('Funk Brasileiro', 'Paulista Funk', 'funk sp'),
    'funk 012': ('Funk Brasileiro', 'Paulista Funk', 'funk 012'),

    ## Funk with trap
    'funk com trap': ('Funk Brasileiro', 'Funk with Trap', 'funk com trap'),
    'funk trap': ('Funk Brasileiro', 'Funk with Trap', 'funk trap'),
    'trap funk': ('Funk Brasileiro', 'Funk with Trap', 'trap funk'),
    'funk trap brasileiro': ('Funk Brasileiro', 'Funk with Trap', 'funk trap brasileiro'),
    'trap brasileiro': ('Funk Brasileiro', 'Funk with Trap', 'trap brasileiro'),

    ## Funk by era
    'funk 90s': ('Funk Brasileiro', 'Funk By Era', 'funk 90s'),
    'funk anos 90': ('Funk Brasileiro', 'Funk By Era', 'funk anos 90'),
    'funk 2000s': ('Funk Brasileiro', 'Funk By Era', 'funk 2000s'),
    'funk anos 2000': ('Funk Brasileiro', 'Funk By Era', 'funk anos 2000'),
    'funk 2010s': ('Funk Brasileiro', 'Funk By Era', 'funk 2010s'),
    'funk atual': ('Funk Brasileiro', 'Funk By Era', 'funk atual'),

    ## Funk fusion
    'funk fusion': ('Funk Brasileiro', 'Funk Fusion', 'funk fusion'),
    'funk fusão': ('Funk Brasileiro', 'Funk Fusion', 'funk fusão'),
    'funk rock': ('Funk Brasileiro', 'Funk Fusion', 'funk rock'),
    'rock funk': ('Funk Brasileiro', 'Funk Fusion', 'rock funk'),
    'funk pop': ('Funk Brasileiro', 'Funk Fusion', 'funk pop'),
    'pop funk': ('Funk Brasileiro', 'Funk Fusion', 'pop funk'),
    'funk eletrônico': ('Funk Brasileiro', 'Funk Fusion', 'funk eletrônico'),
    'eletrônico funk': ('Funk Brasileiro', 'Funk Fusion', 'eletrônico funk'),

    ## Instrumental funk
    'funk instrumental': ('Funk Brasileiro', 'Instrumental Funk', 'funk instrumental'),
    'instrumental funk': ('Funk Brasileiro', 'Instrumental Funk', 'instrumental funk'),
    'batidão': ('Funk Brasileiro', 'Instrumental Funk', 'batidão'),
    'batidão funk': ('Funk Brasileiro', 'Instrumental Funk', 'batidão funk'),

    ## Regional variations
    'funk de comunidade': ('Funk Brasileiro', 'Regional Variations', 'funk de comunidade'),
    'funk da quebrada': ('Funk Brasileiro', 'Regional Variations', 'funk da quebrada'),
    'funk da favela': ('Funk Brasileiro', 'Regional Variations', 'funk da favela'),
    'funk de rua': ('Funk Brasileiro', 'Regional Variations', 'funk de rua'),

    ## Passinho
    'passinho': ('Funk Brasileiro', 'Passinho', 'passinho'),
    'passinho funk': ('Funk Brasileiro', 'Passinho', 'passinho funk'),
    'passinho do malafaia': ('Funk Brasileiro', 'Passinho', 'passinho do malafaia'),

    ## Female funk
    'funk feminino': ('Funk Brasileiro', 'Female Funk', 'funk feminino'),
    'female funk': ('Funk Brasileiro', 'Female Funk', 'female funk'),
    'funk das minas': ('Funk Brasileiro', 'Female Funk', 'funk das minas'),

    ## Funk putaria
    'funk putaria': ('Funk Brasileiro', 'Funk Putaria', 'funk putaria'),
    'putaria funk': ('Funk Brasileiro', 'Funk Putaria', 'putaria funk'),
    'funk putero': ('Funk Brasileiro', 'Funk Putaria', 'funk putero'),

    ## University funk
    'funk de faculdade': ('Funk Brasileiro', 'University Funk', 'funk de faculdade'),
    'university funk': ('Funk Brasileiro', 'University Funk', 'university funk'),

    ## Funk gospel
    'funk gospel': ('Funk Brasileiro', 'Funk Gospel', 'funk gospel'),
    'gospel funk': ('Funk Brasileiro', 'Funk Gospel', 'gospel funk'),
    'funk cristão': ('Funk Brasileiro', 'Funk Gospel', 'funk cristão'),

    ## Old school / Classic funk
    'funk antigo': ('Funk Brasileiro', 'Old School / Classic Funk', 'funk antigo'),
    'old school funk brasileiro': ('Funk Brasileiro', 'Old School / Classic Funk', 'old school funk brasileiro'),
    'funk clássico': ('Funk Brasileiro', 'Old School / Classic Funk', 'funk clássico'),
    'classic brazilian funk': ('Funk Brasileiro', 'Old School / Classic Funk', 'classic brazilian funk'),
}
