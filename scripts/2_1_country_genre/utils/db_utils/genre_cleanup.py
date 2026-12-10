"""
Weighted Genre Voting
============================================================================
Select a single winning canonical genre from heterogeneous candidate votes.

Candidates arrive as `(raw_genre, weight, source)` triples gathered by
`search.py`. This module applies the scoring rules, selects the winning
canonical genre, and derives its macro-genre from `GENRE_TO_MACRO`.

Features
--------
- Per-source multipliers (`musicbrainz` x1.5, `wikidata` x1.3,
  `infobox` x1.2).
- Scene-specific term bonuses that boost weight and, in some cases, force
  the correct macro (`reggaeton`/`trap latino`, `k-pop`, `j-pop`,
  `sertanejo`, `afrobeats`, etc.).
- Country priority boosts via `COUNTRY_GENRE_PRIORITY`, ranked
  multiplicatively (rank 1 x2.0, rank 2 x1.5, others x1.2).
- Country-specific keyword rules via `COUNTRY_SPECIFIC_RULES`
  (`force_macro`, `prefer_genre`, `map_generic_to`, `bonus_extra`).
- Script-aware bonuses when the detected script matches the resolved
  country.

Dependencies
------------
- Internal: `..genres` (GENRE_TO_MACRO),
  `..genres.country_generic_remap` (country_generic_macro),
  `..genres.macro_genres` (MACRO_GENRES),
  `..genres.regional_macros` (COUNTRY_GENRE_PRIORITY,
  COUNTRY_SPECIFIC_RULES, DEFAULT_GENRE_PRIORITY),
  `.normalization` (detect_genre, _representative_genre).
- External: collections, typing (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from collections import defaultdict
from typing import List, Optional, Tuple

from ..genres import GENRE_TO_MACRO
from ..genres.country_generic_remap import (
    country_generic_genre,
    country_generic_macro,
)
from ..genres.macro_genres import MACRO_GENRES
from ..genres.regional_macros import (
    COUNTRY_GENRE_PRIORITY,
    COUNTRY_SPECIFIC_RULES,
    DEFAULT_GENRE_PRIORITY,
)
from .normalization import _representative_genre, detect_genre

_SOURCE_MULTIPLIERS = {
    "musicbrainz": 1.5,
    "wikidata": 1.3,
    "infobox": 1.2,
}

_SCENE_BONUSES = [
    (
        ["reggaeton", "reggaetón", "regueton", "reguetón", "trap latino",
         "urbano", "dembow", "perreo"],
        1.4,
        "Reggaetón/Trap Latino",
    ),
    (
        ["k-pop", "kpop", "korean pop", "k-rap", "k-r&b"],
        1.4,
        "K-Pop/K-Rock",
    ),
    (
        ["j-pop", "jpop", "japanese pop"],
        1.4,
        "J-Pop/J-Rock",
    ),
    (
        ["indian", "bollywood", "punjabi", "bhangra"],
        1.3,
        None,
    ),
    (
        ["pakistani pop", "urdu", "lollywood"],
        1.3,
        None,
    ),
    (
        ["bangladeshi pop", "bengali"],
        1.3,
        None,
    ),
    (
        ["sertanejo", "funk brasileiro", "funk carioca", "funk"],
        1.4,
        None,
    ),
    (
        ["afrobeats", "naija", "amapiano"],
        1.4,
        None,
    ),
]

_SCRIPT_COUNTRY_BOOSTS = [
    (["hi", "ta", "te", "ml", "kn", "gu", "or", "bn"],
     ["India", "Pakistan", "Bangladesh"],
     ["Indian Pop", "Pakistani Pop", "Bangladeshi Pop/Rock"],
     1.2),
    (["ko"], ["South Korea"], ["K-Pop/K-Rock"], 1.2),
    (["ja"], ["Japan"], ["J-Pop/J-Rock"], 1.2),
    (["zh"], ["China"], ["C-Pop/C-Rock"], 1.2),
    (["mn"], ["Mongolia"], ["Mongolian Pop/Rock/Metal"], 1.2),
    (["ar"],
     ["Egypt", "Saudi Arabia", "UAE", "Morocco", "Algeria", "Tunisia"],
     ["Arabic Pop/Rock"],
     1.2),
    (["tr"], ["Turkey"], ["Turkish Pop/Rock"], 1.2),
    (["kk"], ["Kazakhstan"], ["Q-pop/Q-rock"], 1.2),
]

_COUNTRY_PRIORITY_MULTIPLIERS = {0: 2.0, 1: 1.5}
_COUNTRY_PRIORITY_DEFAULT_MULTIPLIER = 1.2


def _apply_source_multipliers(subgenre: str, source: str, weight: float) -> float:
    for source_key, multiplier in _SOURCE_MULTIPLIERS.items():
        if source_key in source:
            weight *= multiplier
    return weight


def _apply_scene_bonuses(
    subgenre: str, weight: float
) -> Tuple[float, Optional[str]]:
    sub_lower = subgenre.lower()
    override = None

    for keywords, multiplier, override_macro in _SCENE_BONUSES:
        if any(term in sub_lower for term in keywords):
            weight *= multiplier
            if override_macro:
                override = override_macro
            break

    return weight, override


def select_primary_genre(
    artist: str,
    genre_candidates: List[Tuple[str, int, str]],
    country: Optional[str] = None,
    detected_lang: Optional[str] = None,
) -> Optional[Tuple[str, str]]:
    """
    Choose the winning canonical genre and derive its macro-genre.

    Parameters
    ----------
    artist : str
        Artist name (used only for logging parity with the caller).
    genre_candidates : list of tuple
        Candidate triples `(raw_genre, weight, source)`.
    country : str, optional
        Country of origin used by the country priority and force rules.
    detected_lang : str, optional
        Script language code used by the cross-script boosts.

    Returns
    -------
    tuple of (str, str) or None
        `(canonical_genre, macro_genre)`, or None when no candidate resolves.

    Notes
    -----
    Scoring still uses macro-level signals (country priority, scene bonuses
    and force rules) as weights. The selected value is the winning canonical
    genre, and the returned macro-genre is always derived from it with
    `GENRE_TO_MACRO`. If a rule forced a macro that no candidate maps to, a
    registered representative genre for that macro is selected so the
    persisted pair always stays consistent.
    """
    if not genre_candidates:
        return None

    macro_votes: defaultdict[str, float] = defaultdict(float)
    genre_votes: defaultdict[str, float] = defaultdict(float)

    for subgenre, weight, source in genre_candidates:
        canonical = country_generic_genre(subgenre, country)
        if not canonical:
            canonical = detect_genre(subgenre)
        macro = GENRE_TO_MACRO.get(canonical) if canonical else None

        if canonical and macro:
            final_weight = _apply_source_multipliers(
                subgenre, source, float(weight)
            )
            final_weight, override = _apply_scene_bonuses(
                subgenre, final_weight
            )
            if override:
                macro = override
            else:
                genre_votes[canonical] += final_weight
            macro_votes[macro] += final_weight
        else:
            for known_macro in MACRO_GENRES:
                if subgenre.lower() == known_macro.lower():
                    macro_votes[known_macro] += float(weight)
                    break

    if country:
        # Generic macros that the country remaps locally (for example `Pop`
        # in India, which is `Indian Pop`) vote for the local macro too.
        # `map_generic_from` keeps the remap narrow.
        for subgenre, weight, _ in genre_candidates:
            canonical = country_generic_genre(subgenre, country)
            if not canonical:
                canonical = detect_genre(subgenre)
            macro = GENRE_TO_MACRO.get(canonical) if canonical else None
            mapped = country_generic_macro(macro, country)
            if mapped:
                macro_votes[mapped] += float(weight)

    if country and macro_votes:
        priority = COUNTRY_GENRE_PRIORITY.get(country, DEFAULT_GENRE_PRIORITY)
        for macro in list(macro_votes.keys()):
            if macro in priority:
                idx = priority.index(macro)
                multiplier = _COUNTRY_PRIORITY_MULTIPLIERS.get(
                    idx, _COUNTRY_PRIORITY_DEFAULT_MULTIPLIER
                )
                macro_votes[macro] *= multiplier

    if country and macro_votes and country in COUNTRY_SPECIFIC_RULES:
        rule = COUNTRY_SPECIFIC_RULES[country]
        for macro in list(macro_votes.keys()):
            for subgenre, _, _ in genre_candidates:
                sub_lower = subgenre.lower()
                if any(kw in sub_lower for kw in rule["keywords"]):
                    if "force_macro" in rule and macro != rule["force_macro"]:
                        peso = macro_votes.pop(macro, 0.0)
                        macro_votes[rule["force_macro"]] += (
                            peso * rule["bonus_extra"]
                        )
                    elif "prefer_genre" in rule and macro == rule["prefer_genre"]:
                        macro_votes[macro] *= rule["bonus_extra"]
                    else:
                        macro_votes[macro] *= rule["bonus_extra"]
                    break

    if detected_lang and country:
        for scripts, countries, macros, multiplier in _SCRIPT_COUNTRY_BOOSTS:
            if detected_lang in scripts and country in countries:
                for m in macros:
                    if m in macro_votes:
                        macro_votes[m] *= multiplier

    if not macro_votes:
        return None

    winner_macro = max(macro_votes.items(), key=lambda x: x[1])[0]

    winner_genre: Optional[str] = None
    best_weight = -1.0
    for canonical, weight in genre_votes.items():
        if GENRE_TO_MACRO.get(canonical) == winner_macro and weight > best_weight:
            best_weight = weight
            winner_genre = canonical

    if not winner_genre:
        winner_genre = _representative_genre(winner_macro)

    if not winner_genre:
        return None

    # The genre is the primary value; the macro-genre is derived from it so
    # the returned pair can never disagree with `GENRE_TO_MACRO`.
    derived_macro = GENRE_TO_MACRO.get(winner_genre)
    if not derived_macro:
        return None

    return winner_genre, derived_macro
