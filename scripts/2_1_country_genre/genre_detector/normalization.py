"""
Genre Normalization
============================================================================
Translate raw genre labels from any source into the project's canonical
genre vocabulary.

This module owns the single normalization contract, `detect_genre`. The
macro-genre is never resolved independently: it is always derived from the
canonical genre through `GENRE_TO_MACRO`, so the genre is primary and the
macro is a pure aggregation.

Features
--------
- Stopword filtering for generic labels that carry no taxonomic signal.
- Exact lookup against the raw variant table.
- Recognition of already-canonical display forms.
- Hyphen/space variant lookup.
- Whole-token substring fallback, longest labels first, to avoid false
  positives from short tokens.

Dependencies
------------
- Internal: `..genres` (GENRE_MAPPINGS, GENRE_TO_MACRO),
  `..genres.stopwords` (GENRE_STOPWORDS),
  `..utils.text_utils` (normalize_text).
- External: re, typing (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re
from typing import Optional, Tuple

from ..genres import GENRE_MAPPINGS, GENRE_TO_MACRO
from ..genres.stopwords import GENRE_STOPWORDS
from ..utils.text_utils import normalize_text

# Canonical genres are stored in display form (`Grunge`, `Prog Rock`), while
# lookups arrive lower-cased. This derived reverse index lets `detect_genre`
# recognize an already-canonical label without scanning the mapping table.
_CANONICAL_BY_NORMALIZED = {
    normalize_text(canonical): canonical for canonical in GENRE_TO_MACRO
}

# Pre-sort mapping keys once: substring matching scans longest labels first.
_SORTED_GENRE_VARIANTS = sorted(GENRE_MAPPINGS, key=len, reverse=True)


def _label_in_text(label: str, text: str) -> bool:
    """
    Return True when `label` occurs in `text` as a whole token sequence.

    Substring matching is a fallback for labels such as `post-grunge` or
    `rock alternativo`, but a naive `in` check also matches short variants
    inside unrelated words (`t pop` inside `alt pop`, `t-rock` inside
    `alt-rock`). Requiring non-alphanumeric boundaries on both sides keeps
    the fallback useful without those false positives.
    """
    pattern = r"(?<![a-z0-9])" + re.escape(label) + r"(?![a-z0-9])"
    return re.search(pattern, text) is not None


def detect_genre(genre_text: str) -> Optional[str]:
    """
    Map a raw genre label from any source to its canonical genre.

    This is the public normalization contract. The macro-genre is never
    resolved independently: callers read it from `GENRE_TO_MACRO` after this
    function returns a genre.

    Parameters
    ----------
    genre_text : str
        Raw genre label (for example `"post-grunge"`, `"rock alternativo"`
        or `"Bollywood"`).

    Returns
    -------
    str or None
        The canonical genre (`"Grunge"`, `"Alternative Rock"`,
        `"Bollywood"`), or None when the label is empty, a stopword or not
        present in the mapping table.

    Notes
    -----
    The lookup cascade is: normalized exact match, exact match against a
    canonical display form, longest known label contained in the input, and
    finally hyphen/space variants. Substring matching requires labels longer
    than three characters to avoid false positives from short tokens.
    """
    if not genre_text:
        return None

    text_norm = normalize_text(genre_text)

    if text_norm in GENRE_STOPWORDS:
        return None

    if text_norm in GENRE_MAPPINGS:
        return GENRE_MAPPINGS[text_norm][1]

    text_no_hyphen = text_norm.replace("-", " ")
    text_with_hyphen = text_norm.replace(" ", "-")

    # Canonical display forms are matched before substring scanning. Trying
    # the hyphen-normalized form first prevents labels such as `alt-rock`
    # from being captured by an unrelated `t-rock` variant.
    for candidate in dict.fromkeys((text_norm, text_no_hyphen)):
        canonical = _CANONICAL_BY_NORMALIZED.get(candidate)
        if canonical:
            return canonical

    # Direct key variants before the looser substring fallback.
    if text_no_hyphen != text_norm and text_no_hyphen in GENRE_MAPPINGS:
        return GENRE_MAPPINGS[text_no_hyphen][1]

    if text_with_hyphen != text_norm and text_with_hyphen in GENRE_MAPPINGS:
        return GENRE_MAPPINGS[text_with_hyphen][1]

    for genre_variant in _SORTED_GENRE_VARIANTS:
        if len(genre_variant) > 3 and _label_in_text(genre_variant, text_norm):
            return GENRE_MAPPINGS[genre_variant][1]

    return None


def normalize_genre(genre_text: str) -> Tuple[Optional[str], Optional[str]]:
    """
    Normalize a raw genre string to `(macro_genre, canonical_genre)`.

    Kept as a thin backward-compatible wrapper around `detect_genre` for
    callers that only need the pair. New code should prefer `detect_genre`
    and derive the macro-genre from `GENRE_TO_MACRO`.
    """
    canonical = detect_genre(genre_text)
    if not canonical:
        return None, None
    return GENRE_TO_MACRO.get(canonical), canonical


def _representative_genre(macro_genre: str) -> Optional[str]:
    """
    Return the first canonical genre registered for a macro-genre.

    Used only when a macro-level rule (for example `force_macro`) selects a
    macro whose candidates were not voted for directly, so the persisted
    genre still maps back to the chosen macro.
    """
    for macro, canonical, _original_variant in GENRE_MAPPINGS.values():
        if macro == macro_genre:
            return canonical
    return None
