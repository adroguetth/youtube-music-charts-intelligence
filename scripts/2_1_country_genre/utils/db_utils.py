"""
DB Utils
============================================================================
SQLite operations for the persistent artist database and the weekly chart
databases produced by the downloader.

Features
--------
- Idempotent schema creation and migration for the `artist` table.
- Selective upsert (`insert_artist`) that only fills missing or `Unknown`
  fields, preserving previously resolved metadata.
- Discovery of every chart table in a weekly database: the legacy
  `chart_data` table and the multi-country `chart_data_<country>` family.
- Per-table artist extraction (`get_artists_by_chart_table`) so the
  orchestrator can process and report progress table by table.
- Union extraction (`get_artists_from_chart_db`) retained for backward
  compatibility with older callers and single-table databases.
- Tolerant artist-column detection across scraper versions and
  collaborator-aware splitting via `split_artists()`.

Dependencies
------------
- Internal: `..config` (ARTIST_DB_PATH, CHARTS_DB_DIR, logger),
  `.artist_parser` (split_artists).
- External: sqlite3, re, pathlib, typing (stdlib).
- Downstream: `__main__` (pipeline orchestrator), `utils/__init__.py`.

Requirements
------------
- Python 3.7+.
- `ARTIST_DB_PATH` and `CHARTS_DB_DIR` must be configured in `config.py`.
- Chart databases must follow the naming convention
  `youtube_charts_YYYY-WW.db` (ISO week identifier).

Notes
-----
- **Chart schema evolution**: current downloader databases expose one
  `chart_data` table. The multi-country phase writes one
  `chart_data_<country>` table per country chart (`chart_data_global`,
  `chart_data_us`, `chart_data_in`, `chart_data_kr`, `chart_data_gb`,
  `chart_data_mx`, ...). Every table keeps the same columns, so extraction
  must iterate all of them instead of assuming a single table name. The
  legacy `chart_data` name remains supported so old archives keep working.
- **Table discovery is prefix-based**: a table is considered a chart table
  when it is exactly `chart_data` or starts with `chart_data_`. This keeps
  auxiliary or future tables out of the artist extraction.
- **Error handling philosophy**: `create_database()` **raises** on error
  because a missing schema is a hard failure that must abort the pipeline.
  All other functions **log and return a safe default** (`(False, None,
  None)`, `0`, `None`, `{}`, `set()`) so a single bad record or missing
  file does not crash the whole run.
- **Idempotency**: `create_database()` can be called repeatedly. On an
  existing table, it inspects `PRAGMA table_info(artist)` and adds the
  `macro_genre` column only if missing (schema migration for databases
  created before the genre feature was introduced).
- **Partial-update contract**: `insert_artist()` does not blindly
  overwrite. An existing non-placeholder `country` or `macro_genre` is
  preserved; only missing or `"Unknown"` values are filled. This is what
  makes re-runs safe: previously resolved metadata is never lost to a
  later failure.
- **Column-name tolerance**: chart tables may carry the artist column under
  different names depending on the scraper version (`"Artist Names"`,
  `"Artist"`, `"Artists"`, `"artist"`, `"Artista"`). Column detection probes
  all of them before giving up on a table. Identifiers are always quoted,
  so names containing spaces are safe.
- **SQL injection posture**: all user-supplied values are passed as
  parameters (`?` placeholders). The only f-string interpolations are
  trusted identifiers read from `sqlite_master`/`PRAGMA table_info` and
  wrapped by `_quote_identifier()`; no raw artist, country, or genre string
  is ever interpolated into SQL.
- **Filename parsing**: `get_latest_chart_database()` extracts `(year,
  week)` from `youtube_charts_YYYY-WW.db` for deterministic sorting. Files
  whose name does not match the pattern fall back to `(0, mtime)`, which
  sorts **before** any valid file, so malformed names never shadow valid
  ones.
- **Connection lifecycle**: every function opens and closes its own
  connection. No connection is kept as a module-level singleton, which
  avoids cross-thread `sqlite3` issues and stale-lock errors.
- **Logger conventions**: success paths log at `info` with emoji prefixes
  (`✅`, `➕`, `🔄`, `📊`, `📁`) consistent with the scraper's output style;
  recoverable errors log at `debug` to avoid noise; unrecoverable errors log
  at `error` with `❌`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re
import sqlite3
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

from ..config import ARTIST_DB_PATH, CHARTS_DB_DIR, logger
from .artist_parser import split_artists

# ============================================================================
# CONSTANTS
# ============================================================================
_CHART_DB_GLOB = "youtube_charts_*.db"
_CHART_DB_FILENAME_PATTERN = re.compile(
    r"youtube_charts_(\d{4})-W(\d{1,2})\.db"
)

_ARTIST_TABLE_NAME = "artist"

# Legacy single-table name and the prefix used by the multi-country phase.
_LEGACY_CHART_TABLE_NAME = "chart_data"
_CHART_TABLE_PREFIX = "chart_data_"

_ARTIST_COLUMN_CANDIDATES = [
    "Artist Names",
    "Artist",
    "Artists",
    "artist",
    "Artista",
]

_PLACEHOLDER_UNKNOWN = "Unknown"


# ============================================================================
# IDENTIFIER AND TABLE HELPERS
# ============================================================================
def _quote_identifier(identifier: str) -> str:
    """
    Quote a SQLite identifier for safe interpolation into SQL.

    Parameters
    ----------
    identifier : str
        Table or column name read from `sqlite_master` or `PRAGMA`.

    Returns
    -------
    str
        The identifier wrapped in double quotes, with embedded double quotes
        escaped by doubling, as required by SQLite.

    Notes
    -----
    Identifiers are trusted (they come from SQLite metadata), but quoting is
    applied unconditionally to support names with spaces and reserved words
    without branching at every call site.
    """
    return '"' + identifier.replace('"', '""') + '"'


def _is_chart_table(table_name: str) -> bool:
    """
    Return True when a table name belongs to the chart-data family.

    Parameters
    ----------
    table_name : str
        Physical table name read from `sqlite_master`.

    Returns
    -------
    bool
        True for the legacy `chart_data` table and for any
        `chart_data_<country>` table; False otherwise.

    Notes
    -----
    The prefix check is exact (`chart_data_`), so tables like
    `chart_data_backup` are treated as chart tables too. That is intentional:
    backup tables produced by the scraper carry the same schema and their
    artists are safe to enrich.
    """
    return (
        table_name == _LEGACY_CHART_TABLE_NAME
        or table_name.startswith(_CHART_TABLE_PREFIX)
    )


def _chart_table_sort_key(table_name: str) -> Tuple[int, str]:
    """
    Build a deterministic processing order for chart tables.

    Parameters
    ----------
    table_name : str
        Chart table name.

    Returns
    -------
    tuple
        `(rank, table_name)` where `chart_data_global` sorts first, the
        legacy `chart_data` table second, and every country table afterwards
        in alphabetical order.

    Notes
    -----
    Global charts are processed first because they carry the broadest artist
    base; resolving them early maximizes in-run deduplication for the
    country-specific tables.
    """
    if table_name == "chart_data_global":
        return (0, table_name)
    if table_name == _LEGACY_CHART_TABLE_NAME:
        return (1, table_name)
    return (2, table_name)


# ============================================================================
# ARTIST DATABASE — SCHEMA
# ============================================================================
def create_database() -> None:
    """
    Create the artist database schema, or migrate an existing one.

    Creates the `artist` table with columns `name` (TEXT PRIMARY KEY),
    `country` (TEXT), and `macro_genre` (TEXT) if the table does not
    exist. If the table exists but is missing the `macro_genre` column
    (i.e., created by an older version of the pipeline), it is added via
    `ALTER TABLE`.

    Returns
    -------
    None

    Raises
    ------
    Exception
        Any SQLite error propagates after being logged at `error` level.
        Schema failures are hard failures: the pipeline cannot proceed
        without the artist table.

    Notes
    -----
    - Idempotent: safe to call on every pipeline run.
    - Uses `PRAGMA table_info(artist)` for migration detection rather than
      attempting `ALTER TABLE` unconditionally (which would fail on
      repeated runs).
    """
    try:
        conn = sqlite3.connect(str(ARTIST_DB_PATH))
        cursor = conn.cursor()

        cursor.execute(
            "SELECT name FROM sqlite_master "
            "WHERE type='table' AND name=?",
            (_ARTIST_TABLE_NAME,),
        )
        exists = cursor.fetchone()

        if not exists:
            # --- Fresh schema ---
            cursor.execute(
                f"""
                CREATE TABLE {_ARTIST_TABLE_NAME} (
                    name TEXT PRIMARY KEY,
                    country TEXT,
                    macro_genre TEXT
                )
                """
            )
            conn.commit()
            logger.info(
                "✅ Table 'artist' created (name, country, macro_genre)"
            )
        else:
            # --- Migration check for the macro_genre column ---
            cursor.execute(f"PRAGMA table_info({_ARTIST_TABLE_NAME})")
            columns = [col[1] for col in cursor.fetchall()]

            if "macro_genre" not in columns:
                cursor.execute(
                    f"ALTER TABLE {_ARTIST_TABLE_NAME} "
                    "ADD COLUMN macro_genre TEXT"
                )
                conn.commit()
                logger.info(
                    "✅ Added 'macro_genre' column to existing table"
                )
            else:
                logger.info("✅ Table 'artist' exists with all columns")

        conn.close()

    except Exception as e:
        logger.error(f"❌ Database error: {e}")
        raise


# ============================================================================
# ARTIST DATABASE — LOOKUP
# ============================================================================
def artist_in_database(
    artist: str,
) -> Tuple[bool, Optional[str], Optional[str]]:
    """
    Check whether an artist exists in the database and return stored data.

    Parameters
    ----------
    artist : str
        Artist name (exact match, case-sensitive as stored).

    Returns
    -------
    tuple of (bool, str or None, str or None)
        A tuple `(exists, country, macro_genre)` where:
        - `exists` is True if the artist row exists.
        - `country` is the stored country, or None.
        - `macro_genre` is the stored genre, or None.
        On any DB error, returns `(False, None, None)`.

    Notes
    -----
    - Lookup is by primary key (`name`), so it is O(log n) and exact.
    - Errors are logged at `debug` and swallowed: a failed lookup is
      treated as "not found" so the caller will attempt resolution and
      then call `insert_artist()`.
    """
    try:
        conn = sqlite3.connect(str(ARTIST_DB_PATH))
        cursor = conn.cursor()
        cursor.execute(
            f"SELECT country, macro_genre FROM {_ARTIST_TABLE_NAME} "
            "WHERE name = ?",
            (artist,),
        )
        res = cursor.fetchone()
        conn.close()

        if res:
            return True, res[0], res[1]
        return False, None, None

    except Exception as e:
        logger.debug(f"Database query error: {e}")
        return False, None, None


# ============================================================================
# ARTIST DATABASE — INSERT / UPDATE
# ============================================================================
def insert_artist(
    artist: str,
    country: str,
    genre: Optional[str] = None,
    source: str = "",
) -> None:
    """
    Insert a new artist or fill missing fields for an existing one.

    Performs a selective upsert: if the artist already exists, only the
    fields that are missing or hold the placeholder `"Unknown"` are
    updated. Previously resolved non-placeholder values are preserved.

    Parameters
    ----------
    artist : str
        Artist name (primary key).
    country : str
        Country name, or `"Unknown"` if unresolved.
    genre : str, optional
        Macro-genre name, or `"Unknown"`/None if unresolved.
    source : str, optional
        Human-readable description of the source that produced the data,
        used only for logging (e.g., `"MusicBrainz"`, `"Groq"`).

    Returns
    -------
    None

    Notes
    -----
    - **Partial-update semantics** (the core contract of this function):
      - `country` is written only if `country != "Unknown"` **and** the
        existing value is falsy or `"Unknown"`.
      - `macro_genre` is written only if `genre` is truthy **and**
        `!= "Unknown"` **and** the existing value is falsy or `"Unknown"`.
      - If neither field qualifies for update, the row is left untouched
        and no `COMMIT` occurs.
    - Successful inserts log with `➕`; successful updates log with `🔄`;
      non-placeholder inserts via the fallback path log with `✅`.
    - Errors are logged at `error` and swallowed: a single bad record does
      not abort the pipeline.
    """
    try:
        conn = sqlite3.connect(str(ARTIST_DB_PATH))
        cursor = conn.cursor()
        cursor.execute(
            f"SELECT country, macro_genre FROM {_ARTIST_TABLE_NAME} "
            "WHERE name = ?",
            (artist,),
        )
        existing = cursor.fetchone()

        if existing:
            # --- Existing row: selective update ---
            existing_country, existing_genre = existing

            update_country = (
                country != _PLACEHOLDER_UNKNOWN
                and (not existing_country or existing_country == _PLACEHOLDER_UNKNOWN)
            )
            update_genre = (
                genre
                and genre != _PLACEHOLDER_UNKNOWN
                and (
                    not existing_genre
                    or existing_genre == _PLACEHOLDER_UNKNOWN
                    or existing_genre is None
                )
            )

            if update_country or update_genre:
                set_clauses = []
                params = []

                if update_country:
                    set_clauses.append("country = ?")
                    params.append(country)
                if update_genre:
                    set_clauses.append("macro_genre = ?")
                    params.append(genre)

                params.append(artist)
                cursor.execute(
                    f"UPDATE {_ARTIST_TABLE_NAME} "
                    f"SET {', '.join(set_clauses)} "
                    "WHERE name = ?",
                    params,
                )
                conn.commit()

                if source:
                    logger.info(
                        f"  🔄 {artist} → "
                        f"Country: "
                        f"{country if update_country else existing_country} | "
                        f"Genre: "
                        f"{genre if update_genre else existing_genre} "
                        f"({source})"
                    )
        else:
            # --- New row: plain insert ---
            cursor.execute(
                f"INSERT INTO {_ARTIST_TABLE_NAME} "
                "(name, country, macro_genre) VALUES (?, ?, ?)",
                (artist, country, genre),
            )
            conn.commit()

            if source:
                logger.info(
                    f"  ➕ {artist} → Country: {country} | "
                    f"Genre: {genre or 'N/A'} ({source})"
                )
            else:
                logger.info(
                    f"  ✅ {artist} → Country: {country} | "
                    f"Genre: {genre or 'N/A'}"
                )

        conn.close()

    except Exception as e:
        logger.error(f"Error inserting {artist}: {e}")


# ============================================================================
# ARTIST DATABASE — STATS
# ============================================================================
def count_artists_in_database() -> int:
    """
    Return the total number of artists stored in the database.

    Returns
    -------
    int
        Row count of the `artist` table, or `0` on any DB error.

    Notes
    -----
    Errors are silently swallowed (returning `0`) because this function is
    used for logging and summary output, not for critical decisions.
    """
    try:
        conn = sqlite3.connect(str(ARTIST_DB_PATH))
        cursor = conn.cursor()
        cursor.execute(f"SELECT COUNT(*) FROM {_ARTIST_TABLE_NAME}")
        total = cursor.fetchone()[0]
        conn.close()
        return total
    except Exception:
        return 0


# ============================================================================
# CHART DATABASE — DISCOVERY
# ============================================================================
def get_latest_chart_database() -> Optional[Path]:
    """
    Find the most recent YouTube chart database in the charts directory.

    Databases are expected to follow the naming pattern
    `youtube_charts_YYYY-WW.db`, where `YYYY` is the ISO year and `WW` the
    ISO week number.

    Returns
    -------
    Path or None
        Path to the latest database (by parsed year/week), or None if the
        directory is missing, empty, or an error occurs.

    Notes
    -----
    - Sorting key is `(year, week)` parsed from the filename. Files whose
      name does not match the expected pattern fall back to `(0, mtime)`,
      which sorts **before** any valid file — malformed names never
      shadow valid ones.
    - The directory is checked via `CHARTS_DB_DIR.exists()` before globbing
      to produce a clear error message when the pipeline has not run yet.
    """
    if not CHARTS_DB_DIR.exists():
        logger.error(f"❌ Directory not found: {CHARTS_DB_DIR}")
        return None

    db_files = list(CHARTS_DB_DIR.glob(_CHART_DB_GLOB))
    if not db_files:
        logger.error("❌ No chart databases found")
        return None

    def week_key(file_path: Path) -> tuple:
        """
        Build a sort key `(year, week)` from the chart database filename.

        Parameters
        ----------
        file_path : Path
            Path to a chart database file.

        Returns
        -------
        tuple
            `(year, week)` when the filename matches the expected pattern;
            `(0, mtime)` otherwise, so malformed names sort before valid
            ones.
        """
        match = _CHART_DB_FILENAME_PATTERN.search(file_path.name)
        if match:
            year = int(match.group(1))
            week = int(match.group(2))
            return (year, week)
        return (0, file_path.stat().st_mtime)

    latest = max(db_files, key=week_key)
    logger.info(f"📁 Using database: {latest.name}")
    return latest


# ============================================================================
# CHART DATABASE — TABLE DISCOVERY
# ============================================================================
def get_chart_tables(db_path: Path) -> List[str]:
    """
    List every chart table present in a weekly chart database.

    Parameters
    ----------
    db_path : Path
        Path to the chart SQLite database.

    Returns
    -------
    list of str
        Chart table names ordered by `_chart_table_sort_key()` (global
        first, legacy second, country tables alphabetically). Empty list on
        any error or when no chart table is found.

    Notes
    -----
    - Supports both schemas: the legacy single `chart_data` table and the
      multi-country `chart_data_<country>` family. No assumption is made
      about which country codes exist.
    - The query reads `sqlite_master` only; it never trusts a hardcoded
      table list, so adding charts in the downloader requires no changes
      here.
    """
    if not db_path.exists():
        logger.error(f"❌ File not found: {db_path}")
        return []

    try:
        conn = sqlite3.connect(str(db_path))
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
            table_names = [row[0] for row in cursor.fetchall()]
        finally:
            conn.close()
    except Exception as e:
        logger.error(f"❌ Error listing chart tables: {e}")
        return []

    tables = sorted(
        (name for name in table_names if _is_chart_table(name)),
        key=_chart_table_sort_key,
    )

    if not tables:
        logger.error(
            "❌ No chart tables found "
            "(expected 'chart_data' or 'chart_data_<country>')"
        )

    return tables


# ============================================================================
# CHART DATABASE — ARTIST EXTRACTION
# ============================================================================
def _detect_artist_column(
    cursor: sqlite3.Cursor, table_name: str
) -> Optional[str]:
    """
    Detect the artist column of a chart table.

    Parameters
    ----------
    cursor : sqlite3.Cursor
        Open cursor on the chart database.
    table_name : str
        Physical table name.

    Returns
    -------
    str or None
        The first artist-column candidate present in the table, or None when
        none of the known names match.

    Notes
    -----
    - The candidate order reflects the scraper's historical column names,
      with the current `"Artist Names"` first.
    - `PRAGMA table_info` returns the physical names; no normalization is
      applied because the query needs the exact identifier.
    """
    cursor.execute(f"PRAGMA table_info({_quote_identifier(table_name)})")
    columns = [row[1] for row in cursor.fetchall()]

    for candidate in _ARTIST_COLUMN_CANDIDATES:
        if candidate in columns:
            return candidate

    return None


def get_artists_by_chart_table(db_path: Path) -> Dict[str, Set[str]]:
    """
    Extract unique artist names from every chart table in a database.

    Parameters
    ----------
    db_path : Path
        Path to the chart SQLite database (typically obtained from
        `get_latest_chart_database()`).

    Returns
    -------
    dict of str -> set of str
        Mapping `table_name -> unique artist names`. Tables without a
        recognizable artist column are logged and omitted. Returns an empty
        dict on any fatal error.

    Notes
    -----
    - A single connection is shared across all tables in the file; each
      table is queried independently.
    - Each row value is passed through `split_artists()` so collaborations
      (`"A feat. B"`) contribute both artists.
    - Per-table failures are isolated: a malformed table is skipped and the
      remaining tables are still processed.
    - The returned dict preserves the deterministic order produced by
      `get_chart_tables()`, which `__main__` relies on for logging and
      processing precedence.
    """
    if not db_path.exists():
        logger.error(f"❌ File not found: {db_path}")
        return {}

    tables = get_chart_tables(db_path)
    if not tables:
        return {}

    artists_by_table: Dict[str, Set[str]] = {}

    try:
        conn = sqlite3.connect(str(db_path))
    except Exception as e:
        logger.error(f"❌ Error opening database: {e}")
        return {}

    try:
        cursor = conn.cursor()

        for table_name in tables:
            try:
                artist_column = _detect_artist_column(cursor, table_name)
                if not artist_column:
                    logger.error(
                        f"❌ No artist column found in '{table_name}'"
                    )
                    continue

                safe_table = _quote_identifier(table_name)
                safe_column = _quote_identifier(artist_column)

                cursor.execute(
                    f"SELECT {safe_column} FROM {safe_table} "
                    f"WHERE {safe_column} IS NOT NULL"
                )
                rows = cursor.fetchall()

                table_artists: Set[str] = set()
                for row in rows:
                    if row[0]:
                        table_artists.update(split_artists(str(row[0])))

                artists_by_table[table_name] = table_artists
                logger.info(
                    f"📊 {table_name}: {len(table_artists)} unique artists"
                )

            except Exception as e:
                logger.error(
                    f"❌ Error reading table '{table_name}': {e}"
                )

    finally:
        conn.close()

    return artists_by_table


def get_artists_from_chart_db(db_path: Path) -> Set[str]:
    """
    Extract all unique artist names from a YouTube chart database.

    Backward-compatible union of `get_artists_by_chart_table()` across every
    chart table in the file.

    Parameters
    ----------
    db_path : Path
        Path to the chart SQLite database.

    Returns
    -------
    set of str
        Unique artist names found in any chart table. Empty set on any
        error or when no artist column can be identified.

    Notes
    -----
    - Prefer `get_artists_by_chart_table()` in the orchestrator: it preserves
      per-table boundaries, which the new multi-country phase needs for
      progress reporting and in-run deduplication.
    - This function exists so external callers and older scripts that only
      need the flat set keep working without changes.
    """
    artists_by_table = get_artists_by_chart_table(db_path)

    artists: Set[str] = set()
    for table_artists in artists_by_table.values():
        artists.update(table_artists)

    logger.info(
        f"📊 {len(artists)} unique artists across "
        f"{len(artists_by_table)} chart table(s)"
    )
    return artists
