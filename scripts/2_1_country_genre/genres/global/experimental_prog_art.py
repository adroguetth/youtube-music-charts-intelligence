"""
Experimental/Prog/Art
============================================================================
Western umbrella macro for experimental music, progressive rock/pop, art rock/pop, and avant-garde scenes (prog, art, krautrock, RIO, Zeuhl, etc.).

Metadata
--------
MACRO       : "Experimental/Prog/Art"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Spanish", "Portuguese", "French"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "Experimental/Prog/Art" to the canonical (`Experimental/Prog/Art`, canonical genre, original variant) tuple.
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
# EXPERIMENTAL/PROG/ART — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Experimental / Prog Rock (and derivatives) / Art Rock / Art Pop
    ###############################################################################

    ## Progressive rock
    'progressive': ('Experimental/Prog/Art', 'Prog Rock', 'progressive'),
    'prog': ('Experimental/Prog/Art', 'Prog Rock', 'prog'),
    'prog rock': ('Experimental/Prog/Art', 'Prog Rock', 'prog rock'),
    'prog-rock': ('Experimental/Prog/Art', 'Prog Rock', 'prog-rock'),
    'progressive rock': ('Experimental/Prog/Art', 'Prog Rock', 'progressive rock'),
    'rock progresivo': ('Experimental/Prog/Art', 'Prog Rock', 'rock progresivo'),

    ## Progressive metal
    'prog metal': ('Experimental/Prog/Art', 'Prog Metal', 'prog metal'),
    'prog-metal': ('Experimental/Prog/Art', 'Prog Metal', 'prog-metal'),
    'progressive metal': ('Experimental/Prog/Art', 'Prog Metal', 'progressive metal'),
    'metal progresivo': ('Experimental/Prog/Art', 'Prog Metal', 'metal progresivo'),

    ## Art rock / Art pop
    'art rock': ('Experimental/Prog/Art', 'Art Rock', 'art rock'),
    'art-rock': ('Experimental/Prog/Art', 'Art Rock', 'art-rock'),
    'art pop': ('Experimental/Prog/Art', 'Art Pop', 'art pop'),
    'art-pop': ('Experimental/Prog/Art', 'Art Pop', 'art-pop'),
    'artpop': ('Experimental/Prog/Art', 'Art Pop', 'artpop'),

    ## Avant-garde
    'avant-garde': ('Experimental/Prog/Art', 'Avant-Garde', 'avant-garde'),
    'vanguardia': ('Experimental/Prog/Art', 'Avant-Garde', 'vanguardia'),
    'avant prog': ('Experimental/Prog/Art', 'Avant-Garde', 'avant prog'),
    'avant-prog': ('Experimental/Prog/Art', 'Avant-Garde', 'avant-prog'),
    'avant pop': ('Experimental/Prog/Art', 'Avant-Garde', 'avant pop'),
    'avant-pop': ('Experimental/Prog/Art', 'Avant-Garde', 'avant-pop'),
    'experimental pop': ('Experimental/Prog/Art', 'Avant-Garde', 'experimental pop'),

    ## Psychedelic pop
    'pop psicodélico': ('Experimental/Prog/Art', 'Psychedelic Pop', 'pop psicodélico'),
    'psychedelic pop': ('Experimental/Prog/Art', 'Psychedelic Pop', 'psychedelic pop'),

    ## Post-rock
    'post-rock': ('Experimental/Prog/Art', 'Post-Rock', 'post-rock'),
    'post rock': ('Experimental/Prog/Art', 'Post-Rock', 'post rock'),

    ## Math rock / Mathcore
    'math rock': ('Experimental/Prog/Art', 'Math Rock / Mathcore', 'math rock'),
    'math-rock': ('Experimental/Prog/Art', 'Math Rock / Mathcore', 'math-rock'),
    'mathcore': ('Experimental/Prog/Art', 'Math Rock / Mathcore', 'mathcore'),
    'math core': ('Experimental/Prog/Art', 'Math Rock / Mathcore', 'math core'),

    ## Djent
    'djent': ('Experimental/Prog/Art', 'Djent', 'djent'),

    ## Krautrock
    'krautrock': ('Experimental/Prog/Art', 'Krautrock', 'krautrock'),

    ## Symphonic rock
    'symphonic rock': ('Experimental/Prog/Art', 'Symphonic Rock', 'symphonic rock'),
    'rock sinfónico': ('Experimental/Prog/Art', 'Symphonic Rock', 'rock sinfónico'),

    ## Space rock
    'space rock': ('Experimental/Prog/Art', 'Space Rock', 'space rock'),
    'space-rock': ('Experimental/Prog/Art', 'Space Rock', 'space-rock'),

    ## Canterbury scene / RIO / Zeuhl
    'canterbury': ('Experimental/Prog/Art', 'Canterbury Scene / RIO / Zeuhl', 'canterbury'),
    'canterbury scene': ('Experimental/Prog/Art', 'Canterbury Scene / RIO / Zeuhl', 'canterbury scene'),
    'rio': ('Experimental/Prog/Art', 'Canterbury Scene / RIO / Zeuhl', 'rio'),
    'rock in opposition': ('Experimental/Prog/Art', 'Canterbury Scene / RIO / Zeuhl', 'rock in opposition'),
    'zeuhl': ('Experimental/Prog/Art', 'Canterbury Scene / RIO / Zeuhl', 'zeuhl'),

    ## Musique concrète / Electroacoustic
    'musique concrete': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'musique concrete'),
    'música concreta': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'música concreta'),
    'electroacoustic': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'electroacoustic'),
    'electroacústica': ('Experimental/Prog/Art', 'Musique Concrète / Electroacoustic', 'electroacústica'),

    ## Noise / Drone
    'noise': ('Experimental/Prog/Art', 'Noise / Drone', 'noise'),
    'noise music': ('Experimental/Prog/Art', 'Noise / Drone', 'noise music'),
    'drone': ('Experimental/Prog/Art', 'Noise / Drone', 'drone'),
    'drone music': ('Experimental/Prog/Art', 'Noise / Drone', 'drone music'),

    ## Experimental electronic / Glitch
    'experimental electronic': ('Experimental/Prog/Art', 'Experimental Electronic / Glitch', 'experimental electronic'),
    'electrónica experimental': ('Experimental/Prog/Art', 'Experimental Electronic / Glitch', 'electrónica experimental'),
    'glitch': ('Experimental/Prog/Art', 'Experimental Electronic / Glitch', 'glitch'),
    'glitch music': ('Experimental/Prog/Art', 'Experimental Electronic / Glitch', 'glitch music'),
    'idm': ('Experimental/Prog/Art', 'Experimental Electronic / Glitch', 'idm'),
    'braindance': ('Experimental/Prog/Art', 'Experimental Electronic / Glitch', 'braindance'),

    ## Minimalism
    'minimalism': ('Experimental/Prog/Art', 'Minimalism', 'minimalism'),
    'minimalismo': ('Experimental/Prog/Art', 'Minimalism', 'minimalismo'),
    'minimal music': ('Experimental/Prog/Art', 'Minimalism', 'minimal music'),
}
