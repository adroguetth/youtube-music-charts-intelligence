"""
Global Genres - Supranational Macro-Genre Tables
============================================================================
Leaf mapping modules for macro-genres that are not tied to a single
country (pop, rock, metal, electronic, classical, soundtrack, etc.).

Features
--------
- Aggregates every leaf mapping module in this package into a single
  `GENRE_MAPPINGS` dictionary.
- Keeps the public import surface stable for `genres` and `genre_detector`.
- Pure re-export/merge logic; no I/O and no side effects beyond building
  the merged dictionary once at import time.

Dependencies
------------
- Internal: sibling mapping modules in this package.
- External: typing (stdlib).
- Downstream: the parent package's `GENRE_MAPPINGS`.

Requirements
------------
- None.

Notes
-----
- Duplicate keys are not expected across leaf modules: each source label
  belongs to exactly one macro-genre table. If a duplicate appears, the
  later module in this import order wins.
- The merged dictionary preserves insertion order, which keeps debugging
  output deterministic.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {}

from .pop import GENRE_MAPPINGS as _POP
GENRE_MAPPINGS.update(_POP)

from .rock import GENRE_MAPPINGS as _ROCK
GENRE_MAPPINGS.update(_ROCK)

from .alternative import GENRE_MAPPINGS as _ALTERNATIVE
GENRE_MAPPINGS.update(_ALTERNATIVE)

from .metal import GENRE_MAPPINGS as _METAL
GENRE_MAPPINGS.update(_METAL)

from .punk import GENRE_MAPPINGS as _PUNK
GENRE_MAPPINGS.update(_PUNK)

from .post_punk_new_wave import GENRE_MAPPINGS as _POST_PUNK_NEW_WAVE
GENRE_MAPPINGS.update(_POST_PUNK_NEW_WAVE)

from .experimental_prog_art import GENRE_MAPPINGS as _EXPERIMENTAL_PROG_ART
GENRE_MAPPINGS.update(_EXPERIMENTAL_PROG_ART)

from .hip_hop_rap import GENRE_MAPPINGS as _HIP_HOP_RAP
GENRE_MAPPINGS.update(_HIP_HOP_RAP)

from .electronic_dance import GENRE_MAPPINGS as _ELECTRONIC_DANCE
GENRE_MAPPINGS.update(_ELECTRONIC_DANCE)

from .rnb_soul import GENRE_MAPPINGS as _RNB_SOUL
GENRE_MAPPINGS.update(_RNB_SOUL)

from .jazz_blues import GENRE_MAPPINGS as _JAZZ_BLUES
GENRE_MAPPINGS.update(_JAZZ_BLUES)

from .folklore_raices import GENRE_MAPPINGS as _FOLKLORE_RAICES
GENRE_MAPPINGS.update(_FOLKLORE_RAICES)

from .country import GENRE_MAPPINGS as _COUNTRY
GENRE_MAPPINGS.update(_COUNTRY)

from .classical import GENRE_MAPPINGS as _CLASSICAL
GENRE_MAPPINGS.update(_CLASSICAL)

from .soundtrack import GENRE_MAPPINGS as _SOUNDTRACK
GENRE_MAPPINGS.update(_SOUNDTRACK)

__all__ = ["GENRE_MAPPINGS"]
