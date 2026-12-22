"""
Resolver Resolution
============================================================================
Country selection and country-first genre resolution for a track.

Features
--------
- Applies the country-selection rules (absolute majority, exact 50/50 tie
  between two known countries, `Multi-country`).
- Infers genre, macro-genre and scene from the winning country's artists.
- Returns `TrackResolution(country, genre, macro_genre, genre_scene)`.

Dependencies
------------
- Internal: `..dictionaries.genre_hierarchy` (`DEFAULT_COUNTRY`),
  `..genres.resolution` (`MULTI_GENRE`, `MULTI_SCENE`), `.countries`
  (`_known_country`, `_default_genre`, `infer_genre_by_country`),
  `.models` (`TrackResolution`).
- External: collections, typing (stdlib).
- Downstream: `resolver.__init__`, `migration`, `utils.db_utils`.

Requirements
------------
- Python 3.7+.

Notes
-----
- Shares are computed over artists with a known country. Artists whose
  country is `None`, blank or `Unknown` are excluded from the vote and its
  denominator.
- Rule 1 requires strictly more than 50% of the known artists. Rule 2 covers
  the exact 50/50 split between two known countries.
- The former relative-majority continent rule is unreachable once shares
  are computed over known artists (with at most two countries the leader
  always reaches at least 50%), so everything else falls through to
  `Multi-country`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from collections import Counter
from typing import Dict, List

from ..dictionaries.genre_hierarchy import DEFAULT_COUNTRY
from ..genres.resolution import MULTI_GENRE, MULTI_SCENE
from .countries import (
    _default_genre,
    _known_country,
    infer_genre_by_country,
)
from .models import TrackResolution


# ============================================================================
# COUNTRY AND GENRE RESOLUTION
# ============================================================================
def resolve_country_and_genre(artists_info: List[Dict]) -> TrackResolution:
    """
    Resolve country and genre for a potentially multi-artist track.

    Country follows the collaboration weight algorithm over artists with a
    known country:

        Rule 1 — Absolute majority (>50%): majority country.
        Rule 2 — Exact 50/50 split between 2 known countries: majority
                 country.
        Rule 4 — Everything else: `'Multi-country'`.

    Artists whose country is `None`, blank or `Unknown` do not vote and are
    excluded from the share denominator. The former Rule 3 (relative
    majority on one continent) is unreachable under this rule and its cases
    fall through to Rule 4.

    The genre is then resolved genre-first from the artists of the selected
    country. Rule 4 returns `'Multi-genre'` and `'Multi-scene'`.

    Parameters
    ----------
    artists_info : list of dict
        Artist records with keys `'name'`, `'country'`, `'genre'`,
        `'macro_genre'` and `'source'`.

    Returns
    -------
    TrackResolution
        Named tuple `(country, genre, macro_genre, genre_scene)`. When no
        artist information is available it returns the default country and
        `DEFAULT_GENRE`.
    """
    if not artists_info:
        genre, macro_genre, genre_scene = _default_genre(DEFAULT_COUNTRY)
        return TrackResolution(
            DEFAULT_COUNTRY, genre, macro_genre, genre_scene
        )

    if len(artists_info) == 1:
        info = artists_info[0]
        country = _known_country(info.get("country")) or DEFAULT_COUNTRY
        genre, macro_genre, genre_scene = infer_genre_by_country([info])
        return TrackResolution(country, genre, macro_genre, genre_scene)

    known = []
    for artist in artists_info:
        key = _known_country(artist.get("country"))
        if key:
            if key != artist.get("country"):
                artist = {**artist, "country": key}
            known.append(artist)
    if not known:
        genre, macro_genre, genre_scene = infer_genre_by_country(
            artists_info
        )
        return TrackResolution(
            DEFAULT_COUNTRY, genre, macro_genre, genre_scene
        )

    known_countries = [a["country"] for a in known]
    country_counter = Counter(known_countries)
    majority_country, majority_count = country_counter.most_common(1)[0]
    majority_pct = majority_count / len(known)
    distinct_countries = len(country_counter)
    majority_artists = [
        a for a in known if a["country"] == majority_country
    ]

    if majority_pct > 0.5 or (
        majority_pct == 0.5 and distinct_countries == 2
    ):
        genre, macro_genre, genre_scene = infer_genre_by_country(
            majority_artists
        )
        return TrackResolution(
            majority_country, genre, macro_genre, genre_scene
        )

    return TrackResolution(
        "Multi-country", MULTI_GENRE, MULTI_GENRE, MULTI_SCENE
    )
