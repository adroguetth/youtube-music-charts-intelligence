"""
GPT-6 Luna API Client (via OpenAI) - Fallback Country and Genre Detection
============================================================================
Fallback detection module for musical artist metadata. Uses the official
OpenAI SDK to query the GPT-6 Luna model when the structured sources
return no result. Provides country of origin and primary musical genre for
a given artist name.

This module is the first AI fallback in the metadata detection pipeline:
GPT-6 Luna via OpenAI -> DeepSeek -> Gemma 4 -> Muse Spark -> GPT-OSS ->
Qwen. It includes lazy client initialization, in-memory caching, rate
limiting, JSON response formatting, and graceful degradation.

Features
--------
- Lazy initialization of the OpenAI client (only when first needed).
- In-memory cache keyed by artist name to avoid redundant API calls.
- JSON response format enforced through `response_format`.
- Fixed public model ID (`gpt-6-luna`) in code; the model name is not a
  secret.
- Automatic country validation and normalization.
- Automatic canonical-genre normalization via the local genre detector.
- Graceful degradation when the API key is missing, or when the call fails,
  times out or returns invalid JSON.

Dependencies
------------
- Internal: `..config` (logger), `..utils.country_utils`
  (validate_and_normalize_country), `..genre_detector` (detect_genre,
  imported locally to avoid a circular dependency).
- External: openai, os, json, time, typing (stdlib).

Requirements
------------
- Python 3.7+
- `openai` SDK installed.
- Environment variables:
  - `OPENAI_API_KEY` with a valid API key (the only secret).
  - The model ID is public and fixed in code as `OPENAI_MODEL_ID =
    "gpt-6-luna"`; it is not an environment variable or a secret.

Notes
-----
- The module-level client and cache are singletons shared across calls
  within the same process.
- Rate limiting is applied via a short sleep between calls.
- The model is asked for the keys `artista`, `pais` and `genero`; the
  response is parsed defensively and unknown values are ignored.
- Failures are cached as `(None, None, "OpenAI failed")` to avoid retrying
  the same artist repeatedly within one run.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import json
import os
import time
from typing import Optional, Tuple

from openai import OpenAI

from ..config import (
    AI_REQUEST_TIMEOUT_SECONDS,
    OPENAI_API_KEY_ENV,
    OPENAI_MODEL_ID,
    logger,
)
from ..utils.country_utils import validate_and_normalize_country

# ============================================================================
# CONSTANTS AND GLOBAL STATE
# ============================================================================
_OPENAI_CLIENT = None
_OPENAI_CACHE = {}  # Cache: {artist: (country, genre, source)}
_OPENAI_CONFIG_WARNED = False

# Pin the official OpenAI endpoint so an inherited OPENAI_BASE_URL (for
# example, one pointing at another provider) can never redirect GPT-6 Luna.
_OPENAI_BASE_URL = "https://api.openai.com/v1"

_RATE_LIMIT_SECONDS = 0.3


def _warn_unconfigured(reason: str) -> None:
    """
    Report a missing OpenAI configuration once per process.

    The genre and country cascades call this provider for every artist that
    reaches the AI layer. Logging the same reason on each call would bury
    the message, so the first occurrence is a visible warning and later
    occurrences stay at debug level.
    """
    global _OPENAI_CONFIG_WARNED

    message = f"⚠️ GPT-6-Luna disabled: {reason}"
    if _OPENAI_CONFIG_WARNED:
        logger.debug(message)
    else:
        logger.warning(message)
        _OPENAI_CONFIG_WARNED = True


# ============================================================================
# CLIENT INITIALIZATION
# ============================================================================
def _get_openai_client() -> Optional[OpenAI]:
    """
    Lazily initialize and return the OpenAI client.

    The client is created only on first use and cached at module level.
    Returns None if the API key is missing or client creation fails.
    """
    global _OPENAI_CLIENT

    if _OPENAI_CLIENT is None:
        api_key = (os.getenv(OPENAI_API_KEY_ENV) or "").strip()
        if not api_key:
            logger.debug("OpenAI API key not set")
            return None
        try:
            _OPENAI_CLIENT = OpenAI(
                api_key=api_key,
                base_url=_OPENAI_BASE_URL,
                timeout=AI_REQUEST_TIMEOUT_SECONDS,
                max_retries=0,
            )
        except Exception as e:
            _warn_unconfigured(f"OpenAI client initialization failed: {e}")
            return None

    return _OPENAI_CLIENT


def _get_model_id() -> str:
    """
    Return the GPT-6 Luna model ID.

    The model name is public, so it is defined in `config.py` and is not a
    secret. Only `OPENAI_API_KEY` is secret.
    """
    return OPENAI_MODEL_ID


# ============================================================================
# PROMPT BUILDING
# ============================================================================
def _build_prompt(artist: str, context_country: Optional[str] = None) -> str:
    """
    Build the prompt sent to the OpenAI model.

    Parameters
    ----------
    artist : str
        Artist name to query.
    context_country : str, optional
        Known country used as context to assist the model.

    Returns
    -------
    str
        Prompt requesting a JSON object with `artista`, `pais` and `genero`.
    """
    context = ""
    if context_country:
        context = (
            f' The artist is known to be from {context_country} '
            "(verify it and correct it if needed)."
        )

    return f"""
