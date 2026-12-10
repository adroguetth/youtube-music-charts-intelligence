"""
Central Asia - Regional Genre Tables
============================================================================
Leaf mapping modules for the central asia regional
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

from .q_pop_q_rock import GENRE_MAPPINGS as _Q_POP_Q_ROCK
GENRE_MAPPINGS.update(_Q_POP_Q_ROCK)

from .uzbek_pop_rock import GENRE_MAPPINGS as _UZBEK_POP_ROCK
GENRE_MAPPINGS.update(_UZBEK_POP_ROCK)

from .kurdish_pop_rock import GENRE_MAPPINGS as _KURDISH_POP_ROCK
GENRE_MAPPINGS.update(_KURDISH_POP_ROCK)

from .balochi_pop_rock import GENRE_MAPPINGS as _BALOCHI_POP_ROCK
GENRE_MAPPINGS.update(_BALOCHI_POP_ROCK)

__all__ = ["GENRE_MAPPINGS"]
