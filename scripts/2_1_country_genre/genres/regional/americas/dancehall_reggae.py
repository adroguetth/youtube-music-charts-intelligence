"""
Dancehall/Reggae
============================================================================
Jamaican dancehall, reggae, dub, and Caribbean sound-system styles.

Metadata
--------
MACRO       : "Dancehall/Reggae"
LEVEL       : "regional"
REGION      : "Americas"
COUNTRY     : "Jamaica"
DIASPORA    : ["Jamaica", "United States", "Spain", "Mexico", "Brazil", "Colombia"]
LANGUAGE    : ["Spanish", "Portuguese", "English"]
ERA         : "1960s–present"

Features
--------
- Maps aliases and spelling variants of "Dancehall/Reggae" to the canonical (`Dancehall/Reggae`, canonical genre, original variant) tuple.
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
# DANCEHALL/REGGAE — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Dancehall / Reggae
    ###############################################################################

    ## General Reggae
    'reggae': ('Dancehall/Reggae', 'General Reggae', 'reggae'),
    'reggae music': ('Dancehall/Reggae', 'General Reggae', 'reggae music'),
    'reggae jamaicano': ('Dancehall/Reggae', 'General Reggae', 'reggae jamaicano'),

    ## Roots reggae
    'roots reggae': ('Dancehall/Reggae', 'Roots Reggae', 'roots reggae'),
    'reggae roots': ('Dancehall/Reggae', 'Roots Reggae', 'reggae roots'),
    'roots': ('Dancehall/Reggae', 'Roots Reggae', 'roots'),

    ## Dancehall
    'dancehall': ('Dancehall/Reggae', 'Dancehall', 'dancehall'),
    'dance hall': ('Dancehall/Reggae', 'Dancehall', 'dance hall'),

    ## Ska
    'ska': ('Dancehall/Reggae', 'Ska', 'ska'),
    'ska music': ('Dancehall/Reggae', 'Ska', 'ska music'),
    'ska jamaicano': ('Dancehall/Reggae', 'Ska', 'ska jamaicano'),
    'ska tradicional': ('Dancehall/Reggae', 'Ska', 'ska tradicional'),
    '2 tone': ('Dancehall/Reggae', 'Ska', '2 tone'),
    'ska revival': ('Dancehall/Reggae', 'Ska', 'ska revival'),

    ## Rocksteady
    'rocksteady': ('Dancehall/Reggae', 'Rocksteady', 'rocksteady'),
    'rock steady': ('Dancehall/Reggae', 'Rocksteady', 'rock steady'),

    ## Dub
    'dub': ('Dancehall/Reggae', 'Dub', 'dub'),
    'dub music': ('Dancehall/Reggae', 'Dub', 'dub music'),
    'dub jamaicano': ('Dancehall/Reggae', 'Dub', 'dub jamaicano'),
    'dub poetry': ('Dancehall/Reggae', 'Dub', 'dub poetry'),

    ## Lovers rock
    'lovers rock': ('Dancehall/Reggae', 'Lovers Rock', 'lovers rock'),
    'lovers rock reggae': ('Dancehall/Reggae', 'Lovers Rock', 'lovers rock reggae'),

    ## Ragga / Raggamuffin
    'ragga': ('Dancehall/Reggae', 'Ragga / Raggamuffin', 'ragga'),
    'raggamuffin': ('Dancehall/Reggae', 'Ragga / Raggamuffin', 'raggamuffin'),
    'ragga reggae': ('Dancehall/Reggae', 'Ragga / Raggamuffin', 'ragga reggae'),
    'raggamuffin reggae': ('Dancehall/Reggae', 'Ragga / Raggamuffin', 'raggamuffin reggae'),

    ## Modern dancehall
    'modern dancehall': ('Dancehall/Reggae', 'Modern Dancehall', 'modern dancehall'),
    'contemporary dancehall': ('Dancehall/Reggae', 'Modern Dancehall', 'contemporary dancehall'),
    'dancehall moderno': ('Dancehall/Reggae', 'Modern Dancehall', 'dancehall moderno'),

    ## Reggae fusion
    'reggae fusion': ('Dancehall/Reggae', 'Reggae Fusion', 'reggae fusion'),
    'reggae fusión': ('Dancehall/Reggae', 'Reggae Fusion', 'reggae fusión'),
    'reggae-pop': ('Dancehall/Reggae', 'Reggae Fusion', 'reggae-pop'),
    'reggae pop': ('Dancehall/Reggae', 'Reggae Fusion', 'reggae pop'),
    'reggae-rock': ('Dancehall/Reggae', 'Reggae Fusion', 'reggae-rock'),
    'reggae rock': ('Dancehall/Reggae', 'Reggae Fusion', 'reggae rock'),

    ## UK reggae
    'uk reggae': ('Dancehall/Reggae', 'UK Reggae', 'uk reggae'),
    'british reggae': ('Dancehall/Reggae', 'UK Reggae', 'british reggae'),
    'lovers rock uk': ('Dancehall/Reggae', 'UK Reggae', 'lovers rock uk'),

    ## Regional scenes
    'jamaican reggae': ('Dancehall/Reggae', 'Jamaican Reggae', 'jamaican reggae'),
    'dancehall jamaicano': ('Dancehall/Reggae', 'Dancehall Jamaicano', 'dancehall jamaicano'),

    ## Latin reggae
    'reggae latino': ('Dancehall/Reggae', 'Latin Reggae', 'reggae latino'),
    'latin reggae': ('Dancehall/Reggae', 'Latin Reggae', 'latin reggae'),
    'reggae en español': ('Dancehall/Reggae', 'Latin Reggae', 'reggae en español'),

    ## Brazilian reggae
    'reggae brasileiro': ('Dancehall/Reggae', 'Brazilian Reggae', 'reggae brasileiro'),
    'brazilian reggae': ('Dancehall/Reggae', 'Brazilian Reggae', 'brazilian reggae'),

    ## African reggae
    'african reggae': ('Dancehall/Reggae', 'African Reggae', 'african reggae'),
    'reggae africano': ('Dancehall/Reggae', 'African Reggae', 'reggae africano'),

    ## Early reggae
    'early reggae': ('Dancehall/Reggae', 'Early Reggae', 'early reggae'),
    'reggae temprano': ('Dancehall/Reggae', 'Early Reggae', 'reggae temprano'),

    ## Nyabinghi
    'nyabinghi': ('Dancehall/Reggae', 'Nyabinghi', 'nyabinghi'),
    'nyabinghi drumming': ('Dancehall/Reggae', 'Nyabinghi', 'nyabinghi drumming'),

    ## Rub-a-dub
    'rub a dub': ('Dancehall/Reggae', 'Rub-A-Dub', 'rub a dub'),
    'rubadub': ('Dancehall/Reggae', 'Rub-A-Dub', 'rubadub'),

    ## Steppers
    'steppers': ('Dancehall/Reggae', 'Steppers', 'steppers'),
    'reggae steppers': ('Dancehall/Reggae', 'Steppers', 'reggae steppers'),
}
