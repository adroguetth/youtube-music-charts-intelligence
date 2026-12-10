"""
Artist Identity
============================================================================
Build a stable comparison key for artist names and choose the best display
spelling among variants.

Chart sources disagree on punctuation, accents, spacing and letter case:
`Boney M.` vs `Boney M`, `Lenin Ramírez` vs `Lenin Ramirez`,
`T.M. Revolution` vs `T.M.Revolution`, or `Mc Iguinho CT` vs
`Mc Iguinho Ct`. This module turns those spellings into one key so the
database can merge them and future runs can find the existing row.

Features
--------
- Unicode accent folding and invisible-format removal.
- Punctuation and whitespace normalization.
- Token-level case folding that preserves intentionally mixed-case names
  such as `LiSA` (distinct from `LISA`).
- A case-preserving key to distinguish accent/punctuation variants from
  case-only variants when countries conflict.
- Conservative fuzzy matching for one-character spelling variants.
- Deterministic display-name selection among duplicates.

Dependencies
------------
- External: re, unicodedata, typing (stdlib).

Notes
-----
- `artist_key()` is for comparison and storage only; never display it.
- Fuzzy matching only applies to multi-token names with one changed token
  of at least four characters. Single-token names are not fuzzy-matched to
  avoid collisions between short stage names.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re
import unicodedata
from typing import List

_MIN_FUZZY_TOKEN_LENGTH = 4
_MIN_FUZZY_KEY_LENGTH = 8


def _name_tokens(name: str) -> List[str]:
    """Split an artist name into accent-folded, punctuation-free tokens."""
    if not name:
        return []

    text = unicodedata.normalize("NFKD", name)
    text = "".join(
        char for char in text if not unicodedata.combining(char)
    )
    text = text.replace("'", "").replace("\u2019", "")
    text = text.replace("&", " and ")

    cleaned = []
    for char in text:
        if char.isalnum():
            cleaned.append(char)
        else:
            cleaned.append(" ")

    return "".join(cleaned).split()


def _format_key(tokens: List[str], fold_case: bool) -> str:
    """Join tokens, optionally folding decorative case patterns."""
    if not fold_case:
        return " ".join(tokens)

    normalized = []
    for token in tokens:
        if token.isupper() or token.islower() or token.istitle():
            normalized.append(token.casefold())
        else:
            normalized.append(token)
    return " ".join(normalized)


def artist_key(name: str) -> str:
    """
    Return a comparison key for an artist name.

    The key folds accents, removes apostrophes, turns punctuation and
    whitespace into single spaces, and lowercases tokens that use a
    decorative case pattern (all upper, all lower or title case). Tokens
    with intentional internal mixed case, such as `LiSA`, keep their case
    so they do not collide with a different artist such as `LISA`.

    Parameters
    ----------
    name : str
        Raw artist name.

    Returns
    -------
    str
        Comparison key, or an empty string for falsy input.

    Notes
    -----
    - `Boney M.` and `Boney M` share one key.
    - `Lenin Ramírez` and `Lenin Ramirez` share one key.
    - `T.M. Revolution` and `T.M.Revolution` share one key.
    - `LISA` and `LiSA` do **not** share a key.
    """
    return _format_key(_name_tokens(name), fold_case=True)


def artist_key_case(name: str) -> str:
    """
    Return the accent/punctuation key without folding decorative case.

    Two names with the same `artist_key` but different `artist_key_case`
    differ only by letter case, so the cleanup pass may keep them separate
    when their resolved countries conflict (for example `ARASHI` in Sweden
    and `Arashi` in Japan).
    """
    return _format_key(_name_tokens(name), fold_case=False)


def _levenshtein_within_one(first: str, second: str) -> bool:
    """Return True when two strings differ by at most one edit."""
    if first == second:
        return True

    if len(first) == len(second):
        return sum(a != b for a, b in zip(first, second)) == 1

    if abs(len(first) - len(second)) != 1:
        return False

    if len(first) > len(second):
        first, second = second, first

    index_first = 0
    index_second = 0
    skipped = False
    while index_first < len(first) and index_second < len(second):
        if first[index_first] == second[index_second]:
            index_first += 1
            index_second += 1
        elif skipped:
            return False
        else:
            skipped = True
            index_second += 1

    return True


def keys_are_similar(first: str, second: str) -> bool:
    """
    Return True for a conservative one-character spelling variation.

    Both keys must have the same number of tokens (at least two), share at
    least one identical token, and differ in exactly one token. The changed
    token must be at least four characters long and differ by at most one
    insertion, deletion or substitution.

    This catches `Srinidhi Narella` vs `Srinidhi Nerella` while rejecting
    short collisions such as `Boney M` vs `Boney N`.
    """
    if not first or not second:
        return False
    if first == second:
        return True

    first_tokens = first.split()
    second_tokens = second.split()
    if len(first_tokens) != len(second_tokens):
        return False
    if len(first_tokens) < 2:
        return False
    if min(len(first), len(second)) < _MIN_FUZZY_KEY_LENGTH:
        return False

    differing = [
        (a, b)
        for a, b in zip(first_tokens, second_tokens)
        if a != b
    ]
    if len(differing) != 1:
        return False
    if not any(a == b for a, b in zip(first_tokens, second_tokens)):
        return False

    changed_first, changed_second = differing[0]
    if min(len(changed_first), len(changed_second)) < _MIN_FUZZY_TOKEN_LENGTH:
        return False
    if abs(len(changed_first) - len(changed_second)) > 1:
        return False

    return _levenshtein_within_one(changed_first, changed_second)


def artist_name_quality(name: str) -> int:
    """
    Score a display name so duplicate variants can pick the cleanest form.

    The score rewards names without trailing punctuation, without a space
    after a period, without invisible control characters, and with accented
    letters preserved. It is only used to choose among duplicates; a
    standalone name is never rewritten.
    """
    if not name:
        return 0

    score = 0
    if name.strip() == name:
        score += 1
    if name[-1] not in ".,;:":
        score += 4
    if not re.search(r"\.\s", name):
        score += 2
    if not re.search(r"\s{2,}", name):
        score += 1
    if not any(
        unicodedata.category(char).startswith("C") for char in name
    ):
        score += 2
    if any(char.isalpha() and ord(char) > 127 for char in name):
        score += 1

    return score


def choose_artist_name(names: List[str]) -> str:
    """Return the highest-quality name, preserving the first on a tie."""
    if not names:
        return ""
    return max(names, key=artist_name_quality)
