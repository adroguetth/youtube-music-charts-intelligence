"""
Resolver Models
============================================================================
Result types produced by the track resolution pipeline.

Features
--------
- Defines `TrackResolution`, the four resolved fields stored per catalog row.

Dependencies
------------
- Internal: none.
- External: typing (stdlib).
- Downstream: `resolver.countries`, `resolver.resolution`, `resolver.__init__`,
  `migration`.

Requirements
------------
- Python 3.7+.

Notes
-----
- `TrackResolution` is a `NamedTuple` so callers can unpack it or access the
  fields by name.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import NamedTuple


# ============================================================================
# RESOLUTION RESULT
# ============================================================================
class TrackResolution(NamedTuple):
    """Country, genre, derived macro-genre and derived scene of a track."""

    country: str
    genre: str
    macro_genre: str
    genre_scene: str
