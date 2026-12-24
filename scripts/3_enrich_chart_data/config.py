"""
Configuration - Paths, Environment Variables, and Logging Setup
============================================================================
Centralizes filesystem paths, runtime flags, and the shared logger for Script 3.

Features
--------
- Repository-relative paths for local development and CI/CD parity.
- Environment-driven configuration for the YouTube API key and GitHub Actions.
- Automatic creation of the output directory.
- Bounded timeout constants for pip installs and network requests.
- Shared stdout logger consumed by every module in the package.

Dependencies
------------
- Internal: None.
- External: `logging`, `os`, `sys`, `pathlib` (stdlib).
- Downstream: all pipeline, storage, metadata, and utility modules.

Requirements
------------
- Python 3.10+

Notes
-----
- Paths are resolved from `__file__`, making the package portable across
  machines and CI runners.
- The logger writes to `sys.stdout` so GitHub Actions captures every message
  without extra stream configuration.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import logging
import os
import sys
from pathlib import Path


# ============================================================================
# DIRECTORY STRUCTURE CONFIGURATION
# ============================================================================
# Repository root: two levels above scripts/3_enrich_chart_data/config.py.
REPO_ROOT: Path = Path(__file__).parent.parent.parent

# Input: latest weekly chart database produced by Script 1.
INPUT_DB_DIR: Path = REPO_ROOT / "charts_archive" / "1_download-chart" / "databases"

# Catalog: song metadata database produced by Script 2.2.
SONG_CATALOG_DB_PATH: Path = (
    REPO_ROOT / "charts_archive" / "2_2.build-song-catalog" / "build_song.db"
)

# Output: enriched database directory owned by Script 3.
OUTPUT_DIR: Path = REPO_ROOT / "charts_archive" / "3_enrich-chart-data"

# Ensure the output directory exists before any repository opens a database.
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================================
# ENVIRONMENT VARIABLES
# ============================================================================
# Optional: enables the YouTube Data API v3 layer when non-empty.
YOUTUBE_API_KEY: str = os.environ.get("YOUTUBE_API_KEY", "")

# Detect GitHub Actions to disable interactive prompts in CI.
IN_GITHUB_ACTIONS: bool = os.environ.get("GITHUB_ACTIONS") == "true"


# ============================================================================
# NETWORK AND INSTALL TIMEOUTS
# ============================================================================
# Bounded timeouts (seconds) for subprocess dependency installation and network
# operations so no external call can block the pipeline indefinitely.
PIP_INSTALL_TIMEOUT: int = 120
NETWORK_TIMEOUT: int = 15
DRIVER_INSTALL_TIMEOUT: int = 120


# ============================================================================
# LOGGING CONFIGURATION
# ============================================================================
def _setup_logger() -> logging.Logger:
    """
    Configure and return the shared logger instance.

    Uses a message-only format (no timestamps) for parity with Scripts 2.1
    and 2.2 and to keep CI logs concise.

    Returns
    -------
    logging.Logger
        Configured logger instance named `3_enrich_chart_data`.
    """
    log = logging.getLogger("3_enrich_chart_data")

    # Add handlers only once to avoid duplicate output on module reload.
    if not log.handlers:
        log.setLevel(logging.INFO)
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(logging.Formatter('%(message)s'))
        log.addHandler(handler)
        log.propagate = False

    return log


# Shared logger instance for the entire package.
logger: logging.Logger = _setup_logger()


# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    "REPO_ROOT",
    "INPUT_DB_DIR",
    "SONG_CATALOG_DB_PATH",
    "OUTPUT_DIR",
    "YOUTUBE_API_KEY",
    "IN_GITHUB_ACTIONS",
    "PIP_INSTALL_TIMEOUT",
    "NETWORK_TIMEOUT",
    "DRIVER_INSTALL_TIMEOUT",
    "logger",
]
