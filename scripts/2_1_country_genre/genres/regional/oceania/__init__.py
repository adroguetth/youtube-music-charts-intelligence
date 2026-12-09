"""
Oceania - Regional Genre Tables
============================================================================
Leaf mapping modules for the oceania regional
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

from .maori_pop_rock import GENRE_MAPPINGS as _MAORI_POP_ROCK
GENRE_MAPPINGS.update(_MAORI_POP_ROCK)

from .pasifika_pop_rock import GENRE_MAPPINGS as _PASIFIKA_POP_ROCK
GENRE_MAPPINGS.update(_PASIFIKA_POP_ROCK)

from .png_pop_rock import GENRE_MAPPINGS as _PNG_POP_ROCK
GENRE_MAPPINGS.update(_PNG_POP_ROCK)

from .hawaiian_pop_rock import GENRE_MAPPINGS as _HAWAIIAN_POP_ROCK
GENRE_MAPPINGS.update(_HAWAIIAN_POP_ROCK)

from .aboriginal_australian_pop_rock import GENRE_MAPPINGS as _ABORIGINAL_AUSTRALIAN_POP_ROCK
GENRE_MAPPINGS.update(_ABORIGINAL_AUSTRALIAN_POP_ROCK)

from .pacific_electronica import GENRE_MAPPINGS as _PACIFIC_ELECTRONICA
GENRE_MAPPINGS.update(_PACIFIC_ELECTRONICA)

from .torres_strait_islander_pop_rock import GENRE_MAPPINGS as _TORRES_STRAIT_ISLANDER_POP_ROCK
GENRE_MAPPINGS.update(_TORRES_STRAIT_ISLANDER_POP_ROCK)

__all__ = ["GENRE_MAPPINGS"]
