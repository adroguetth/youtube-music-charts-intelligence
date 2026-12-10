"""
Text Normalization
============================================================================
Fast, aggressive text normalization used for cache keys and equality
comparisons across the artist pipeline.

The output is intended for **comparison**, not for display or storage.
Never use it as a display name.

Features
--------
- Lowercasing and whitespace collapsing.
- Edge-only punctuation stripping; internal punctuation is preserved so
  `"AC/DC"` stays `"ac/dc"` and `"Jay-Z"` stays `"jay-z"`.

Dependencies
------------
- External: re (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re

# Leading/trailing punctuation removed by `normalize_text`. Internal
# punctuation is intentionally preserved.
_EDGE_PUNCTUATION = '.,;:¿?¡!()[]"\'«»…–—'


def normalize_text(text: str) -> str:
    """
    Normalize a text string for comparison and lookup.

    Lowercases, collapses whitespace, and strips a fixed set of leading and
    trailing punctuation. Internal punctuation is **preserved** so that
    names like `"AC/DC"` and `"Jay-Z"` remain distinguishable.

    Parameters
    ----------
    text : str
        Raw input string.

    Returns
    -------
    str
        Cleaned and normalized string. Empty string for falsy input.

    Notes
    -----
    - The output is intended for **comparison**, not display. Never store
      or display it as an artist name.
    - Whitespace runs (including tabs and newlines) are collapsed to a
      single space.
    - Edge punctuation is stripped via `str.strip()` with a fixed
      character set (`_EDGE_PUNCTUATION`); internal punctuation is
      untouched.
    """
    if not text:
        return ""
    text = text.lower().strip()
    text = re.sub(r"\s+", " ", text)
    text = text.strip(_EDGE_PUNCTUATION)
    return text
