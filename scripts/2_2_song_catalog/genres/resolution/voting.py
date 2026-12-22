"""
Genre Resolution Voting
============================================================================
Majority and weighted-leader helpers for multi-artist tracks.

Features
--------
- Computes strict majorities over a list of votes.
- Applies role weights (main x1.5, collaborator x0.5) and Script 2.1 source
  multipliers to each collaborator.
- Accumulates macro-level and genre-level weighted votes.
- Selects a strict leader; a tie returns no winner.

Dependencies
------------
- Internal: `..` (`GENRE_TO_MACRO`), `.constants` (`SOURCE_MULTIPLIERS`).
- External: typing (stdlib).
- Downstream: `resolution`.

Requirements
------------
- None.

Notes
-----
- Votes are counted per occurrence, so two artists with the same genre
  count twice. A tie can never be a strict majority.
- Each candidate arrives with a base weight (role weight) that is multiplied
  by its source multiplier.
- Source names are matched as substrings, so `MusicBrainz` and
  `musicbrainz_api` share the same multiplier.
- The macro fallback returns a genre that actually voted; it never invents
  a label.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, List, Optional, Tuple

from .. import GENRE_TO_MACRO
from .constants import SOURCE_MULTIPLIERS

# ============================================================================
# MAJORITY
# ============================================================================
def _majority(values: List[str]) -> Optional[str]:
    """Return the value held by more than half the votes, else None."""
    counts: Dict[str, int] = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    if not counts:
        return None

    value, count = max(counts.items(), key=lambda item: item[1])
    if count * 2 > len(values):
        return value
    return None


# ============================================================================
# SOURCE WEIGHTS
# ============================================================================
def _source_multiplier(source: Optional[str]) -> float:
    """Return the weight multiplier for a source label."""
    label = (source or "").lower()
    multiplier = 1.0
    for name, factor in SOURCE_MULTIPLIERS.items():
        if name in label:
            multiplier *= factor
    return multiplier


# ============================================================================
# WEIGHTED VOTES
# ============================================================================
def _weighted_votes(
    candidates: List[Tuple[str, float, Optional[str]]]
) -> Tuple[Dict[str, float], Dict[str, float]]:
    """
    Accumulate macro-level and genre-level weights from `(genre, weight,
    source)` tuples.
    """
    macro_votes: Dict[str, float] = {}
    genre_votes: Dict[str, float] = {}
    for canonical, weight, source in candidates:
        vote = weight * _source_multiplier(source)
        macro = GENRE_TO_MACRO[canonical]
        macro_votes[macro] = macro_votes.get(macro, 0.0) + vote
        genre_votes[canonical] = genre_votes.get(canonical, 0.0) + vote
    return macro_votes, genre_votes


# ============================================================================
# LEADER SELECTION
# ============================================================================
def _leader(votes: Dict[str, float]) -> Tuple[Optional[str], float]:
    """Return the strict leader of a vote table; a tie has no leader."""
    if not votes:
        return None, 0.0
    ranked = sorted(votes.items(), key=lambda item: item[1], reverse=True)
    if len(ranked) > 1 and ranked[0][1] == ranked[1][1]:
        return None, ranked[0][1]
    return ranked[0][0], ranked[0][1]


def _first_voted_in_macro(genres: List[str], macro: str) -> Optional[str]:
    """Return the first voted genre that belongs to `macro`."""
    for genre in genres:
        if GENRE_TO_MACRO.get(genre) == macro:
            return genre
    return None