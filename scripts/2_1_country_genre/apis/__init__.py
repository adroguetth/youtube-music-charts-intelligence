"""
API Clients - External Data Source Integrations
============================================================================
Package initialization and public API surface for all external data source
clients used in the artist metadata detection pipeline. This package
exposes cached accessors and fallback AI clients that resolve country of
origin and primary musical genre for a given artist name.

The package aggregates eight independent clients, each targeting a different
data source with different trade-offs (coverage, latency, reliability):

1. MusicBrainz — structured open music database (country + genre).
2. Wikidata — structured knowledge base (country + genre).
3. Wikipedia — free-text encyclopedia parsed via infobox and summary.
4. GPT-OSS — first AI fallback (via Groq, 120B model).
5. GPT-6 Luna — second AI fallback (via OpenAI, paid, multilingual).
6. DeepSeek — third AI fallback (country + genre).
7. Gemma 4 — fourth AI fallback (Google Search grounding, 26B model).
8. Muse Spark (Meta) — final AI fallback (country + genre, deep reasoning).
9. Qwen — retained module, not part of the active cascade.

Features
--------
- Single import surface for all detection clients.
- Cached accessors for network-bound sources (MusicBrainz, Wikidata,
  Wikipedia) to avoid redundant requests.
- Layered fallback strategy: structured sources first, then AI fallbacks
  in increasing order of cost (GPT-OSS → GPT-6 Luna → DeepSeek → Gemma 4
  → Muse).
- Explicit `__all__` export list grouped by source for discoverability.

Dependencies
------------
- Internal: `.musicbrainz`, `.wikidata`, `.wikipedia`, `.gpt_oss`,
  `.openai_luna`, `.deepseek`, `.gemma4`, `.muse`, `.qwen` (sibling modules within the
  `apis` package).
- External: none directly (re-export only; imports are resolved by each
  sibling module).

Requirements
------------
- Python 3.7+
- All dependencies required by the sibling modules must be installed
  (requests, groq SDK, openai SDK, etc.) and their corresponding API keys
  set as environment variables.

Notes
-----
- This module performs **re-exports only**; no logic is implemented here.
  Keeping it side-effect-free ensures importing `apis` never triggers
  network calls or API initialization.
- The `_get_deepseek_client` helper is re-exported with a leading
  underscore for testability, but is not part of the stable public API.
- The layering order (GPT-OSS → GPT-6 Luna → DeepSeek → Gemma 4 → Muse) reflects
  increasing cost per call and should be preserved by consumers when
  chaining fallbacks. Qwen is kept as an optional module but is no longer
  part of the active cascade.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence 
Email: adroguett.consultor@gmail.com
"""

# ============================================================================
# MUSICBRAINZ — STRUCTURED MUSIC DATABASE
# ============================================================================
from .musicbrainz import (
    extract_genre_from_musicbrainz,
    search_musicbrainz_country_cached,
    search_musicbrainz_genre_cached,
)

# ============================================================================
# WIKIDATA — STRUCTURED KNOWLEDGE BASE
# ============================================================================
from .wikidata import (
    search_wikidata_country_cached,
    search_wikidata_genre_cached,
)

# ============================================================================
# WIKIPEDIA — FREE-TEXT ENCYCLOPEDIA (INFOBOX + SUMMARY)
# ============================================================================
from .wikipedia import (
    search_wikipedia_infobox_country_cached,
    search_wikipedia_infobox_genre_cached,
    search_wikipedia_summary_country_cached,
    search_wikipedia_summary_genre_cached,
)

# ============================================================================
# AI FALLBACKS — GPT-OSS → GPT-6 LUNA → DEEPSEEK → MUSE SPARK
# ============================================================================
from .gpt_oss import search_groq_fallback
from .openai_luna import search_openai_luna_fallback
from .deepseek import _get_deepseek_client, search_deepseek_fallback
from .gemma4 import search_gemma4_fallback

# Qwen is kept for optional/manual use but is not part of the active cascade.
from .qwen import search_qwen_fallback
from .muse import search_muse_fallback


# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    # --- MusicBrainz ---
    "search_musicbrainz_country_cached",
    "search_musicbrainz_genre_cached",
    "extract_genre_from_musicbrainz",
    # --- Wikidata ---
    "search_wikidata_country_cached",
    "search_wikidata_genre_cached",
    # --- Wikipedia ---
    "search_wikipedia_infobox_country_cached",
    "search_wikipedia_summary_country_cached",
    "search_wikipedia_infobox_genre_cached",
    "search_wikipedia_summary_genre_cached",
    # --- GPT-OSS via Groq (first AI fallback) ---
    "search_groq_fallback",
    # --- GPT-6 Luna via OpenAI (second AI fallback) ---
    "search_openai_luna_fallback",
    # --- DeepSeek (third AI fallback) ---
    "search_deepseek_fallback",
    "_get_deepseek_client",
    # --- Gemma 4 via Google AI (fourth AI fallback) ---
    "search_gemma4_fallback",
    # --- Qwen via Groq (retained, not in the active cascade) ---
    "search_qwen_fallback",
    # --- Muse Spark / Meta (final AI fallback) ---
    "search_muse_fallback",
]
