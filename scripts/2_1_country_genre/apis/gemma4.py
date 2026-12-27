"""
Gemma 4 (Google AI) API Client - Search-Grounded Fallback Detection
============================================================================
Fallback detection module for musical artist metadata. Uses the official
`google-genai` SDK to query the 26B Gemma 4 model with the Google Search
tool enabled, so answers can be grounded in live web results. Provides
country of origin and primary musical genre for a given artist name.

This module is the third AI fallback in the metadata detection pipeline:
GPT-6 Luna via OpenAI -> DeepSeek -> Gemma 4 (Google Search) -> GPT-OSS
-> Qwen. It includes lazy client initialization, in-memory caching, rate
limiting, grounding-source logging, and graceful degradation.

Features
--------
- Lazy initialization of the `google-genai` client (only when first needed).
- Google Search grounding (`tools=[{"google_search": {}}]`).
- Fixed public model ID (`gemma-4-26b-a4b-it`); only the API key is secret.
- In-memory cache keyed by artist name to avoid redundant API calls.
- Automatic country validation and normalization.
- Automatic canonical-genre normalization via the local genre detector.
- Logs the web sources returned in `grounding_metadata`.
- Hard 3-minute request timeout so a hung call never stalls the run.
- Graceful degradation when the SDK or API key is missing, or when the
  call fails, times out or returns invalid JSON.

Dependencies
------------
- Internal: `..config` (logger), `..utils.country_utils`
  (validate_and_normalize_country), `..genre_detector` (detect_genre,
  imported locally to avoid a circular dependency).
- External: `google-genai`, os, json, re, time, typing (stdlib).

Requirements
------------
- Python 3.7+
- `google-genai` SDK installed.
- Environment variable `GOOGLE_API_KEY` set with a valid Google AI key.
- The model ID is public and fixed in code as `GEMMA_MODEL_ID =
  "gemma-4-26b-a4b-it"`; it is not an environment variable or a secret.

Notes
-----
- The module-level client and cache are singletons shared across calls
  within the same process.
- The SDK import is delayed until the provider is actually used, so the
  rest of the pipeline keeps working if `google-genai` is not installed.
- Search grounding can append citations to the text, so the JSON object is
  extracted with a regular expression instead of assuming a pure JSON
  response.
- Failures are cached as `(None, None, "Gemma failed")` to avoid retrying
  the same artist repeatedly within one run.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import json
import os
import re
import time
from typing import Optional, Tuple

from ..config import (
    AI_REQUEST_TIMEOUT_SECONDS,
    GEMMA_API_KEY_ENV,
    GEMMA_MODEL_ID,
    logger,
)
from ..utils.country_utils import validate_and_normalize_country

# ============================================================================
# CONSTANTS AND GLOBAL STATE
# ============================================================================
_GEMMA_CLIENT = None
_GEMMA_CACHE = {}  # Cache: {artist: (country, genre, source)}
_GEMMA_DISABLED_REASON: Optional[str] = None
_GEMMA_CONFIG_WARNED = False

_RATE_LIMIT_SECONDS = 0.8


def _warn_unconfigured(reason: str) -> None:
    """
    Report a missing Gemma 4 configuration once per process.

    The genre and country cascades call this provider for every artist that
    reaches the AI layer. Logging the same reason on each call would bury
    the message, so the first occurrence is a visible warning and later
    occurrences stay at debug level.
    """
    global _GEMMA_CONFIG_WARNED

    message = (
        f"⚠️ Gemma 4 (Google AI, model {GEMMA_MODEL_ID}) disabled: {reason}. "
        "Skipping this Google fallback; the cascade continues with the next "
        "provider (GPT-OSS via Groq, then Qwen via Groq)."
    )
    if _GEMMA_CONFIG_WARNED:
        logger.debug(message)
    else:
        logger.warning(message)
        _GEMMA_CONFIG_WARNED = True


# ============================================================================
# CLIENT INITIALIZATION
# ============================================================================
def _get_gemma_client():
    """
    Lazily initialize and return the `google-genai` client.

    The SDK import is delayed until first use so a missing `google-genai`
    package does not break the rest of the pipeline. Returns `None` when the
    SDK is missing, the API key is not set, or client creation fails.
    """
    global _GEMMA_CLIENT, _GEMMA_DISABLED_REASON

    if _GEMMA_DISABLED_REASON:
        return None

    if _GEMMA_CLIENT is None:
        api_key = (os.getenv(GEMMA_API_KEY_ENV) or "").strip()
        if not api_key:
            _GEMMA_DISABLED_REASON = f"{GEMMA_API_KEY_ENV} is not set"
            logger.debug("Gemma 4 API key not set")
            return None

        try:
            from google import genai
            from google.genai import types
        except ImportError as exc:
            _GEMMA_DISABLED_REASON = f"google-genai is not installed ({exc})"
            _warn_unconfigured(_GEMMA_DISABLED_REASON)
            return None

        try:
            _GEMMA_CLIENT = genai.Client(
                api_key=api_key,
                http_options=types.HttpOptions(
                    # The SDK expects milliseconds.
                    timeout=AI_REQUEST_TIMEOUT_SECONDS * 1000
                ),
            )
        except Exception as exc:
            _GEMMA_DISABLED_REASON = f"client initialization failed: {exc}"
            _warn_unconfigured(_GEMMA_DISABLED_REASON)
            return None

    return _GEMMA_CLIENT


# ============================================================================
# PROMPT BUILDING
# ============================================================================
def _build_prompt(artist: str, context_country: Optional[str] = None) -> str:
    """
    Build the prompt sent to Gemma 4.

    Parameters
    ----------
    artist : str
        Artist name to query.
    context_country : str, optional
        Known country used as context to assist the model.

    Returns
    -------
    str
        Prompt requesting a JSON object with `country` and `genre`.
    """
    if context_country:
        return f"""
