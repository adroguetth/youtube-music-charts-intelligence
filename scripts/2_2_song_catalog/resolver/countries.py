"""
Resolver Countries
============================================================================
Country normalization, continent lookup and per-country genre fallback.

Features
--------
- Normalizes country whitespace and treats missing or `Unknown` values as
  absent.
- Maps canonical country names to continents.
- Infers a track genre from the artists of one country, falling back to the
  country's `GENRE_HIERARCHY` when no label is usable.

Dependencies
------------
- Internal: `..dictionaries.continent_map` (`COUNTRY_TO_CONTINENT`),
  `..dictionaries.genre_hierarchy` (`GENRE_HIERARCHY`, `DEFAULT_GENRE`,
  `DEFAULT_COUNTRY`), `..genres.resolution` (`resolve`,
  `canonicalize_metadata`, `scene_of_macro`, `MULTI_GENRE`).
- External: typing (stdlib).
- Downstream: `resolver.resolution`, `resolver.__init__`, `migration`.

Requirements
------------
- Python 3.7+.

Notes
-----
- The hierarchy fallback walks macro labels from most to least dominant and
  returns the first one that resolves to a canonical genre.
- Artist weights come from the caller (role weight multiplied by the source
  multiplier inside the resolution cascade).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, List, Optional, Tuple

from ..dictionaries.continent_map import COUNTRY_TO_CONTINENT
from ..dictionaries.genre_hierarchy import (
    DEFAULT_COUNTRY,
    DEFAULT_GENRE,
    GENRE_HIERARCHY,
)
from ..genres.resolution import (
    MULTI_GENRE,
    canonicalize_metadata,
    resolve,
    scene_of_macro,
)


# ============================================================================
# CONTINENT LOOKUP
# ============================================================================
def _known_country(country: Optional[str]) -> str:
    """Return a normalized country name, or empty for blank/Unknown values."""
    if country is None:
        return ""
    key = " ".join(str(country).split())
    if not key or key.lower() == "unknown":
        return ""
    return key


def get_continent(country: str) -> str:
    """
    Map a canonical country name to its continent identifier.

    Parameters
    ----------
    country : str
        Full country name (e.g., `'Brazil'`). Whitespace is normalized and
        blank or `Unknown` values map to `'Unknown'`.

    Returns
    -------
    str
        Continent label (`'Asia'`, `'America'`, `'Europe'`, `'Africa'`,
        `'Oceania'`), or `'Unknown'` if the country is not in the map.
    """
    key = _known_country(country)
    if not key:
        return "Unknown"
    return COUNTRY_TO_CONTINENT.get(key, "Unknown")


# ============================================================================
# GENRE INFERENCE
# ============================================================================
def _pick_label(artist: Dict) -> str:
    """
    Choose the label an artist votes with.

    A resolvable `genre` wins; otherwise a resolvable `macro_genre` is used.
    When neither resolves, the raw genre (or macro-genre) is preserved so the
    resolver can report it as `UNKNOWN:<label>` for traceability.
    """
    genre = (artist.get("genre") or "").strip()
    macro_genre = (artist.get("macro_genre") or "").strip()

    if genre and canonicalize_metadata(genre) is not None:
        return genre
    if macro_genre and canonicalize_metadata(macro_genre) is not None:
        return macro_genre
    return genre or macro_genre


def _default_genre(country: str) -> Tuple[str, str, str]:
    """
    Return the fallback genre tuple for a country hierarchy.

    Walks `GENRE_HIERARCHY[country]` in order and returns the first entry
    that resolves to a canonical genre, with its derived macro and scene.
    """
    key = _known_country(country)
    hierarchy = GENRE_HIERARCHY.get(key) or [DEFAULT_GENRE]
    for macro_label in hierarchy:
        genre, macro_genre, genre_scene, _normalized = resolve([macro_label])
        if genre != MULTI_GENRE:
            return genre, macro_genre, genre_scene
    return DEFAULT_GENRE, DEFAULT_GENRE, scene_of_macro(DEFAULT_GENRE)


def infer_genre_by_country(artists_info: List[Dict]) -> Tuple[str, str, str]:
    """
    Infer the genre, macro-genre and scene for artists from one country.

    Each artist contributes its detailed genre when it canonicalizes, otherwise
    its macro-genre label when that canonicalizes; its role weight (main 1.5,
    collaborator 0.5) and Script 2.1 `source` weight the vote. The cascade
    lives in `genres.resolution.resolve()`. When no artist carries a usable
    label, the country's `GENRE_HIERARCHY` provides the fallback.

    Parameters
    ----------
    artists_info : list of dict
        Artist records with keys `'name'`, `'country'`, `'genre'`,
        `'macro_genre'`, `'source'`, `'role'` and `'weight'`.

    Returns
    -------
    tuple of (str, str, str)
        `(genre, macro_genre, genre_scene)` resolved for the artists.
    """
    country = DEFAULT_COUNTRY
    for artist in artists_info:
        key = _known_country(artist.get("country"))
        if key:
            country = key
            break
    labels: List[str] = []
    sources: List[str] = []
    weights: List[float] = []
    has_usable_label = False
    for artist in artists_info:
        raw_label = _pick_label(artist)
        if not raw_label:
            continue
        labels.append(raw_label)
        sources.append(artist.get("source"))
        weight = artist.get("weight")
        weights.append(1.0 if weight is None else float(weight))
        if canonicalize_metadata(raw_label) is not None:
            has_usable_label = True

    if not has_usable_label:
        return _default_genre(country)

    genre, macro_genre, genre_scene, _normalized = resolve(
        labels, sources, weights
    )
    return genre, macro_genre, genre_scene
