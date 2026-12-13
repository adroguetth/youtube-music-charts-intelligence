"""
South Asia - Regional Genre Tables
============================================================================
Leaf mapping modules for the south asia regional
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

from .indian_pop import GENRE_MAPPINGS as _INDIAN_POP
GENRE_MAPPINGS.update(_INDIAN_POP)

from .pakistani_pop import GENRE_MAPPINGS as _PAKISTANI_POP
GENRE_MAPPINGS.update(_PAKISTANI_POP)

from .bangladeshi_pop_rock import GENRE_MAPPINGS as _BANGLADESHI_POP_ROCK
GENRE_MAPPINGS.update(_BANGLADESHI_POP_ROCK)

from .nepali_pop_rock import GENRE_MAPPINGS as _NEPALI_POP_ROCK
GENRE_MAPPINGS.update(_NEPALI_POP_ROCK)

from .afghan_pop_rock import GENRE_MAPPINGS as _AFGHAN_POP_ROCK
GENRE_MAPPINGS.update(_AFGHAN_POP_ROCK)

from .sri_lankan_pop_rock import GENRE_MAPPINGS as _SRI_LANKAN_POP_ROCK
GENRE_MAPPINGS.update(_SRI_LANKAN_POP_ROCK)

from .northeast_indian_pop_rock import GENRE_MAPPINGS as _NORTHEAST_INDIAN_POP_ROCK
GENRE_MAPPINGS.update(_NORTHEAST_INDIAN_POP_ROCK)

from .maldivian_pop_rock import GENRE_MAPPINGS as _MALDIVIAN_POP_ROCK
GENRE_MAPPINGS.update(_MALDIVIAN_POP_ROCK)

from .bhutanese_pop_rock import GENRE_MAPPINGS as _BHUTANESE_POP_ROCK
GENRE_MAPPINGS.update(_BHUTANESE_POP_ROCK)

from .kashmiri_pop_rock import GENRE_MAPPINGS as _KASHMIRI_POP_ROCK
GENRE_MAPPINGS.update(_KASHMIRI_POP_ROCK)

__all__ = ["GENRE_MAPPINGS"]
