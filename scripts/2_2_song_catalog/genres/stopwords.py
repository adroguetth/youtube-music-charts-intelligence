"""
Stopwords
============================================================================
Non-genre tokens filtered before canonical genre lookup.

Features
--------
- Defines nationality and demonym stopwords.
- Defines generic praise and award descriptors.

Dependencies
------------
- Internal: none.
- External: typing (stdlib).
- Downstream: `resolution.normalization`.

Requirements
------------
- None.

Notes
-----
- All entries are lowercase and stripped; consumers lowercase the candidate
  before testing membership.
- Multi-word entries are stored as single strings with spaces or hyphens.
- Descriptive musical terms that can name a genre (`classical`,
  `traditional`) are intentionally excluded.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Set

# ============================================================================
# NATIONALITIES / DEMONYMS
# ============================================================================
GENRE_STOPWORDS: Set[str] = {
    'american',
    'british',
    'canadian',
    'australian',
    'indian',
    'korean',
    'japanese',
    'mexican',
    'spanish',
    'french',
    'german',
    'italian',
    'brazilian',
    'argentine',
    'colombian',
    'chilean',
    'peruvian',
    'venezuelan',
    'cuban',
    'dominican',
    'african',
    'nigerian',
    'south african',
    'kenyan',
    'egyptian',
    'moroccan',
    'israeli',
    'turkish',
    'russian',
    'ukrainian',
    'polish',
    'swedish',
    'norwegian',
    'danish',
    'finnish',
    'dutch',
    'belgian',
    'swiss',
    'austrian',
    'portuguese',
    'greek',
    'irish',
    'scottish',
    'welsh',
    'english',

    # ========================================================================
    # GENERAL DESCRIPTORS
    # ========================================================================
    'famous',
    'popular',
    'well-known',
    'acclaimed',
    'award-winning',
    'multi-platinum',
    'grammy',
    'grammy-winning',
    'oscar',
    'oscar-winning',
    'best-selling',
    'successful',
    'influential',
    'legendary',
    'iconic',
}
