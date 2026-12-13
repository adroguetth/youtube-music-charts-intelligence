"""
Europe - Regional Genre Tables
============================================================================
Leaf mapping modules for the europe regional
genre families.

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

from .schlager import GENRE_MAPPINGS as _SCHLAGER
GENRE_MAPPINGS.update(_SCHLAGER)

from .klezmer import GENRE_MAPPINGS as _KLEZMER
GENRE_MAPPINGS.update(_KLEZMER)

from .roma_music import GENRE_MAPPINGS as _ROMA_MUSIC
GENRE_MAPPINGS.update(_ROMA_MUSIC)

from .dansband import GENRE_MAPPINGS as _DANSBAND
GENRE_MAPPINGS.update(_DANSBAND)

from .electroswing import GENRE_MAPPINGS as _ELECTROSWING
GENRE_MAPPINGS.update(_ELECTROSWING)

from .alpine_folk import GENRE_MAPPINGS as _ALPINE_FOLK
GENRE_MAPPINGS.update(_ALPINE_FOLK)

from .chanson import GENRE_MAPPINGS as _CHANSON
GENRE_MAPPINGS.update(_CHANSON)

from .flamenco_copla import GENRE_MAPPINGS as _FLAMENCO_COPLA
GENRE_MAPPINGS.update(_FLAMENCO_COPLA)

from .canzone_italiana import GENRE_MAPPINGS as _CANZONE_ITALIANA
GENRE_MAPPINGS.update(_CANZONE_ITALIANA)

__all__ = ["GENRE_MAPPINGS"]
