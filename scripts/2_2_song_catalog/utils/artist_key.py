"""
Artist Key
============================================================================
Artist name normalization and identity-key helpers shared with Script 2.1.

Features
--------
- Normalizes raw artist names for fuzzy matching (`normalize_name`).
- Builds the canonical identity key (`artist_key`) used by the catalog lookup.
- Folds accents, removes apostrophes, expands `&` to `and` and separates
  non-alphanumeric characters into tokens.
- Preserves tokens with intentional mixed case such as `LiSA`.

Dependencies
------------
- Internal: none.
- External: re, unicodedata, typing (stdlib).
- Downstream: `artist_parser`, `storage.artist_lookup`, `resolver.artist_info`.

Requirements
------------
- Python 3.7+.

Notes
-----
- `artist_key()` mirrors Script 2.1's `name_key` column so the chart side and
  the metadata side reduce to the same key.
- `normalize_name()` lowercases and strips punctuation but preserves accented
  letters; the catalog lookup uses `artist_key()`.
- Token-level case folding only applies to all-upper, all-lower and title-case
  tokens, keeping intentionally mixed-case names distinct.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re
import unicodedata
from typing import List


# ============================================================================
# NAME NORMALIZATION
# ============================================================================
def normalize_name(name: str) -> str:
    """
    Normalize an artist name for fuzzy matching against the artist database.

    The normalization:
    1. Converts to lowercase.
    2. Collapses multiple whitespace characters into a single space.
    3. Removes ALL non-word characters except spaces (punctuation, accents,
       symbols).
    4. Strips leading and trailing whitespace.

    Parameters
    ----------
    name : str
        Raw artist name string. May be None.

    Returns
    -------
    str
        Normalized name suitable for dict lookup. Returns an empty string if
        the input is None or empty.
    """
    if name is None:
        return ""

    # Lowercase, collapse whitespace, strip
    name = re.sub(r"\s+", " ", str(name)).strip().lower()

    # Remove all non-word characters except spaces
    name = re.sub(r"[^\w\s]", "", name)

    return name


# ============================================================================
# ARTIST IDENTITY KEY (parity with Script 2.1 `name_key`)
# ============================================================================
def _name_tokens(name: str) -> List[str]:
    """
    Split an artist name into accent-folded, punctuation-free tokens.

    Parameters
    ----------
    name : str
        Raw artist name.

    Returns
    -------
    list of str
        Tokens with combining marks removed, apostrophes deleted and every
        non-alphanumeric character converted to a token separator. The
        ampersand is expanded to the word `and` before tokenization so that
        `A & B` and `A and B` collapse to the same key.

    Notes
    -----
    This is a byte-compatible reimplementation of the tokenizer used by
    Script 2.1 to build the `name_key` column. Both stages must tokenize
    identically or the lookup keys will diverge.
    """
    if not name:
        return []

    text = unicodedata.normalize("NFKD", str(name))
    text = "".join(
        char for char in text if not unicodedata.combining(char)
    )
    text = text.replace("'", "").replace("\u2019", "")
    text = text.replace("&", " and ")

    return "".join(
        char if char.isalnum() else " " for char in text
    ).split()


def artist_key(name: str) -> str:
    """
    Build the canonical artist identity key shared with Script 2.1.

    The transformation mirrors `artist_key()` from
    `scripts/2_1_country_genre/utils/text_utils/artist_identity.py` so the
    chart side and the metadata side produce identical keys:

    1. Unicode NFKD decomposition and combining-mark removal (accents are
       folded, not preserved).
    2. Straight and typographic apostrophes are removed.
    3. `&` is expanded to `and`.
    4. Every non-alphanumeric character becomes a token separator.
    5. Tokens using a decorative case pattern (all upper, all lower or
       title case) are case-folded; tokens with intentional internal mixed
       case, such as `LiSA`, keep their case so they do not collide with a
       different artist such as `LISA`.

    Parameters
    ----------
    name : str
        Raw artist name, or an already-normalized `name_key`.

    Returns
    -------
    str
        Comparison key, or an empty string for falsy input.

    Notes
    -----
    The function is idempotent for keys already stored in `name_key`
    (`shakira` -> `shakira`, `t m revolution` -> `t m revolution`,
    `LiSA` -> `LiSA`).
    """
    folded = []
    for token in _name_tokens(name):
        if token.isupper() or token.islower() or token.istitle():
            folded.append(token.casefold())
        else:
            folded.append(token)
    return " ".join(folded)
