"""
Alternative
============================================================================
Western umbrella macro for alternative rock/pop, indie, and derived scenes (grunge, britpop, shoegaze, emo, noise, post-hardcore, etc.).

Metadata
--------
MACRO       : "Alternative"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Spanish", "Portuguese", "French"]
ERA         : "1980s–present"

Features
--------
- Maps aliases and spelling variants of "Alternative" to the canonical (`Alternative`, canonical genre, original variant) tuple.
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
- **Classification**: global (supranational) because the category applies across regions and is not tied to a single country.
- **Taxonomy**: the macro string must match `MACRO_GENRES` exactly; spacing, hyphens, and diacritics are significant.
- **Merge**: mappings are merged into `genres.GENRE_MAPPINGS` at package import time and consumed by `genre_detector.detect_genre()`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# ALTERNATIVE — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Alternative Rock/Indie Rock
    ###############################################################################

    ## Alternative general
    'alternative': ('Alternative', 'Alt Rock', 'alternative'),
    'alternativo': ('Alternative', 'Alt Rock', 'alternativo'),
    'rock alternativo': ('Alternative', 'Alt Rock', 'rock alternativo'),
    'alternative rock': ('Alternative', 'Alt Rock', 'alternative rock'),
    'alt rock': ('Alternative', 'Alt Rock', 'alt rock'),
    'alt-rock': ('Alternative', 'Alt Rock', 'alt-rock'),

    ## Alternative Pop
    'alternative pop': ('Alternative', 'Alt Pop', 'alternative pop'),
    'alt pop': ('Alternative', 'Alt Pop', 'alt pop'),
    'alt-pop': ('Alternative', 'Alt Pop', 'alt-pop'),
    'pop alternativo': ('Alternative', 'Alt Pop', 'pop alternativo'),

    ## Indie rock
    'indie': ('Alternative', 'Indie Rock', 'indie'),
    'indie rock': ('Alternative', 'Indie Rock', 'indie rock'),
    'indie-rock': ('Alternative', 'Indie Rock', 'indie-rock'),
    'indie folk': ('Alternative', 'Indie Folk', 'indie folk'),

    ## Britpop
    'britpop': ('Alternative', 'Britpop', 'britpop'),
    'brit pop': ('Alternative', 'Britpop', 'brit pop'),
    'brit-pop': ('Alternative', 'Britpop', 'brit-pop'),

    ## Grunge
    'grunge': ('Alternative', 'Grunge', 'grunge'),
    'post-grunge': ('Alternative', 'Grunge', 'post-grunge'),
    'post grunge': ('Alternative', 'Grunge', 'post grunge'),

    ## Emo
    'emo': ('Alternative', 'Emo', 'emo'),
    'emocore': ('Alternative', 'Emo', 'emocore'),
    'emotive hardcore': ('Alternative', 'Emo', 'emotive hardcore'),
    'emo-core': ('Alternative', 'Emo', 'emo-core'),
    'midwest emo': ('Alternative', 'Emo', 'midwest emo'),
    'midwest-emo': ('Alternative', 'Emo', 'midwest-emo'),
    'emo revival': ('Alternative', 'Emo', 'emo revival'),

    ## Emo pop
    'emo-pop': ('Alternative', 'Emo-pop', 'emo-pop'),
    'emo pop': ('Alternative', 'Emo-pop', 'emo pop'),
    'emopop': ('Alternative', 'Emo-pop', 'emopop'),
    'mall emo': ('Alternative', 'Emo-pop', 'mall screamo'),
    'main emo': ('Alternative', 'Emo-pop', 'mall screamo'),

    ## Post-hardcore
    'post-hardcore': ('Alternative', 'Post-Hardcore', 'post-hardcore'),
    'post hardcore': ('Alternative', 'Post-Hardcore', 'post hardcore'),
    'posthardcore': ('Alternative', 'Post-Hardcore', 'posthardcore'),

    ## Screamo
    'screamo': ('Alternative', 'Screamo', 'screamo'),
    'emo screamo': ('Alternative', 'Screamo', 'emo screamo'),
    'screamo clásico': ('Alternative', 'Screamo', 'screamo clásico'),
    'classic screamo': ('Alternative', 'Screamo', 'classic screamo'),
    'powerviolence': ('Alternative', 'Screamo', 'classic screamo'),
    'emoviolence': ('Alternative', 'Screamo', 'emoviolence'),
    'screamo revival': ('Alternative', 'Screamo', 'screamo revival'),

    ## Pop Screamo
    'pop screamo': ('Alternative', 'Screamo-pop', 'pop screamo'),
    'mall screamo': ('Alternative', 'Screamo-pop', 'mall screamo'),
    'main screamo': ('Alternative', 'Screamo-pop', 'mall screamo'),
    'screamo comercial': ('Alternative', 'Screamo-pop', 'screamo comercial'),

    ## Shoegaze
    'shoegaze': ('Alternative', 'Shoegaze', 'shoegaze'),
    'shoe-gaze': ('Alternative', 'Shoegaze', 'shoe-gaze'),
    'shoegazing': ('Alternative', 'Shoegaze', 'shoegazing'),
    'uk shoegaze': ('Alternative', 'Shoegaze', 'uk shoegaze'),

    ## Noise pop
    'noise pop': ('Alternative', 'Noise Pop', 'noise pop'),
    'noise-pop': ('Alternative', 'Noise Pop', 'noise-pop'),
    'noisepop': ('Alternative', 'Noise Pop', 'noisepop'),

    ## Lo-fi
    'lo-fi': ('Alternative', 'Lo-Fi', 'lo-fi'),
    'lofi': ('Alternative', 'Lo-Fi', 'lofi'),
    'low fidelity': ('Alternative', 'Lo-Fi', 'low fidelity'),

    ## Slowcore / Sadcore
    'slowcore': ('Alternative', 'Slowcore / Sadcore', 'slowcore'),
    'slow core': ('Alternative', 'Slowcore / Sadcore', 'slow core'),
    'sadcore': ('Alternative', 'Slowcore / Sadcore', 'sadcore'),
    'sad core': ('Alternative', 'Slowcore / Sadcore', 'sad core'),

    ## College rock / Madchester / UK post-punk revival
    'madchester': ('Alternative', 'Madchester', 'madchester'),
    'baggy': ('Alternative', 'Baggy', 'baggy'),
    'c86': ('Alternative', 'C86', 'c86'),
    'uk post-punk revival': ('Alternative', 'Uk Post-Punk Revival', 'uk post-punk revival'),

    ## Dream pop
    'dream pop': ('Alternative', 'Dream Pop', 'dream pop'),
    'dream-pop': ('Alternative', 'Dream Pop', 'dream-pop'),
    'dreampop': ('Alternative', 'Dream Pop', 'dreampop'),
    'dream pop español': ('Alternative', 'Dream Pop', 'dream pop español'),
    'dream pop latino': ('Alternative', 'Dream Pop', 'dream pop latino'),

    ## Bedroom
    'bedroom pop': ('Alternative', 'Bedroom Pop', 'bedroom pop'),
    'bedroom-pop': ('Alternative', 'Bedroom Pop', 'bedroom-pop'),
    'bedroompop': ('Alternative', 'Bedroom Pop', 'bedroompop'),
    'bedroom pop español': ('Alternative', 'Bedroom Pop', 'bedroom pop español'),
    'bedroom pop latino': ('Alternative', 'Bedroom Pop', 'bedroom pop latino'),

}
