"""
Artist Table Schema
============================================================================
Create the persistent artist table and migrate older databases in place.

The table stores both genre levels: `genre` (specific canonical genre) and
`macro_genre` (derived aggregation), plus `source` and `updated_at` for
auditing.

Features
--------
- Fresh schema creation with every required column.
- Idempotent, in-place migration that adds only the missing columns.
- Path read from `config` at call time so tests can point the module at a
  temporary database without re-importing it.

Dependencies
------------
- Internal: `...config` (ARTIST_DB_PATH, logger), `..text_utils`
  (artist_key).
- External: sqlite3, datetime (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from datetime import datetime, timezone

from ... import config
from ...config import logger
from ..text_utils import artist_key

_ARTIST_TABLE_NAME = "artist"
_NAME_KEY_INDEX = "idx_artist_name_key"

# Columns added after the first schema version. Each is added through an
# idempotent `ALTER TABLE` only when `PRAGMA table_info(artist)` says it is
# missing, so the migration is safe on every run.
_MIGRATION_COLUMNS = [
    ("macro_genre", "TEXT"),
    ("genre", "TEXT"),
    ("source", "TEXT"),
    ("updated_at", "TIMESTAMP"),
    ("name_key", "TEXT"),
]


def _backfill_name_keys(cursor: sqlite3.Cursor) -> None:
    """Populate `name_key` for rows written before the column existed."""
    cursor.execute(f"SELECT rowid, name FROM {_ARTIST_TABLE_NAME}")
    updates = [
        (artist_key(name) or None, rowid)
        for rowid, name in cursor.fetchall()
    ]
    if updates:
        cursor.executemany(
            f"UPDATE {_ARTIST_TABLE_NAME} SET name_key = ? WHERE rowid = ?",
            updates,
        )


def _utc_now() -> str:
    """Return the current UTC timestamp as an ISO-8601 string."""
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def create_database() -> None:
    """
    Create the artist database schema, or migrate an existing one.

    Creates the `artist` table with columns `name` (TEXT PRIMARY KEY),
    `country` (TEXT), `macro_genre` (TEXT), `genre` (TEXT), `source` (TEXT),
    `updated_at` (TIMESTAMP) and `name_key` (TEXT) if the table does not
    exist. If the table exists but is missing any of those columns (i.e.,
    created by an older version of the pipeline), the missing columns are
    added via `ALTER TABLE` and `name_key` is backfilled.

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
    - `genre` stores the specific canonical genre (for example `Grunge`),
      while `macro_genre` stores its derived aggregation (for example
      `Alternative`).
    - `name_key` is the comparison key produced by `artist_key()`; it is
      used to merge punctuation, accent and case variants of one artist.
    """
    try:
        conn = sqlite3.connect(str(config.ARTIST_DB_PATH))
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
                    macro_genre TEXT,
                    genre TEXT,
                    source TEXT,
                    updated_at TIMESTAMP,
                    name_key TEXT
                )
                """
            )
            conn.commit()
            cursor.execute(
                f"CREATE INDEX IF NOT EXISTS {_NAME_KEY_INDEX} "
                f"ON {_ARTIST_TABLE_NAME}(name_key)"
            )
            conn.commit()
            logger.info(
                "✅ Table 'artist' created "
                "(name, country, macro_genre, genre, source, updated_at, "
                "name_key)"
            )
        else:
            # --- Idempotent migration for later columns ---
            cursor.execute(f"PRAGMA table_info({_ARTIST_TABLE_NAME})")
            columns = [col[1] for col in cursor.fetchall()]

            added = []
            for column, column_type in _MIGRATION_COLUMNS:
                if column not in columns:
                    cursor.execute(
                        f"ALTER TABLE {_ARTIST_TABLE_NAME} "
                        f"ADD COLUMN {column} {column_type}"
                    )
                    added.append(column)

            if added:
                conn.commit()
                logger.info(
                    "✅ Added missing column(s) to existing table: "
                    + ", ".join(added)
                )
            else:
                logger.info("✅ Table 'artist' exists with all columns")

            # Keep the comparison key in sync for rows created by older
            # versions and make key lookups fast.
            _backfill_name_keys(cursor)
            cursor.execute(
                f"CREATE INDEX IF NOT EXISTS {_NAME_KEY_INDEX} "
                f"ON {_ARTIST_TABLE_NAME}(name_key)"
            )
            conn.commit()

        conn.close()

    except Exception as e:
        logger.error(f"❌ Database error: {e}")
        raise
