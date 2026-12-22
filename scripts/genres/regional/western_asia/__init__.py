"""
Western Asia - Regional Genre Tables
============================================================================
Leaf mapping modules for the western asia regional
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

from .turkish_pop_rock import GENRE_MAPPINGS as _TURKISH_POP_ROCK
GENRE_MAPPINGS.update(_TURKISH_POP_ROCK)

from .arabic_pop_rock import GENRE_MAPPINGS as _ARABIC_POP_ROCK
GENRE_MAPPINGS.update(_ARABIC_POP_ROCK)

from .israeli_pop_rock import GENRE_MAPPINGS as _ISRAELI_POP_ROCK
GENRE_MAPPINGS.update(_ISRAELI_POP_ROCK)

__all__ = ["GENRE_MAPPINGS"]
