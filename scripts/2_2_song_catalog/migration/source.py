"""
Migration Source
============================================================================
Locates the latest weekly YouTube Charts database file.

Features
--------
- Extracts ISO week identifiers from `youtube_charts_YYYY-Www.db` names
  and normalizes the week to two digits.
- Selects the most recent database by numeric `(year, week)`.

Dependencies
------------
- Internal: none.
- External: pathlib, re, typing (stdlib).
- Downstream: `migration.orchestrator`, `migrate.py`.

Requirements
------------
- Python 3.7+.

Notes
-----
- ISO format `YYYY-Www` sorts lexicographically once the week is zero-padded.
  The extractor normalizes `W5` to `W05`, and `_get_most_recent_database()`
  sorts by the numeric tuple `(year, week)` so non-padded filenames are also
  ordered correctly. Year boundaries sort correctly.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re
from pathlib import Path
from typing import List, Optional, Tuple


# ============================================================================
# SOURCE DATABASE HELPERS
# ============================================================================
def _get_week_identifier_from_filename(filename: str) -> Optional[str]:
    """
    Extract and normalize the ISO week identifier from a database filename.

    Expected format: `youtube_charts_YYYY-Www.db`. A non-padded week such as
    `W5` is normalized to `W05`.

    Parameters
    ----------
    filename : str
        Database filename (e.g., `'youtube_charts_2026-W15.db'`).

    Returns
    -------
    str or None
        Week identifier in `YYYY-Www` format, or None if the filename does
        not match the expected pattern.
    """
    match = re.search(
        r"youtube_charts_(\d{4})-W(\d{1,2})\.db", filename
    )
    if not match:
        return None
    return f"{match.group(1)}-W{int(match.group(2)):02d}"


def _week_sort_key(week_id: str) -> Tuple[int, int]:
    """Return the numeric `(year, week)` sort key for a `YYYY-Www` id."""
    year_text, week_text = week_id.split("-W", 1)
    return int(year_text), int(week_text)


def _get_most_recent_database(directory: Path) -> Optional[Path]:
    """
    Identify the most recent YouTube Charts database file in a directory.

    Parameters
    ----------
    directory : Path
        Directory containing weekly databases.

    Returns
    -------
    Path or None
        Path to the most recent database file, or None if no matching file
        was found.
    """
    matching_files: List[Tuple[Tuple[int, int], Path]] = []

    for file_path in directory.glob("youtube_charts_*.db"):
        week_id = _get_week_identifier_from_filename(file_path.name)
        if week_id:
            matching_files.append((_week_sort_key(week_id), file_path))

    if not matching_files:
        return None

    matching_files.sort(key=lambda item: item[0], reverse=True)
    return matching_files[0][1]
