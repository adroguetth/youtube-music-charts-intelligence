"""
Genre Resolution Cascade
============================================================================
Resolve an artist's genre by combining structured sources and AI fallbacks.

The cascade is ordered from cheapest and most reliable to most expensive:

1. MusicBrainz
2. Wikidata
3. Wikipedia (priority languages, then a fixed fallback list)
4. AI fallbacks: GPT-6 Luna -> DeepSeek -> Gemma 4 -> Muse Spark ->
   GPT-OSS -> Qwen (the last two wait 10s each for the Groq free quota)
5. Country priority fallback
6. Weighted voting over the collected candidates

Structured candidates are collected first; labels that cannot be mapped to
the taxonomy are discarded, and the AI cascade runs only when no usable
structured candidate remains.

Features
--------
- Name variations capped per source to bound network cost.
- Early exit once enough candidates (`_MIN_CANDIDATES`) have been gathered.
- Adaptive Wikipedia language priority based on the resolved country.
- AI fallbacks that stop at the first mapped, non-empty result.
- Country priority fallback that returns a registered representative genre.

Dependencies
------------
- Internal: `..apis.*`, `..config` (logger), `..genres.regional_macros`
  (COUNTRY_GENRE_PRIORITY, DEFAULT_GENRE_PRIORITY), `..utils.text_utils`,
  `.normalization` (_representative_genre), `.validation`
  (_filter_usable_candidates, _resolve_raw_genre,
  _looks_like_artist_name_copy), `.voting`.
- External: time, typing (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import time
from typing import List, Optional, Tuple

from ..apis.deepseek import search_deepseek_fallback
from ..apis.gemma4 import search_gemma4_fallback
from ..apis.gpt_oss import search_groq_fallback
from ..apis.muse import search_muse_fallback
from ..apis.musicbrainz import search_musicbrainz_genre_cached
from ..apis.openai_luna import search_openai_luna_fallback
from ..apis.qwen import search_qwen_fallback
from ..apis.wikidata import search_wikidata_genre_cached
from ..apis.wikipedia import (
    search_wikipedia_infobox_genre_cached,
    search_wikipedia_summary_genre_cached,
)
from ..config import logger
from ..genres.regional_macros import (
    COUNTRY_GENRE_PRIORITY,
    DEFAULT_GENRE_PRIORITY,
)
from ..utils.text_utils import (
    detect_script_from_name,
    generate_all_variations,
)
from .normalization import _representative_genre
from .validation import (
    _filter_usable_candidates,
    _looks_like_artist_name_copy,
    _resolve_raw_genre,
)
from .voting import select_primary_genre

# ============================================================================
# CONSTANTS
# ============================================================================
_MAX_VARIATIONS_STRUCTURED = 2
_MAX_VARIATIONS_WIKIPEDIA = 1
_MIN_CANDIDATES = 3

_MUSICBRAINZ_RATE_LIMIT_SECONDS = 0.5
_WIKIDATA_RATE_LIMIT_SECONDS = 0.5
_WIKIPEDIA_RATE_LIMIT_SECONDS = 0.3

_COUNTRY_LANG_MAP = {
    "India": ["hi", "ta", "te", "ml", "kn", "gu", "or", "bn", "en"],
    "Pakistan": ["ur", "en"],
    "Bangladesh": ["bn", "en"],
    "South Korea": ["ko", "en"],
    "Japan": ["ja", "en"],
    "China": ["zh", "en"],
    "Mongolia": ["mn", "en"],
    "Kazakhstan": ["kk", "ru", "en"],
    "Nepal": ["ne", "en"],
    "Russia": ["ru", "en"],
    "Ukraine": ["uk", "ru", "en"],
    "Brazil": ["pt", "en"],
    "Mexico": ["es", "en"],
    "Spain": ["es", "en"],
    "France": ["fr", "en"],
    "Germany": ["de", "en"],
    "Italy": ["it", "en"],
    "Turkey": ["tr", "en"],
    "Egypt": ["ar", "en"],
    "Israel": ["he", "en"],
}

_OTHER_LANGUAGES = ["es", "pt", "fr", "de", "it", "ru", "ar", "zh", "ja", "ko"]

# ============================================================================
# WIKIPEDIA COLLECTION
# ============================================================================
def _collect_wikipedia_candidates(
    variations: List[str],
    priority_langs: List[str],
    all_candidates: List[Tuple[str, int, str]],
) -> None:
    for var in variations[:_MAX_VARIATIONS_WIKIPEDIA]:
        for lang in priority_langs:
            candidates = search_wikipedia_infobox_genre_cached(var, lang)
            all_candidates.extend(candidates)
            if len(all_candidates) >= _MIN_CANDIDATES:
                return

            if not candidates:
                candidates = search_wikipedia_summary_genre_cached(var, lang)
                all_candidates.extend(candidates)
            if len(all_candidates) >= _MIN_CANDIDATES:
                return

            time.sleep(_WIKIPEDIA_RATE_LIMIT_SECONDS)


# ============================================================================
# AI FALLBACK
# ============================================================================
def _try_ai_fallback(
    artist: str,
    country: Optional[str],
    fallback_name: str,
    fallback_fn,
    source_label: str,
) -> Optional[Tuple[str, str, str]]:
    """
    Query one AI provider and return `(genre, macro_genre, source)`.

    Returns None when the provider is unavailable, returns an empty genre,
    raises an error, times out or yields a label that cannot be mapped to
    the taxonomy. The caller then tries the next provider; the cascade only
    stops when every provider has failed.
    """
    logger.debug(
        f"  🔍 Using {fallback_name} fallback for genre: {artist} "
        f"(country: {country})"
    )
    try:
        _, genre, _ = fallback_fn(artist, context_country=country)
    except Exception as exc:
        logger.debug(
            f"  ⚠️ {fallback_name} genre fallback failed for {artist}: {exc}"
        )
        return None

    if not genre:
        return None

    canonical, macro = _resolve_raw_genre(genre, country)
    if canonical and macro:
        logger.info(
            f"  🤖 {fallback_name} genre for {artist}: {canonical} / "
            f"{macro} (from: {genre})"
        )
        return canonical, macro, f"{source_label} (genre: {genre})"

    if _looks_like_artist_name_copy(artist, genre):
        logger.debug(
            f"  ⚠️ {fallback_name} copied the artist name as genre for "
            f"{artist}: {genre} (rejected)"
        )
    else:
        logger.debug(
            f"  ⚠️ {fallback_name} returned unmapped genre for {artist}: "
            f"{genre} (rejected)"
        )
    return None


# ============================================================================
# ORCHESTRATION
# ============================================================================
def search_artist_genre(
    artist: str, country: Optional[str] = None
) -> Tuple[Optional[str], Optional[str], str]:
    """
    Resolve an artist's canonical genre, macro-genre and source.

    Returns
    -------
    tuple of (str or None, str or None, str)
        `(genre, macro_genre, source)` where `genre` is the specific
        canonical genre, `macro_genre` is derived from `GENRE_TO_MACRO`, and
        `source` describes the winning source. Both genre and macro are
        None when no source matched.
    """
    all_candidates: List[Tuple[str, int, str]] = []
    variations = generate_all_variations(artist)
    detected_lang = detect_script_from_name(artist)

    # --- 1. MusicBrainz ---
    for var in variations[:_MAX_VARIATIONS_STRUCTURED]:
        candidates = search_musicbrainz_genre_cached(var)
        all_candidates.extend(candidates)
        if candidates:
            break
        time.sleep(_MUSICBRAINZ_RATE_LIMIT_SECONDS)

    # --- 2. Wikidata ---
    if not all_candidates:
        for var in variations[:_MAX_VARIATIONS_STRUCTURED]:
            candidates = search_wikidata_genre_cached(var)
            all_candidates.extend(candidates)
            if candidates:
                break
            time.sleep(_WIKIDATA_RATE_LIMIT_SECONDS)

    # --- 3. Wikipedia ---
    priority_langs: List[str] = []
    if country:
        priority_langs.extend(
            _COUNTRY_LANG_MAP.get(country, ["en", "es"])
        )
    else:
        if detected_lang:
            priority_langs.append(detected_lang)
        priority_langs.append("en")

    priority_langs = list(dict.fromkeys(priority_langs))

    if len(all_candidates) < _MIN_CANDIDATES:
        _collect_wikipedia_candidates(
            variations, priority_langs, all_candidates
        )

    if len(all_candidates) < _MIN_CANDIDATES:
        other_langs = [
            lang for lang in _OTHER_LANGUAGES if lang not in priority_langs
        ]
        _collect_wikipedia_candidates(
            variations, other_langs, all_candidates
        )

    # --- 3b. Drop structured labels outside the taxonomy ---
    # A source may return a label the dictionary does not know (for example
    # `A Cappella`). Keeping it would block the AI and country fallbacks and
    # leave voting with nothing usable, so it is discarded here instead.
    all_candidates = _filter_usable_candidates(all_candidates)

    # --- 4. AI fallbacks: GPT-6 Luna -> DeepSeek -> Gemma 4 -> Muse ->
    #        GPT-OSS -> Qwen. The last two are Groq-based and wait 10s
    #        inside their clients to respect the free-plan quota.
    if not all_candidates:
        fallbacks = (
            ("GPT-6-Luna", search_openai_luna_fallback,
             "OpenAI GPT-6 Luna API"),
            ("DeepSeek", search_deepseek_fallback, "DeepSeek API"),
            ("Gemma 4", search_gemma4_fallback, "Gemma 4 Google Search API"),
            ("Muse Spark", search_muse_fallback, "Muse Spark API"),
            ("GPT-OSS", search_groq_fallback, "GPT-OSS API"),
            ("Qwen", search_qwen_fallback, "Qwen API"),
        )
        for fallback_name, fallback_fn, source_label in fallbacks:
            result = _try_ai_fallback(
                artist, country, fallback_name, fallback_fn, source_label
            )
            if result:
                return result
            logger.info(
                f"  ↪️ {fallback_name}: no usable genre for {artist}; "
                "trying next provider"
            )

    # --- 5. Country priority fallback ---
    if not all_candidates and country:
        priority = COUNTRY_GENRE_PRIORITY.get(
            country, DEFAULT_GENRE_PRIORITY
        )
        if priority:
            macro = priority[0]
            genre = _representative_genre(macro)
            if genre:
                return (
                    genre,
                    macro,
                    f"Genre: country fallback ({country})",
                )

    # --- 6. Weighted voting ---
    if all_candidates:
        primary = select_primary_genre(
            artist, all_candidates, country, detected_lang
        )
        if primary:
            genre, macro = primary
            sources = set(s for _, _, s in all_candidates)
            return genre, macro, f"Genre: {', '.join(sources)}"

    return None, None, "Genre not found"
