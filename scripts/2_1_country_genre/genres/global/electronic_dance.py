"""
Electrónica/Dance
============================================================================
Electronic dance music and club-oriented production styles.

Metadata
--------
MACRO       : "Electrónica/Dance"
LEVEL       : "global"
REGION      : "Global"
COUNTRY     : None
DIASPORA    : ["Global"]
LANGUAGE    : ["English", "Spanish", "Portuguese", "French"]
ERA         : "1980s–present"

Features
--------
- Maps aliases and spelling variants of "Electrónica/Dance" to the canonical (`Electrónica/Dance`, canonical genre, original variant) tuple.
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
# ELECTRÓNICA/DANCE — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Electronic/Dance
    ###############################################################################

    ## General
    'electronic': ('Electrónica/Dance', 'Electronic', 'electronic'),
    'electrónica': ('Electrónica/Dance', 'Electrónica', 'electrónica'),
    'electronica': ('Electrónica/Dance', 'Electronica', 'electronica'),
    'dance': ('Electrónica/Dance', 'Dance', 'dance'),
    'edm': ('Electrónica/Dance', 'Edm', 'edm'),
    'música electrónica': ('Electrónica/Dance', 'Música Electrónica', 'música electrónica'),

    ## House
    'house': ('Electrónica/Dance', 'House', 'house'),
    'deep house': ('Electrónica/Dance', 'House', 'deep house'),
    'progressive house': ('Electrónica/Dance', 'House', 'progressive house'),
    'tech house': ('Electrónica/Dance', 'House', 'tech house'),
    'tropical house': ('Electrónica/Dance', 'House', 'tropical house'),
    'electro house': ('Electrónica/Dance', 'House', 'electro house'),
    'future house': ('Electrónica/Dance', 'House', 'future house'),
    'garage house': ('Electrónica/Dance', 'House', 'garage house'),
    'chicago house': ('Electrónica/Dance', 'House', 'chicago house'),
    'french house': ('Electrónica/Dance', 'House', 'french house'),
    'italo house': ('Electrónica/Dance', 'House', 'italo house'),
    'latin house': ('Electrónica/Dance', 'House', 'latin house'),

    ## Techno
    'techno': ('Electrónica/Dance', 'Techno', 'techno'),
    'detroit techno': ('Electrónica/Dance', 'Techno', 'detroit techno'),
    'minimal techno': ('Electrónica/Dance', 'Techno', 'minimal techno'),
    'industrial techno': ('Electrónica/Dance', 'Techno', 'industrial techno'),
    'acid techno': ('Electrónica/Dance', 'Techno', 'acid techno'),

    ## Trance
    'trance': ('Electrónica/Dance', 'Trance', 'trance'),
    'psytrance': ('Electrónica/Dance', 'Trance', 'psytrance'),
    'progressive trance': ('Electrónica/Dance', 'Trance', 'progressive trance'),
    'uplifting trance': ('Electrónica/Dance', 'Trance', 'uplifting trance'),
    'vocal trance': ('Electrónica/Dance', 'Trance', 'vocal trance'),
    'goa trance': ('Electrónica/Dance', 'Trance', 'goa trance'),

    ## Dubstep / Bass
    'dubstep': ('Electrónica/Dance', 'Dubstep / Bass', 'dubstep'),
    'brostep': ('Electrónica/Dance', 'Dubstep / Bass', 'brostep'),
    'future bass': ('Electrónica/Dance', 'Dubstep / Bass', 'future bass'),
    'trap edm': ('Electrónica/Dance', 'Dubstep / Bass', 'trap edm'),

    ## Drum and Bass
    'drum and bass': ('Electrónica/Dance', 'Drum and Bass', 'drum and bass'),
    'drum & bass': ('Electrónica/Dance', 'Drum and Bass', 'drum & bass'),
    'dnb': ('Electrónica/Dance', 'Drum and Bass', 'dnb'),
    'liquid drum and bass': ('Electrónica/Dance', 'Drum and Bass', 'liquid drum and bass'),
    'jungle': ('Electrónica/Dance', 'Drum and Bass', 'jungle'),
    'neurofunk': ('Electrónica/Dance', 'Drum and Bass', 'neurofunk'),

    ## Ambient / Chill
    'ambient': ('Electrónica/Dance', 'Ambient / Chill', 'ambient'),
    'chillout': ('Electrónica/Dance', 'Ambient / Chill', 'chillout'),
    'chill': ('Electrónica/Dance', 'Ambient / Chill', 'chill'),
    'downtempo': ('Electrónica/Dance', 'Ambient / Chill', 'downtempo'),
    'lounge': ('Electrónica/Dance', 'Ambient / Chill', 'lounge'),

    ## Synthwave / Vaporwave
    'vaporwave': ('Electrónica/Dance', 'Synthwave / Vaporwave', 'vaporwave'),
    'chillwave': ('Electrónica/Dance', 'Synthwave / Vaporwave', 'chillwave'),
    'retrowave': ('Electrónica/Dance', 'Synthwave / Vaporwave', 'retrowave'),
    'dreamwave': ('Electrónica/Dance', 'Synthwave / Vaporwave', 'dreamwave'),

    ## Electro
    'electro': ('Electrónica/Dance', 'Electro', 'electro'),

    ## Big Room / Mainstage
    'big room': ('Electrónica/Dance', 'Big Room / Mainstage', 'big room'),
    'bigroom': ('Electrónica/Dance', 'Big Room / Mainstage', 'bigroom'),
    'festival trap': ('Electrónica/Dance', 'Big Room / Mainstage', 'festival trap'),
    'mainstage': ('Electrónica/Dance', 'Big Room / Mainstage', 'mainstage'),

    ## Hardcore / Hardstyle
    'hardstyle': ('Electrónica/Dance', 'Hardcore / Hardstyle', 'hardstyle'),
    'hardcore techno': ('Electrónica/Dance', 'Hardcore / Hardstyle', 'hardcore techno'),
    'gabber': ('Electrónica/Dance', 'Hardcore / Hardstyle', 'gabber'),
    'hard trance': ('Electrónica/Dance', 'Hardcore / Hardstyle', 'hard trance'),
    'jumpstyle': ('Electrónica/Dance', 'Hardcore / Hardstyle', 'jumpstyle'),

    ## UK Garage / Bassline
    'uk garage': ('Electrónica/Dance', 'UK Garage / Bassline', 'uk garage'),
    'garage': ('Electrónica/Dance', 'UK Garage / Bassline', 'garage'),
    '2-step': ('Electrónica/Dance', 'UK Garage / Bassline', '2-step'),
    'bassline': ('Electrónica/Dance', 'UK Garage / Bassline', 'bassline'),

    ## Disco / Nu-Disco
    'disco': ('Electrónica/Dance', 'Disco / Nu-Disco', 'disco'),
    'nu-disco': ('Electrónica/Dance', 'Disco / Nu-Disco', 'nu-disco'),
    'italo disco': ('Electrónica/Dance', 'Disco / Nu-Disco', 'italo disco'),
    'space disco': ('Electrónica/Dance', 'Disco / Nu-Disco', 'space disco'),

    ## Acid / Rave
    'acid house': ('Electrónica/Dance', 'Acid / Rave', 'acid house'),
    'acid': ('Electrónica/Dance', 'Acid / Rave', 'acid'),
    'rave': ('Electrónica/Dance', 'Acid / Rave', 'rave'),
    'old school rave': ('Electrónica/Dance', 'Acid / Rave', 'old school rave'),

    ## Schranz / Hard Techno
    'schranz': ('Electrónica/Dance', 'Schranz / Hard Techno', 'schranz'),
    'hard techno': ('Electrónica/Dance', 'Schranz / Hard Techno', 'hard techno'),
    'mainstream hardcore': ('Electrónica/Dance', 'Schranz / Hard Techno', 'mainstream hardcore'),
    'industrial hardcore': ('Electrónica/Dance', 'Schranz / Hard Techno', 'industrial hardcore'),
    'frenchcore': ('Electrónica/Dance', 'Schranz / Hard Techno', 'frenchcore'),
    'german hardcore': ('Electrónica/Dance', 'Schranz / Hard Techno', 'german hardcore'),
    'berlin techno': ('Electrónica/Dance', 'Schranz / Hard Techno', 'berlin techno'),
    'rotterdam techno': ('Electrónica/Dance', 'Schranz / Hard Techno', 'rotterdam techno'),

    ## Eurodance / Europop
    'eurodance': ('Electrónica/Dance', 'Eurodance / Europop', 'eurodance'),
    'euro house': ('Electrónica/Dance', 'Eurodance / Europop', 'euro house'),
    'euro techno': ('Electrónica/Dance', 'Eurodance / Europop', 'euro techno'),
    'german eurodance': ('Electrónica/Dance', 'Eurodance / Europop', 'german eurodance'),
    'italo dance': ('Electrónica/Dance', 'Eurodance / Europop', 'italo dance'),
    'swedish eurodance': ('Electrónica/Dance', 'Eurodance / Europop', 'swedish eurodance'),
    'dutch eurodance': ('Electrónica/Dance', 'Eurodance / Europop', 'dutch eurodance'),
    'europop': ('Electrónica/Dance', 'Eurodance / Europop', 'europop'),
    'scandinavian pop': ('Electrónica/Dance', 'Eurodance / Europop', 'scandinavian pop'),

    ## Phonk
    'phonk': ('Electrónica/Dance', 'Phonk', 'phonk'),
}
