"""
Phase 1 - Discover Latest Chart Database
============================================================================
Locates the most recent weekly chart SQLite database.

Features
--------
- Scans the configured input directory for chart databases matching
  `youtube_charts_YYYY-Www.db`.
- Ignores unrelated `.db` files such as backups or catalogs.
- Selects the latest week by numeric `(year, week)` order.
- Raises explicit errors when the directory or matching files are missing.

Dependencies
------------
- Internal: `config`.
- External: `pathlib`, `re`, `typing` (stdlib).
- Downstream: `pipeline.orchestrator`.

Requirements
------------
- Python 3.10+

Notes
-----
- Week numbers are compared numerically, so non-padded names like `W9` and
  three-digit names like `W100` order chronologically instead of
  lexicographically.
- The selected path is revalidated as an existing regular file before return.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re
from pathlib import Path
from typing import Optional, Tuple

from ...config import INPUT_DB_DIR, logger


# ============================================================================
# DATABASE DISCOVERY
# ============================================================================
_CHART_DB_PATTERN = re.compile(r"^youtube_charts_(\d{4})-W(\d{1,3})\.db$")


def _chart_db_sort_key(name: str) -> Optional[Tuple[int, int]]:
    """Return the numeric `(year, week)` sort key for a chart DB name."""
    match = _CHART_DB_PATTERN.fullmatch(name)
    if not match:
        return None
    return int(match.group(1)), int(match.group(2))


def find_latest_chart_db() -> Path:
    """
    Locate the most recent chart database file.

    Returns
    -------
    Path
        Path to the latest matching chart database file.

    Raises
    ------
    FileNotFoundError
        If the input directory or matching chart databases are absent.
    """
    if not INPUT_DB_DIR.exists():
        raise FileNotFoundError(f"Input directory not found: {INPUT_DB_DIR}")

    candidates = []
    for path in INPUT_DB_DIR.glob("*.db"):
        sort_key = _chart_db_sort_key(path.name)
        if sort_key is not None and path.is_file():
            candidates.append((sort_key, path))

    if not candidates:
        raise FileNotFoundError(
            "No chart database matching youtube_charts_YYYY-Www.db found in "
            f"{INPUT_DB_DIR}"
        )

    candidates.sort(key=lambda item: item[0], reverse=True)
    latest = candidates[0][1]
    if not latest.is_file():
        raise FileNotFoundError(
            f"Selected chart database is no longer available: {latest}"
        )

    logger.info(f"   ✅ Found: {latest.name}")
    return latest
