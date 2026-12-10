"""
Hip-Hop/Rap
============================================================================
Hip-hop, rap, trap, drill, and related urban vocal styles.

Metadata
--------
MACRO       : "Hip-Hop/Rap"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Spanish", "Portuguese", "French"]
ERA         : "1970s–present"

Features
--------
- Maps aliases and spelling variants of "Hip-Hop/Rap" to the canonical (`Hip-Hop/Rap`, canonical genre, original variant) tuple.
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
# HIP-HOP/RAP — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Hip-Hop/Rap/Trap (Anglo)
    ###############################################################################

    ## General
    'hip hop': ('Hip-Hop/Rap', 'Hip Hop', 'hip hop'),
    'hip-hop': ('Hip-Hop/Rap', 'Hip-Hop', 'hip-hop'),
    'hiphop': ('Hip-Hop/Rap', 'Hiphop', 'hiphop'),
    'rap': ('Hip-Hop/Rap', 'Rap', 'rap'),

    ## Trap (Anglo)
    'trap': ('Hip-Hop/Rap', 'Trap (Anglo)', 'trap'),
    'trap anglo': ('Hip-Hop/Rap', 'Trap (Anglo)', 'trap anglo'),
    'cloud rap': ('Hip-Hop/Rap', 'Trap (Anglo)', 'cloud rap'),
    'mumble rap': ('Hip-Hop/Rap', 'Trap (Anglo)', 'mumble rap'),

    ## Drill
    'drill': ('Hip-Hop/Rap', 'Drill', 'drill'),
    'uk drill': ('Hip-Hop/Rap', 'Drill', 'uk drill'),
    'chicago drill': ('Hip-Hop/Rap', 'Drill', 'chicago drill'),
    'brooklyn drill': ('Hip-Hop/Rap', 'Drill', 'brooklyn drill'),

    ## Gangsta rap / G-funk
    'gangsta rap': ('Hip-Hop/Rap', 'Gangsta Rap / G-Funk', 'gangsta rap'),
    'g-funk': ('Hip-Hop/Rap', 'Gangsta Rap / G-Funk', 'g-funk'),
    'gfunk': ('Hip-Hop/Rap', 'Gangsta Rap / G-Funk', 'gfunk'),

    ## Conscious rap / Political hip-hop
    'conscious rap': ('Hip-Hop/Rap', 'Conscious Rap / Political Hip-Hop', 'conscious rap'),
    'rap conciencia': ('Hip-Hop/Rap', 'Conscious Rap / Political Hip-Hop', 'rap conciencia'),
    'political hip-hop': ('Hip-Hop/Rap', 'Conscious Rap / Political Hip-Hop', 'political hip-hop'),
    'political rap': ('Hip-Hop/Rap', 'Conscious Rap / Political Hip-Hop', 'political rap'),

    ## Regional scenes (US)
    'east coast': ('Hip-Hop/Rap', 'Regional Scenes (US)', 'east coast'),
    'east coast hip hop': ('Hip-Hop/Rap', 'Regional Scenes (US)', 'east coast hip hop'),
    'west coast': ('Hip-Hop/Rap', 'Regional Scenes (US)', 'west coast'),
    'west coast hip hop': ('Hip-Hop/Rap', 'Regional Scenes (US)', 'west coast hip hop'),
    'southern rap': ('Hip-Hop/Rap', 'Regional Scenes (US)', 'southern rap'),
    'dirty south': ('Hip-Hop/Rap', 'Regional Scenes (US)', 'dirty south'),
    'southern hip hop': ('Hip-Hop/Rap', 'Regional Scenes (US)', 'southern hip hop'),

    ## Old school
    'old school rap': ('Hip-Hop/Rap', 'Old School', 'old school rap'),
    'old school hip hop': ('Hip-Hop/Rap', 'Old School', 'old school hip hop'),

    ## Rap rock
    'rap rock': ('Hip-Hop/Rap', 'Rap Rock', 'rap rock'),
    'rap-rock': ('Hip-Hop/Rap', 'Rap Rock', 'rap-rock'),

    ## Alternative hip hop
    'alternative hip hop': ('Hip-Hop/Rap', 'Alternative Hip Hop', 'alternative hip hop'),
    'hip hop alternativo': ('Hip-Hop/Rap', 'Alternative Hip Hop', 'hip hop alternativo'),

    ## Jazz rap
    'jazz rap': ('Hip-Hop/Rap', 'Jazz Rap', 'jazz rap'),
    'jazz-rap': ('Hip-Hop/Rap', 'Jazz Rap', 'jazz-rap'),

    ## Horrorcore
    'horrorcore': ('Hip-Hop/Rap', 'Horrorcore', 'horrorcore'),

    ## Boom bap
    'boom bap': ('Hip-Hop/Rap', 'Boom Bap', 'boom bap'),
    'boombap': ('Hip-Hop/Rap', 'Boom Bap', 'boombap'),

    ## Hardcore hip hop
    'hardcore hip hop': ('Hip-Hop/Rap', 'Hardcore Hip Hop', 'hardcore hip hop'),

    ## Turntablism / Instrumental
    'turntablism': ('Hip-Hop/Rap', 'Turntablism / Instrumental', 'turntablism'),
    'instrumental hip hop': ('Hip-Hop/Rap', 'Turntablism / Instrumental', 'instrumental hip hop'),

    ## Crunk
    'crunk': ('Hip-Hop/Rap', 'Crunk', 'crunk'),

    ## Snap music
    'snap music': ('Hip-Hop/Rap', 'Snap Music', 'snap music'),
    'snap': ('Hip-Hop/Rap', 'Snap Music', 'snap'),

    ## Hyphy
    'hyphy': ('Hip-Hop/Rap', 'Hyphy', 'hyphy'),

    ## Chopped and screwed
    'chopped and screwed': ('Hip-Hop/Rap', 'Chopped and Screwed', 'chopped and screwed'),
    'screwed': ('Hip-Hop/Rap', 'Chopped and Screwed', 'screwed'),

    ## Emo rap
    'emo rap': ('Hip-Hop/Rap', 'Emo Rap', 'emo rap'),
    'emrap': ('Hip-Hop/Rap', 'Emo Rap', 'emrap'),

    ## Soundcloud rap
    'soundcloud rap': ('Hip-Hop/Rap', 'Soundcloud Rap', 'soundcloud rap'),

    ## UK hip hop / Grime
    'uk hip hop': ('Hip-Hop/Rap', 'UK Hip Hop / Grime', 'uk hip hop'),
    'british hip hop': ('Hip-Hop/Rap', 'UK Hip Hop / Grime', 'british hip hop'),
    'grime': ('Hip-Hop/Rap', 'UK Hip Hop / Grime', 'grime'),

    ## Abstract hip hop
    'abstract hip hop': ('Hip-Hop/Rap', 'Abstract Hip Hop', 'abstract hip hop'),

    ## Christian hip hop
    'christian hip hop': ('Hip-Hop/Rap', 'Christian Hip Hop', 'christian hip hop'),
    'gospel rap': ('Hip-Hop/Rap', 'Christian Hip Hop', 'gospel rap'),

    ## Nerdcore
    'nerdcore': ('Hip-Hop/Rap', 'Nerdcore', 'nerdcore'),

    ## Comedy rap
    'comedy rap': ('Hip-Hop/Rap', 'Comedy Rap', 'comedy rap'),

    ## Freestyle rap
    'freestyle': ('Hip-Hop/Rap', 'Freestyle Rap', 'freestyle'),
    'freestyle rap': ('Hip-Hop/Rap', 'Freestyle Rap', 'freestyle rap'),

    ## Battle rap
    'battle rap': ('Hip-Hop/Rap', 'Battle Rap', 'battle rap'),

    ## Phonk
    'phonk': ('Hip-Hop/Rap', 'Phonk', 'phonk'),
    'drift phonk': ('Hip-Hop/Rap', 'Drift Phonk', 'drift phonk'),
    'drift-phonk': ('Hip-Hop/Rap', 'Drift Phonk', 'drift-phonk'),
    'brazilian phonk': ('Hip-Hop/Rap', 'Phonk Brasileño', 'brazilian phonk'),
    'phonk brasileiro': ('Hip-Hop/Rap', 'Phonk Brasileño', 'phonk brasileiro'),
    'memphis phonk': ('Hip-Hop/Rap', 'Phonk', 'memphis phonk'),
}
