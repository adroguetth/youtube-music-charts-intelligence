"""
Data Loader
============================================================================
Caching layer over utils.extractor. Keeps GitHub traffic and SQLite reads
out of the Streamlit interaction loop and initialises shared session state.

Features
--------
- load_files(): cached file listing with a short TTL.
- load(): cached DataFrame per market table with a long TTL.
- ensure_session_state(): defaults for language, market, range and week.

Dependencies
------------
- Internal: config.constants, utils.extractor.
- External: streamlit.
- Downstream: app.py, pages/*.

Requirements
------------
- streamlit.

Notes
-----
- Caching is handled by Streamlit; this module only declares the policy.
  A manual refresh is st.cache_data.clear().
- Errors are not caught here: app.py handles ExtractorError once.
- The data cache is keyed by the resolved file list, not only by range, so
  a newly published week invalidates it as soon as load_files() sees it.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import List, Tuple

import streamlit as st

from config.constants import (
    CACHE_TTL_DATA,
    CACHE_TTL_WEEKS,
    DEFAULT_COUNTRY,
    DEFAULT_LANGUAGE,
    DEFAULT_RANGE,
    STATE_COUNTRY,
    STATE_LANGUAGE,
)
from config.schema import MARKET_TABLES
from utils import extractor

# Session-state keys shared with app.py.
STATE_RANGE = "selected_range"
STATE_WEEK = "selected_week"


# ============================================================================
# CACHE
# ============================================================================
@st.cache_data(ttl=CACHE_TTL_WEEKS, show_spinner=False)
def load_files(range_key: str) -> List[str]:
    """
    Return the weekly filenames for ``range_key``, newest first.

    Cached for CACHE_TTL_WEEKS so a new weekly file is noticed within the
    hour without hitting GitHub on every interaction.
    """
    return extractor.select_databases(range_key)


def latest_week(range_key: str) -> str:
    """Return the newest available week for ``range_key`` as ``WW-YYYY``."""
    files = load_files(range_key)
    return extractor.week_label(files[0]) if files else ""


@st.cache_data(ttl=CACHE_TTL_DATA, show_spinner=False)
def _load_files(files: Tuple[str, ...], table: str):
    """Download and combine ``table`` from fixed files (cached for one day)."""
    return extractor.load_range(files, table)


def load(range_key: str, country: str = DEFAULT_COUNTRY):
    """
    Return the combined DataFrame for ``range_key`` and ``country``.

    ``country`` is a market key from constants.ACTIVE_COUNTRIES and resolves
    to a physical table through schema.MARKET_TABLES. Unknown keys fall back
    to the default global table. The resolved file list is part of the cache
    key, so a newly published week misses instead of serving stale data.
    """
    table = MARKET_TABLES.get(
        country,
        MARKET_TABLES[DEFAULT_COUNTRY],
    )
    return _load_files(tuple(load_files(range_key)), table)


# ============================================================================
# CACHE CONTROL
# ============================================================================
def clear_cache() -> None:
    """Drop every cached file listing and DataFrame."""
    st.cache_data.clear()


# ============================================================================
# SESSION STATE
# ============================================================================
def ensure_session_state() -> None:
    """
    Initialise the shared control defaults on the first run.

    ``selected_week = None`` means "use the most recent available week".
    The language defaults to DEFAULT_LANGUAGE and the market to
    DEFAULT_COUNTRY. Safe to call on every rerun: existing values are never
    overwritten.
    """
    if STATE_LANGUAGE not in st.session_state:
        st.session_state[STATE_LANGUAGE] = DEFAULT_LANGUAGE
    if STATE_COUNTRY not in st.session_state:
        st.session_state[STATE_COUNTRY] = DEFAULT_COUNTRY
    if STATE_RANGE not in st.session_state:
        st.session_state[STATE_RANGE] = DEFAULT_RANGE
    if STATE_WEEK not in st.session_state:
        st.session_state[STATE_WEEK] = None