You are a music knowledge expert. Identify the country of origin and the
primary musical genre of the artist "{artist}".{context}

Return ONLY a valid JSON object with these keys:
{{
    "artista": "artist name",
    "pais": "country of origin (full name, e.g., United States, South Korea, United Kingdom)",
    "genero": "primary musical genre (e.g., Grunge, Prog Rock, Bollywood, K-Pop, Reggaeton)"
}}

Use null for any field you do not know. Do not include any text outside the
JSON object.
"""


# ============================================================================
# FALLBACK DETECTION
# ============================================================================
def search_openai_luna_fallback(
    artist: str,
    context_country: Optional[str] = None,
) -> Tuple[Optional[str], Optional[str], str]:
    """
    Use OpenAI (GPT-6 Luna) as a fallback to detect country and/or genre.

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
    - Returns `(None, None, "OpenAI not configured")` when the API key is
      missing, logging a one-time warning so the skipped provider is visible
      in the run log while the cascade moves on. The model ID is fixed in
      code (`gpt-6-luna`), so it never blocks the provider.
    - API errors, timeouts and invalid JSON are caught and logged; the
      cascade continues.
    - The genre is normalized to a canonical genre with `detect_genre`
      (imported locally to avoid a circular dependency).
    """
    if artist in _OPENAI_CACHE:
        return _OPENAI_CACHE[artist]

    client = _get_openai_client()
    if not client:
        if not (os.getenv(OPENAI_API_KEY_ENV) or "").strip():
            _warn_unconfigured(f"{OPENAI_API_KEY_ENV} is not set")
        return None, None, "OpenAI not configured"

    model_id = _get_model_id()

    logger.info(
        f"  🤖 GPT-6-Luna request for {artist} "
        f"(model: {model_id}, base_url: {_OPENAI_BASE_URL})..."
    )
    time.sleep(_RATE_LIMIT_SECONDS)

    prompt = _build_prompt(artist, context_country)

    try:
        response = client.chat.completions.create(
            model=model_id,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a music expert. Return only valid JSON."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            response_format={"type": "json_object"},
            temperature=0.1,
            # GPT-6 Luna rejects a custom temperature while reasoning is
            # active. Disable reasoning so the deterministic 0.1 value works.
            reasoning_effort="none",
        )

        content = response.choices[0].message.content.strip()
        logger.info(f"  🤖 GPT-6-Luna raw response for {artist}: {content}")

        data = json.loads(content)
        country_raw = data.get("pais") or data.get("country")
        genre_raw = data.get("genero") or data.get("genre")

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

        result = (country, genre, "OpenAI (GPT-6 Luna)")
        _OPENAI_CACHE[artist] = result
        return result

    except json.JSONDecodeError as e:
        logger.error(f"  ❌ GPT-6-Luna JSON parse error for {artist}: {e}")
    except Exception as e:
        logger.error(f"  ❌ GPT-6-Luna API error for {artist}: {e}")

    result = (None, None, "OpenAI failed")
    _OPENAI_CACHE[artist] = result
    return result
