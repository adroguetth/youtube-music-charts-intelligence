"""
Chart Database Extractor
============================================================================
Downloads the weekly enriched SQLite archives from GitHub, validates their
schema and returns one concatenated DataFrame with logical column names.

Features
--------
- List weekly .db files through the GitHub Contents API.
- Chronological selection by range (1, 4 or 13 files).
- Streaming download to a temporary file with guaranteed cleanup.
- Read any market table declared in schema.TABLES (global by default).
- Schema validation and logical renaming driven by config.schema.
- Typed exception hierarchy for the UI layer.

Dependencies
------------
- Internal: config.constants, config.schema.
- External: requests, pandas, stdlib (os, re, sqlite3, tempfile).
- Downstream: utils.data_loader.

Requirements
------------
- requests.
- pandas.

Notes
-----
- This module never imports Streamlit; caching belongs to data_loader.py.
- The returned DataFrame uses logical column names (song, artist, ...), so
  pages and calculations never reference physical .db names.
- Range selection is chronological: 2027-W1 ranks above 2026-W52.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import os
import re
import sqlite3
import tempfile
from typing import Iterable, List, Tuple

import pandas as pd
import requests

from config.constants import (
    API_BASE,
    FILE_EXTENSION,
    RANGES,
    RAW_BASE,
    REQUEST_TIMEOUT,
    TEMP_DB_PREFIX,
    WEEK_REGEX,
)
from config.schema import PRIMARY_TABLE, REQUIRED_COLUMNS, TABLES


# ============================================================================
# ERRORS
# ============================================================================
class ExtractorError(Exception):
    """Base error for every extraction failure."""


class NetworkError(ExtractorError):
    """GitHub is unreachable or returned an unexpected response."""


class SchemaError(ExtractorError):
    """The database is missing required columns."""


class DataError(ExtractorError):
    """The database cannot be opened or read."""


# ============================================================================
# SETTINGS
# ============================================================================
_CHUNK_SIZE = 8192


# ============================================================================
# FILE LISTING
# ============================================================================
def list_db_files() -> List[str]:
    """
    Return the weekly .db filenames available in the GitHub archive folder.

    Only regular files with the .db extension and a YYYY-Www week in the
    name are returned. An empty list is not an error.

    Returns
    -------
    list of str
        Filenames, unsorted.

    Raises
    ------
    NetworkError
        If the request fails, the response is not 200, or the payload is
        not a JSON list.
    """
    try:
        response = requests.get(API_BASE, timeout=REQUEST_TIMEOUT)
    except requests.Timeout as exc:
        raise NetworkError(f"Timeout listing {API_BASE}") from exc
    except requests.RequestException as exc:
        raise NetworkError(f"Cannot list files: {exc}") from exc

    if response.status_code != 200:
        raise NetworkError(f"GitHub API returned {response.status_code}")

    try:
        payload = response.json()
    except ValueError as exc:
        raise NetworkError("GitHub API returned invalid JSON") from exc

    if not isinstance(payload, list):
        raise NetworkError(
            f"Unexpected GitHub API payload: {type(payload).__name__}"
        )

    return [
        item["name"]
        for item in payload
        if item.get("type") == "file"
        and item.get("name", "").endswith(FILE_EXTENSION)
        and re.search(WEEK_REGEX, item["name"])
    ]


def _week_key(filename: str) -> Tuple[int, int]:
    """
    Return ``(year, week)`` for chronological sorting.

    Filenames without a week fall back to ``(0, 0)`` so they sort last
    instead of breaking the comparison.
    """
    match = re.search(WEEK_REGEX, filename)
    if not match:
        return (0, 0)
    return (int(match.group(1)), int(match.group(2)))


def week_label(filename: str) -> str:
    """
    Return the chart week of ``filename`` as ``WW-YYYY`` (for example
    ``53-2026``), or an empty string when no week is found.
    """
    match = re.search(WEEK_REGEX, filename)
    if not match:
        return ""
    return f"{int(match.group(2)):02d}-{match.group(1)}"


def select_databases(range_key: str) -> List[str]:
    """
    Return the newest filenames needed for ``range_key``.

    Parameters
    ----------
    range_key : str
        Key in constants.RANGES ("7d", "30d", "90d").

    Returns
    -------
    list of str
        Between 1 and 13 filenames, newest first.

    Raises
    ------
    ExtractorError
        If the range is unknown or no files are available.
    NetworkError
        If the GitHub listing fails.
    """
    config = RANGES.get(range_key)
    if config is None:
        raise ExtractorError(f"Unknown range: {range_key!r}")

    files = list_db_files()
    files.sort(key=_week_key, reverse=True)
    selected = files[: config["weeks"]]
    if not selected:
        raise ExtractorError(
            f"No database files available for range {range_key!r}"
        )
    return selected


# ============================================================================
# DOWNLOAD
# ============================================================================
def _download_to_tempfile(filename: str) -> str:
    """
    Stream ``filename`` from GitHub into a temporary file.

    Returns
    -------
    str
        Path to the downloaded file; the caller owns its cleanup.

    Raises
    ------
    NetworkError
        On timeout, 404, other non-200 status or connection failure.
    """
    url = f"{RAW_BASE}/{filename}"
    temp_path = None
    try:
        with requests.get(url, timeout=REQUEST_TIMEOUT, stream=True) as response:
            if response.status_code == 404:
                raise NetworkError(f"Not found: {filename}")
            if response.status_code != 200:
                raise NetworkError(
                    f"GitHub error {response.status_code} for {filename}"
                )
            with tempfile.NamedTemporaryFile(
                prefix=TEMP_DB_PREFIX,
                suffix=FILE_EXTENSION,
                delete=False,
            ) as temp_file:
                temp_path = temp_file.name
                for chunk in response.iter_content(chunk_size=_CHUNK_SIZE):
                    if chunk:
                        temp_file.write(chunk)
        return temp_path
    except requests.Timeout as exc:
        raise NetworkError(f"Timeout downloading {filename}") from exc
    except requests.RequestException as exc:
        raise NetworkError(f"Cannot download {filename}: {exc}") from exc
    except Exception:
        _remove_quietly(temp_path)
        raise


def _remove_quietly(path: str) -> None:
    """Delete ``path`` if it exists, ignoring filesystem errors."""
    if not path:
        return
    try:
        os.remove(path)
    except OSError:
        pass


# ============================================================================
# READ AND VALIDATE
# ============================================================================
def _read_db(path: str, table: str = PRIMARY_TABLE) -> pd.DataFrame:
    """
    Read ``table``, validate required columns and normalise names.

    Validation runs against the physical column names; the returned frame
    uses the logical names declared in schema.TABLES.

    Raises
    ------
    ExtractorError
        If ``table`` is not part of the schema contract.
    DataError
        If the file is not a valid SQLite database or the table is missing.
    SchemaError
        If any required logical column has no physical counterpart.
    """
    if table not in TABLES:
        raise ExtractorError(f"Unknown table: {table!r}")

    try:
        connection = sqlite3.connect(path)
    except sqlite3.Error as exc:
        raise DataError(f"Cannot open database: {exc}") from exc

    try:
        frame = pd.read_sql(f"SELECT * FROM {table}", connection)
    except (sqlite3.Error, pd.errors.DatabaseError) as exc:
        raise DataError(
            f"Cannot read table {table!r}: {exc}"
        ) from exc
    finally:
        connection.close()

    mapping = TABLES[table]
    required = REQUIRED_COLUMNS[table]
    missing = {
        logical: mapping.get(logical)
        for logical in required
        if mapping.get(logical) not in frame.columns
    }
    if missing:
        raise SchemaError(
            f"Missing required columns in {table}: {missing}"
        )

    return frame.rename(
        columns={
            physical: logical
            for logical, physical in mapping.items()
        }
    )


# ============================================================================
# ORCHESTRATION
# ============================================================================
def load_range(
    files: Iterable[str],
    table: str = PRIMARY_TABLE,
) -> pd.DataFrame:
    """
    Download, read and concatenate ``table`` from the given filenames.

    Each temporary file is removed even if reading fails.

    Parameters
    ----------
    files : iterable of str
        Filenames returned by select_databases().
    table : str
        Physical table in schema.TABLES; defaults to PRIMARY_TABLE.

    Returns
    -------
    pandas.DataFrame
        Concatenated rows with logical column names and a fresh index.

    Raises
    ------
    ExtractorError
        If ``table`` is unknown or no file could be loaded.
    NetworkError, DataError, SchemaError
        Propagated from the download and read steps.
    """
    if table not in TABLES:
        raise ExtractorError(f"Unknown table: {table!r}")

    frames = []
    for filename in files:
        path = _download_to_tempfile(filename)
        try:
            frames.append(_read_db(path, table))
        finally:
            _remove_quietly(path)

    if not frames:
        raise ExtractorError("No data loaded from any file")
    return pd.concat(frames, ignore_index=True)