You are a music knowledge expert with access to Google Search. Provide
accurate information about the musical artist "{artist}".

The artist is known to be from {context_country} (verify it and correct it if
needed). Search the web when it helps. Return ONLY a valid JSON object with
these fields (use null if unknown):
{{
    "country": "country of origin (full name, e.g., United States, South Korea, United Kingdom)",
    "genre": "primary musical genre (e.g., Pop, K-Pop, Reggaeton, Afrobeats, Rock, Hip-Hop/Rap)"
}}

Be precise and factual. If you are unsure about any field, set it to null.
Do not include any additional text outside the JSON object.
"""

    return f"""
You are a music knowledge expert with access to Google Search. Provide
accurate information about the musical artist "{artist}".

Search the web when it helps. Return ONLY a valid JSON object with these
fields (use null if unknown):
{{
    "country": "country of origin (full name, e.g., United States, South Korea, United Kingdom)",
    "genre": "primary musical genre (e.g., Pop, K-Pop, Reggaeton, Afrobeats, Rock, Hip-Hop/Rap)"
}}

Be precise and factual. If you are unsure about any field, set it to null.
Do not include any additional text outside the JSON object.
"""


# ============================================================================
# RESPONSE HELPERS
# ============================================================================
def _log_grounding_sources(response) -> None:
    """
    Log the web sources returned in the response grounding metadata.

    Search grounding is optional in the API response; missing or malformed
    metadata is ignored so it never interrupts genre resolution.
    """
    try:
        candidates = getattr(response, "candidates", None) or []
        if not candidates:
            return
        metadata = getattr(candidates[0], "grounding_metadata", None)
        chunks = getattr(metadata, "grounding_chunks", None) or []
        for chunk in chunks:
            web = getattr(chunk, "web", None)
            if not web:
                continue
            title = getattr(web, "title", "") or ""
            uri = getattr(web, "uri", "") or ""
            logger.debug(f"    🔎 Gemma source: {title} --- {uri}")
    except Exception as exc:
        logger.debug(f"    Could not read Gemma grounding metadata: {exc}")


def _extract_json(content: str) -> Optional[dict]:
    """
    Extract the first flat JSON object from the model output.

    Search-grounded responses may include citations around the JSON, so a
    regular expression is used rather than `json.loads(content)` directly.
    """
    match = re.search(r"\{[^{}]*\}", content)
    if not match:
        return None
    try:
        return json.loads(match.group())
    except json.JSONDecodeError:
        return None


# ============================================================================
# FALLBACK DETECTION
# ============================================================================
def search_gemma4_fallback(
    artist: str,
    context_country: Optional[str] = None,
) -> Tuple[Optional[str], Optional[str], str]:
    """
    Use Gemma 4 with Google Search grounding as a fallback.

    Parameters
    ----------
    artist : str
        Artist name to search for.
    context_country : str, optional
        Known country used as context to assist the model.

    Returns
    -------
    tuple of (str or None, str or None, str)
        `(country, genre, source_info)` where `country` is the normalized
        country name or None, `genre` is the canonical genre or None, and
        `source_info` describes the outcome.

    Notes
    -----
    - Returns `(None, None, "Gemma not available")` when the SDK or API key
      is missing, so the cascade can move on to GPT-OSS.
    - Search grounding may add citations; the JSON object is extracted from
      the response text defensively.
    - The genre is normalized to a canonical genre with `detect_genre`
      (imported locally to avoid a circular dependency).
    """
    global _GEMMA_DISABLED_REASON

    if artist in _GEMMA_CACHE:
        return _GEMMA_CACHE[artist]

    if _GEMMA_DISABLED_REASON:
        return None, None, "Gemma not available"

    client = _get_gemma_client()
    if not client:
        if not (os.getenv(GEMMA_API_KEY_ENV) or "").strip():
            _warn_unconfigured(f"{GEMMA_API_KEY_ENV} is not set")
        return None, None, "Gemma not available"

    try:
        from google.genai import types
    except ImportError as exc:
        _GEMMA_DISABLED_REASON = f"google-genai is not installed ({exc})"
        _warn_unconfigured(_GEMMA_DISABLED_REASON)
        return None, None, "Gemma not available"

    logger.info(
        f"  🤖 Gemma 4 request for {artist} "
        f"(model: {GEMMA_MODEL_ID}, tools: google_search)..."
    )
    time.sleep(_RATE_LIMIT_SECONDS)

    prompt = _build_prompt(artist, context_country)

    try:
        response = client.models.generate_content(
            model=GEMMA_MODEL_ID,
            contents=prompt,
            config=types.GenerateContentConfig(
                tools=[{"google_search": {}}],
                temperature=0.1,
            ),
        )

        content = (getattr(response, "text", None) or "").strip()
        if not content:
            logger.debug(f"  ❌ Gemma 4 returned empty text for {artist}")
            _GEMMA_CACHE[artist] = (None, None, "Gemma empty response")
            return None, None, "Gemma empty response"

        logger.info(f"  🤖 Gemma 4 raw response for {artist}: {content}")
        _log_grounding_sources(response)

        data = _extract_json(content)
        if data is None:
            logger.debug(
                f"  ❌ Gemma 4 JSON parse failed for {artist}. "
                f"Raw content: {content[:120]}..."
            )
            _GEMMA_CACHE[artist] = (None, None, "Gemma JSON parse failed")
            return None, None, "Gemma JSON parse failed"

        country_raw = data.get("country") or data.get("pais")
        genre_raw = data.get("genre") or data.get("genero")

        country = None
        if country_raw:
            country = validate_and_normalize_country(country_raw)

        genre = None
        if genre_raw:
            # Local import to avoid circular dependency with genre_detector.
            from ..genre_detector import detect_genre

            # Discard unmapped labels so the caller can try the next
            # provider instead of persisting an unverified value.
            genre = detect_genre(genre_raw)

        result = (country, genre, "Gemma 4 (Google Search)")
        _GEMMA_CACHE[artist] = result
        return result

    except Exception as exc:
        message = str(exc)
        if any(token in message for token in (
            "401", "403", "PERMISSION_DENIED", "UNAUTHENTICATED",
            "API key not valid", "invalid api key",
        )):
            _GEMMA_DISABLED_REASON = f"authentication failed ({message[:120]})"
            _warn_unconfigured(_GEMMA_DISABLED_REASON)
            result = (None, None, "Gemma authentication failed")
        else:
            logger.error(f"  ❌ Gemma 4 API error for {artist}: {exc}")
            result = (None, None, "Gemma failed")

        _GEMMA_CACHE[artist] = result
        return result
