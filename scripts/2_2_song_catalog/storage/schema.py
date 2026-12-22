"""
Catalog Schema
============================================================================
Creates and migrates the `artist_track` catalog table.

Features
--------
- Idempotent creation of the `artist_track` table.
- Adds missing columns (`artist_country`, `genre`, `macro_genre`,
  `genre_scene`, `resolution_version`, `artists_found`) to older catalogs.
- Removes duplicate `(artist_names, track_name)` rows and creates the unique
  index `ux_artist_track_natural_key`.
- Uses single-quoted SQL defaults so the DDL does not depend on SQLite's
  double-quoted string extension.
- Propagates `sqlite3.Error` when table creation or `ALTER TABLE` fails.

Dependencies
------------
- Internal: `..config` (logger).
- External: sqlite3 (stdlib).
- Downstream: `migration.orchestrator`, `storage.__init__`,
  `utils.db_utils`.

Requirements
------------
- Python 3.7+.

Notes
-----
- The table uses `(artist_names, track_name)` as a natural key with an
  auto-incremented `id`; the unique index enforces it at the database level.
- Duplicate rows from older catalogs are removed before the index is created,
  keeping the row with the lowest `id` for each natural key.
- Migrated columns use defaults for unresolved values so the next run can
  select those rows for repair.
- Each `ALTER TABLE` runs in its own transaction; failures are logged and
  re-raised so the pipeline stops instead of continuing with missing columns.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3

from ..config import logger


# ============================================================================
# SCHEMA MANAGEMENT
# ============================================================================
def _ensure_natural_key_index(connection: sqlite3.Connection) -> None:
    """Deduplicate legacy rows and ensure the unique natural-key index."""
    dedup_statement = """
        DELETE FROM artist_track
        WHERE id NOT IN (
            SELECT MIN(id) FROM artist_track
            GROUP BY artist_names, track_name
        )
    """
    index_statement = """
        CREATE UNIQUE INDEX IF NOT EXISTS ux_artist_track_natural_key
            ON artist_track(artist_names, track_name)
    """
    try:
        with connection:
            removed = connection.execute(dedup_statement).rowcount
            connection.execute(index_statement)
    except sqlite3.Error as e:
        logger.error(f"   ❌ Unique index initialization error: {e}")
        raise
    if removed:
        logger.warning(
            f"   ⚠️  Removed {removed:,} duplicate artist_track rows."
        )


def initialize_target_schema(connection: sqlite3.Connection) -> None:
    """
    Ensure the target catalog table and natural-key index exist.

    Creates the `artist_track` table when missing. Existing tables receive
    any missing columns through `ALTER TABLE` with safe defaults. Duplicate
    `(artist_names, track_name)` rows are removed before the unique index is
    created.

    Parameters
    ----------
    connection : sqlite3.Connection
        Active connection to the target database.

    Raises
    ------
    sqlite3.Error
        If schema creation or migration fails.
    """
    cursor = connection.cursor()

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='artist_track'"
    )
    table_exists = cursor.fetchone() is not None

    if not table_exists:
        ddl_statement = """
            CREATE TABLE artist_track (
                id                 INTEGER PRIMARY KEY AUTOINCREMENT,
                artist_names       VARCHAR(200) NOT NULL,
                track_name         VARCHAR(200) NOT NULL,
                artist_country     TEXT NOT NULL,
                genre              TEXT NOT NULL DEFAULT 'Multi-genre',
                macro_genre        TEXT NOT NULL DEFAULT 'Multi-genre',
                genre_scene        TEXT NOT NULL DEFAULT 'Multi-scene',
                resolution_version TEXT NOT NULL DEFAULT '',
                artists_found      TEXT
            )
        """
        try:
            with connection:
                connection.execute(ddl_statement)
            logger.info("   ✅ Created artist_track table with extended schema.")
        except sqlite3.Error as e:
            logger.error(f"   ❌ Schema initialization error: {e}")
            raise
        _ensure_natural_key_index(connection)
        return

    cursor.execute("PRAGMA table_info(artist_track)")
    columns = {row[1] for row in cursor.fetchall()}

    new_columns = []
    if "artist_country" not in columns:
        new_columns.append(
            ("artist_country", "TEXT NOT NULL DEFAULT 'Unknown'")
        )
    if "genre" not in columns:
        new_columns.append(
            ("genre", "TEXT NOT NULL DEFAULT 'Multi-genre'")
        )
    if "macro_genre" not in columns:
        new_columns.append(
            ("macro_genre", "TEXT NOT NULL DEFAULT 'Multi-genre'")
        )
    if "genre_scene" not in columns:
        new_columns.append(
            ("genre_scene", "TEXT NOT NULL DEFAULT 'Multi-scene'")
        )
    if "resolution_version" not in columns:
        new_columns.append(
            ("resolution_version", "TEXT NOT NULL DEFAULT ''")
        )
    if "artists_found" not in columns:
        new_columns.append(("artists_found", "TEXT"))

    for col_name, col_def in new_columns:
        try:
            with connection:
                connection.execute(
                    f"ALTER TABLE artist_track ADD COLUMN {col_name} {col_def}"
                )
            logger.info(
                f"   ✅ Added column {col_name} to existing artist_track table."
            )
        except sqlite3.Error as e:
            logger.error(f"   ❌ Could not add column {col_name}: {e}")
            raise

    if new_columns:
        logger.info("   ✅ Schema migration completed.")
    else:
        logger.info("   ✅ Schema already up to date.")

    _ensure_natural_key_index(connection)
