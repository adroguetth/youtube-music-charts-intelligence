"""
Script Detection
============================================================================
Detect the writing system of an artist name and return an ISO 639-1
language code, used to prioritize the correct Wikipedia language edition.

Features
--------
- South Asian, Southeast Asian, East Asian, Middle Eastern, Cyrillic,
  Greek and Latin-accented script detection.
- Language disambiguation for Ukrainian, Bulgarian and Serbian Cyrillic.
- Returns `None` for plain ASCII Latin names so callers default to the
  English edition.

Dependencies
------------
- External: re, typing (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re
from typing import Optional


def detect_script_from_name(name: str) -> Optional[str]:
    """
    Detect the writing system of an artist name and return an ISO 639-1
    language code.

    Used to prioritize the correct Wikipedia language edition during
    lookups (e.g., `"ja"` for a name written in kana).

    Parameters
    ----------
    name : str
        Artist name string.

    Returns
    -------
    str or None
        Two-letter language code (e.g., `'ru'`, `'hi'`, `'ja'`, `'ko'`,
        `'ar'`, `'uk'`, `'es'`, `'pt'`, …), or `None` if no specific
        script or Latin-accent heuristic matched.

    Notes
    -----
    - Checks are ordered by **script specificity**; the first match wins.
    - Han characters are checked **before** Hangul on purpose: a name
      mixing Han and Hangul is classified as Korean (`"ko"`), because
      Korean names commonly mix Hanja with Hangul. Pure Hangul is also
      `"ko"`.
    - Cyrillic disambiguation uses script-specific letters before
      defaulting to Russian (`і/ї/є/ґ` → Ukrainian; `ъ` → Bulgarian;
      `ћ/ђ/џ/љ/њ` → Serbian).
    - Latin-accent heuristics are **last-resort** and crude by design:
      `ñ` → Spanish; `ç/ã/õ` → Portuguese; other accented vowels →
      Spanish. This will misclassify some French and Italian names as
      Spanish, but is acceptable for its purpose (edition selection).
    - The function returns `None` for plain ASCII Latin names so callers
      default to the English edition.
    """
    # --- South Asian scripts ---
    if re.search(r"[\u0900-\u097F]", name):
        return "hi"  # Devanagari (Hindi, Marathi, Nepali, …)
    if re.search(r"[\u0A80-\u0AFF]", name):
        return "gu"  # Gujarati
    if re.search(r"[\u0B00-\u0B7F]", name):
        return "or"  # Oriya
    if re.search(r"[\u0B80-\u0BFF]", name):
        return "ta"  # Tamil
    if re.search(r"[\u0C00-\u0C7F]", name):
        return "te"  # Telugu
    if re.search(r"[\u0C80-\u0CFF]", name):
        return "kn"  # Kannada
    if re.search(r"[\u0D00-\u0D7F]", name):
        return "ml"  # Malayalam
    if re.search(r"[\u0D80-\u0DFF]", name):
        return "si"  # Sinhala

    # --- Southeast Asian scripts ---
    if re.search(r"[\u0E00-\u0E7F]", name):
        return "th"  # Thai
    if re.search(r"[\u0F00-\u0FFF]", name):
        return "bo"  # Tibetan
    if re.search(r"[\u1000-\u109F]", name):
        return "my"  # Burmese
    if re.search(r"[\u1780-\u17FF]", name):
        return "km"  # Khmer

    # --- East Asian scripts ---
    if re.search(r"[\u3040-\u309F\u30A0-\u30FF]", name):
        return "ja"  # Japanese (Hiragana / Katakana)
    if re.search(r"[\u4E00-\u9FFF]", name):
        # Han characters: distinguish Korean (Hanja) from Chinese
        if re.search(r"[\uAC00-\uD7AF]", name):
            return "ko"
        return "zh"
    if re.search(r"[\uAC00-\uD7AF]", name):
        return "ko"  # Pure Hangul

    # --- Middle Eastern scripts ---
    if (
        re.search(r"[\u0600-\u06FF]", name)
        or re.search(r"[\u0750-\u077F]", name)
    ):
        # Urdu-specific letters: گ چ پ ژ
        if re.search(r"[گچپژ]", name):
            return "ur"
        return "ar"

    # --- Cyrillic (with language disambiguation) ---
    if re.search(r"[\u0400-\u04FF]", name):
        if re.search(r"[іїєґ]", name, re.IGNORECASE):
            return "uk"  # Ukrainian
        if re.search(r"ъ", name, re.IGNORECASE):
            return "bg"  # Bulgarian
        if re.search(r"[ћђџљњ]", name, re.IGNORECASE):
            return "sr"  # Serbian
        return "ru"  # Default Cyrillic

    # --- Greek ---
    if re.search(r"[\u0370-\u03FF]", name):
        return "el"

    # --- Latin-accent heuristics (last resort) ---
    if re.search(r"ñ", name, re.IGNORECASE):
        return "es"  # Spanish ñ
    if re.search(r"[çãõ]", name, re.IGNORECASE):
        return "pt"  # Portuguese
    if re.search(r"[áéíóúâêôàèìòùäëïöü]", name, re.IGNORECASE):
        return "es"  # Other Latin accents (crude heuristic)

    return None
