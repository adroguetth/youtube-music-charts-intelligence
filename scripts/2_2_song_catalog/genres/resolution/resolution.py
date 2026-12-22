"""
Genre Resolution Algorithm
============================================================================
Genre-first resolution of a track from one raw label per artist.

Features
--------
- Resolves any number of raw genre labels with optional source metadata.
- Accepts Script 2.1 detailed genres and macro-genre labels.
- Applies majority and weighted-leader rules using the shared taxonomy.
- Derives `macro_genre` and `genre_scene` from the resolved genre.
- Reports unknown labels as `UNKNOWN:<label>` without using them as evidence.

Dependencies
------------
- Internal: `..` (`GENRE_TO_MACRO`, `MACRO_REGIONS`), `..macro_levels`
  (`MACRO_TO_SCENE`, `REGION_TO_SCENE`), `.constants`, `.normalization`,
  `.voting`.
- External: typing (stdlib).
- Downstream: `report`, `resolver`.

Requirements
------------
- `sources`, when provided, must align with `raw_genres`.
- `weights`, when provided, must align with `raw_genres`.

Notes
-----
- Resolution order: canonical majority, weighted genre leader, leading-macro
  representative, `Multi-genre`.
- Each candidate's weighted vote is `role_weight × source_multiplier`.
- `macro_genre` is never voted; it is derived through `GENRE_TO_MACRO`.
- A macro tie has no winner, so a balanced collaboration stays
  `Multi-genre`.
- Country selection remains in `resolver.resolve_country_and_genre`; this
  module resolves only the genre of the selected country's artists.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import List, Optional, Tuple

from .. import GENRE_TO_MACRO, MACRO_REGIONS
from ..macro_levels import MACRO_TO_SCENE, REGION_TO_SCENE
from .constants import MULTI_GENRE, MULTI_SCENE
from .normalization import canonicalize_metadata
from .voting import (
    _first_voted_in_macro,
    _leader,
    _majority,
    _weighted_votes,
)


# ============================================================================
# SCENE DERIVATION
# ============================================================================
def scene_of_macro(macro_genre: str) -> str:
    """Return the scene for a macro-genre using the level metadata."""
    scene = MACRO_TO_SCENE.get(macro_genre)
    if scene:
        return scene

    region = MACRO_REGIONS.get(macro_genre)
    if region:
        return REGION_TO_SCENE.get(region, MULTI_SCENE)

    return MULTI_SCENE


# ============================================================================
# RESOLUTION CASCADE
# ============================================================================
def resolve(
    raw_genres: List[str],
    sources: Optional[List[Optional[str]]] = None,
    weights: Optional[List[Optional[float]]] = None,
) -> Tuple[str, str, str, List[str]]:
    """
    Resolve any number of raw genre labels (one per artist or source).

    `weights`, when provided, multiplies the base vote weight of each artist
    before the source multiplier is applied (for example 1.5 for the main
    artist and 0.5 for each collaborator).

    Returns:
        (genre, macro_genre, genre_scene, normalized_genres)
    """
    if sources is None:
        sources = [None] * len(raw_genres)
    elif len(sources) != len(raw_genres):
        raise ValueError("sources must be aligned with raw_genres")
    if weights is None:
        weights = [1.0] * len(raw_genres)
    elif len(weights) != len(raw_genres):
        raise ValueError("weights must be aligned with raw_genres")

    genres: List[str] = []
    candidates: List[Tuple[str, float, Optional[str]]] = []
    unknown: List[str] = []
    for raw, source, weight in zip(raw_genres, sources, weights):
        canonical = canonicalize_metadata(raw)
        if canonical is None:
            unknown.append(f"UNKNOWN:{raw}")
        else:
            genres.append(canonical)
            candidates.append(
                (canonical, 1.0 if weight is None else float(weight), source)
            )

    normalized = genres + unknown
    if not genres:
        return MULTI_GENRE, MULTI_GENRE, MULTI_SCENE, normalized

    macros = [GENRE_TO_MACRO[genre] for genre in genres]

    genre = _majority(genres)
    if genre is None:
        macro_votes, genre_votes = _weighted_votes(candidates)
        genre, _weight = _leader(genre_votes)
        if genre is None:
            macro, _weight = _leader(macro_votes)
            if macro is not None:
                genre = _first_voted_in_macro(genres, macro)
            if genre is None:
                genre = MULTI_GENRE

    macro = GENRE_TO_MACRO.get(genre, MULTI_GENRE)

    if macro != MULTI_GENRE:
        scene = scene_of_macro(macro)
    else:
        scenes = {scene_of_macro(macro_value) for macro_value in macros}
        scene = scenes.pop() if len(scenes) == 1 else MULTI_SCENE

    return genre, macro, scene, normalized
