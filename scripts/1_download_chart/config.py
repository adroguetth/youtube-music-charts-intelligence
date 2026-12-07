"""
Runtime Configuration - Paths, Constants and Browser Flags
============================================================================
Single source of truth for the scraper's filesystem layout, extraction
thresholds, timezone, proxy rotation and Chromium flags.

Every filesystem path is anchored at the repository root rather than the
process CWD, because cron starts jobs from an arbitrary directory.
``YOUTUBE_CHARTS_BASE_DIR`` overrides the root for relocated deployments.

Features
--------
- Repository-anchored paths that are safe under cron.
- Environment-driven proxy rotation for challenge recovery.
- Named extraction thresholds shared by every extractor.
- Platform-aware Chromium flags with anti-automation hardening.
- Target-country list, table naming and per-country CSV paths.

Dependencies
------------
- Internal: schema (canonical columns and aliases).
- External: os, re, sys, datetime, pathlib (stdlib).
- Downstream: every other module in the package.

Requirements
------------
- Python 3.10+
- Write access to the repository root.

Notes
-----
- Importing this module creates no directories; call ``ensure_directories``.
- ``IS_GITHUB_ACTIONS`` is kept only to fail fast on unsupported hosts.
- Proxy credentials are read once at import time.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import os
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

from . import schema

CANONICAL_COLUMNS = schema.CANONICAL_COLUMNS
COLUMN_ALIASES = schema.COLUMN_ALIASES

# ============================================================================
# ENVIRONMENT AND PLATFORM DETECTION
# ============================================================================
REPO_ROOT = Path(__file__).resolve().parents[2]

BASE_DIR = Path(
    os.environ.get("YOUTUBE_CHARTS_BASE_DIR") or REPO_ROOT
).expanduser().resolve()

IS_WINDOWS = sys.platform.startswith("win")
IS_MAC = sys.platform == "darwin"
IS_LINUX = sys.platform.startswith("linux")
IS_GITHUB_ACTIONS = os.environ.get("GITHUB_ACTIONS") == "true"
IS_LOCAL = not IS_GITHUB_ACTIONS

LOCAL_TIMEZONE = (
    os.environ.get("TZ")
    or os.environ.get("YOUTUBE_CHARTS_TZ")
    or "America/Santiago"
)

# ============================================================================
# DIRECTORIES
# ============================================================================
OUTPUT_DIR = BASE_DIR / "data"
ARCHIVE_DIR = BASE_DIR / "charts_archive" / "1_download-chart"
DATABASE_DIR = ARCHIVE_DIR / "databases"
BACKUP_DIR = ARCHIVE_DIR / "backup"
LOGS_DIR = BASE_DIR / "logs"
DEBUG_DIR = LOGS_DIR / "debug"
BROWSER_PROFILE_DIR = BASE_DIR / ".browser-profile"
LOCK_FILE = LOGS_DIR / "youtube_charts.lock"

LATEST_CSV = ARCHIVE_DIR / "latest_chart.csv"

# ============================================================================
# TARGET COUNTRIES AND TABLE LAYOUT
# ============================================================================
# One SQLite database per ISO week and one table per country. ``global`` is the
# worldwide chart, not an aggregate of the country tables.
TARGET_COUNTRIES = ("global", "us", "in", "kr", "gb", "mx")
TABLE_PREFIX = "chart_data"

_COUNTRY_ALIASES = {
    "world": "global",
    "worldwide": "global",
    "global": "global",
    "usa": "us",
    "united states": "us",
    "mexico": "mx",
    "uk": "gb",
    "united kingdom": "gb",
    "great britain": "gb",
    "south korea": "kr",
    "korea": "kr",
    "india": "in",
}

# ============================================================================
# EXTRACTION THRESHOLDS AND RETENTION
# ============================================================================
# Every strategy is validated against these before its output is persisted, so
# a partially rendered page never overwrites good data.
MIN_ROWS_PRIMARY = 20
MIN_ROWS_SECONDARY = 10
MIN_ROWS_IDEMPOTENCY = 50

BACKUP_RETENTION_DAYS = 7
DATABASE_RETENTION_WEEKS = 52

# ============================================================================
# BROWSER IDENTITY
# ============================================================================
USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
)

DEFAULT_ACCEPT_LANGUAGE = "en-US,en;q=0.9"
DEFAULT_ACCEPT = (
    "text/html,application/xhtml+xml,application/xml;q=0.9,"
    "image/webp,*/*;q=0.8"
)

# ============================================================================
# PROXY ROTATION
# ============================================================================
# Optional outbound proxies. A single server or a rotation list; each retry
# consumes the next entry, which is the only lever that changes the exit IP
# without discarding the profile's accumulated trust.
PROXY_SERVER = os.environ.get("YOUTUBE_CHARTS_PROXY") or ""
PROXY_LIST = [
    entry.strip()
    for entry in re.split(r"[,\n]", os.environ.get("YOUTUBE_CHARTS_PROXY_LIST", ""))
    if entry.strip()
]
PROXY_USERNAME = os.environ.get("YOUTUBE_CHARTS_PROXY_USER") or ""
PROXY_PASSWORD = os.environ.get("YOUTUBE_CHARTS_PROXY_PASS") or ""

# ============================================================================
# HELPERS
# ============================================================================
def ensure_directories() -> None:
    """Create every runtime directory.

    Parameters
    ----------
    None

    Returns
    -------
    None

    Notes
    -----
    Called from the entry point only, after the process lock is acquired.
    """
    for path in (OUTPUT_DIR, ARCHIVE_DIR, DATABASE_DIR, BACKUP_DIR, LOGS_DIR):
        path.mkdir(parents=True, exist_ok=True)


def normalize_country(country: Optional[str]) -> str:
    """Return the country code used in URLs, file names and table suffixes."""
    text = re.sub(r"\s+", " ", str(country or "").strip().lower())
    alias = _COUNTRY_ALIASES.get(text)
    if alias:
        return alias
    compact = re.sub(r"[^a-z0-9]+", "", text)
    return compact or "global"


def parse_country_selection(value: Optional[str] = None) -> List[str]:
    """Resolve a CLI country selection into an ordered, de-duplicated list.

    ``None``, an empty string or ``all`` selects every target country. Values
    may be comma/semicolon separated or space separated, and common country
    names are accepted in addition to their two-letter codes. Multi-word names
    must be comma-separated so they are not split into separate tokens.

    Raises
    ------
    ValueError
        When a token does not resolve to a target country code.
    """
    raw = str(value or "").strip()
    if not raw or raw.lower() in ("all", "*"):
        return list(TARGET_COUNTRIES)

    parts = [part.strip() for part in re.split(r"[,;]+", raw) if part.strip()]
    selection: List[str] = []
    unknown: List[str] = []
    for part in parts:
        tokens = [part] if part.lower() in _COUNTRY_ALIASES else part.split()
        for token in tokens:
            code = normalize_country(token)
            if code not in TARGET_COUNTRIES:
                unknown.append(token)
                continue
            if code not in selection:
                selection.append(code)
    if unknown:
        valid = ", ".join(TARGET_COUNTRIES)
        raise ValueError(
            f"unknown country selection: {', '.join(unknown)}; valid codes: {valid}"
        )
    return selection or list(TARGET_COUNTRIES)


def get_table_name(country: Optional[str]) -> str:
    """SQLite table for a country, e.g. ``chart_data_global``."""
    return f"{TABLE_PREFIX}_{normalize_country(country)}"


def get_country_csv(country: Optional[str]) -> Path:
    """Per-country CSV used between the downloader and SQLite."""
    code = normalize_country(country)
    if code == "global":
        return LATEST_CSV
    return ARCHIVE_DIR / f"latest_chart_{code}.csv"


def proxy_candidates() -> List[Optional[Dict[str, str]]]:
    """Proxy configurations in rotation order; ``[None]`` means direct egress."""
    servers = PROXY_LIST or ([PROXY_SERVER] if PROXY_SERVER else [])
    if not servers:
        return [None]
    candidates: List[Optional[Dict[str, str]]] = []
    for server in servers:
        settings = {"server": server}
        if PROXY_USERNAME:
            settings["username"] = PROXY_USERNAME
        if PROXY_PASSWORD:
            settings["password"] = PROXY_PASSWORD
        candidates.append(settings)
    return candidates


def get_browser_args() -> List[str]:
    """Chromium flags for the target platform.

    ``--no-sandbox`` is required on Linux hosts without user namespaces;
    the automation flag is disabled to avoid the trivial headless checks.
    """
    args = [
        "--disable-gpu",
        "--disable-blink-features=AutomationControlled",
        "--disable-features=IsolateOrigins,site-per-process,Translate",
        "--disable-translate",
        "--disable-infobars",
        "--disable-popup-blocking",
        "--window-size=1920,1080",
        "--start-maximized",
    ]
    if IS_LINUX:
        args = [
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--disable-setuid-sandbox",
            *args,
        ]
    return args


def get_week_identifier(date: Optional[datetime] = None) -> str:
    """ISO week identifier in ``YYYY-Www`` form, e.g. ``2026-W47``."""
    date = date or datetime.now()
    year, week, _ = date.isocalendar()
    return f"{year}-W{week:02d}"


def get_chart_urls(chart: str = "TopSongs", country: str = "global") -> List[str]:
    """Candidate URLs for a chart, current layout first, legacy second."""
    chart = chart.strip() or "TopSongs"
    country = normalize_country(country)
    return [
        f"https://charts.youtube.com/charts/{chart}/{country}",
        f"https://charts.youtube.com/charts/{chart}/{country}/weekly",
    ]
