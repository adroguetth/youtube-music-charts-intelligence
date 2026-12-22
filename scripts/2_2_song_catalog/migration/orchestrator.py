"""
Migration Orchestrator
============================================================================
Coordinates the nine ETL phases that maintain the song catalog.

Features
--------
- Locates the latest source database and loads the artist lookup.
- Opens source/target connections and migrates the target schema.
- Runs repair, extraction, insertion and reporting phases in order.
- Returns exit code `0` on success and `1` on failure.

Dependencies
------------
- Internal: `..config` (paths, logger), `..storage` (`ArtistMetadata`,
  `get_catalog_statistics`, `initialize_target_schema`,
  `load_artist_lookup`), `.source` (`_get_most_recent_database`,
  `_get_week_identifier_from_filename`), `.chart_tables`
  (`_discover_chart_tables`), `.connections` (`open_source_connection`,
  `open_target_connection`, `close_connections`), `.phases.repair`
  (`repair_incomplete_records`), `.phases.extract`
  (`extract_artist_track_pairs`), `.phases.insert` (`insert_new_songs`),
  `.phases.reporting` (`report_catalog_statistics`,
  `print_completion_summary`).
- External: datetime, sqlite3, typing (stdlib).
- Downstream: `migration.__init__`, `migrate.py`.

Requirements
------------
- Python 3.7+.

Notes
-----
- The pipeline is idempotent: existing pairs are skipped and only incomplete
  or outdated rows are repaired.
- Connection and schema failures close any opened connections before
  returning `1`.
- Paths are read from `config` at call time so tests can redirect them.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from datetime import datetime
from typing import List, Optional

from .. import config
from ..config import logger
from ..storage import (
    initialize_target_schema,
    load_artist_lookup,
)
from ..storage.catalog import get_catalog_statistics
from .chart_tables import _discover_chart_tables
from .connections import (
    close_connections,
    open_source_connection,
    open_target_connection,
)
from .phases.extract import extract_artist_track_pairs
from .phases.insert import insert_new_songs
from .phases.repair import repair_incomplete_records
from .phases.reporting import (
    print_completion_summary,
    report_catalog_statistics,
)
from .source import (
    _get_most_recent_database,
    _get_week_identifier_from_filename,
)


# ============================================================================
# MAIN ETL PIPELINE
# ============================================================================
def migrate_data() -> int:
    """
    Execute the ETL pipeline to update the song catalog.

    Returns
    -------
    int
        Exit code (0 = success, 1 = failure).
    """
    print("\n" + "=" * 70)
    print("🎵 YOUTUBE CHARTS - SONG CATALOG BUILDER")
    print("   IDEMPOTENT ETL PIPELINE FOR ARTIST-TRACK CATALOG")
    print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)

    logger.info("\n1. 🔍 LOCATING MOST RECENT SOURCE DATABASE...")
    source_dir = config.SOURCE_DIR
    if not source_dir.exists():
        logger.error(f"   ❌ Source directory does not exist: {source_dir}")
        logger.error("   ℹ️  Please run Script 1 first to populate chart databases.")
        return 1

    source_path = _get_most_recent_database(source_dir)
    if not source_path:
        logger.error("   ❌ No database files found matching pattern youtube_charts_20XX-WXX.db")
        logger.error(f"   📁 Directory: {source_dir}")
        return 1

    source_week_id = _get_week_identifier_from_filename(source_path.name)
    source_size_kb = source_path.stat().st_size / 1024
    logger.info(f"   ✅ Source identified: {source_path.name}")
    logger.info(f"   📆 Week identifier: {source_week_id}")
    logger.info(f"   📊 File size: {source_size_kb:.1f} KB")

    logger.info("\n2. 🌍 LOADING ARTIST METADATA DATABASE...")
    artist_lookup = load_artist_lookup()

    logger.info("\n3. 🔗 ESTABLISHING DATABASE CONNECTIONS...")
    target_path = config.TARGET_DIR / config.TARGET_DB_NAME
    target_exists = target_path.exists()
    chart_tables: List[str] = []
    source_conn: Optional[sqlite3.Connection] = None
    target_conn: Optional[sqlite3.Connection] = None

    try:
        source_conn = open_source_connection(source_path)
        source_cursor = source_conn.cursor()
        chart_tables = _discover_chart_tables(source_cursor)
        if not chart_tables:
            logger.error(
                "   ❌ Source database contains no chart tables "
                "(expected 'chart_data' or 'chart_data_<country>')."
            )
            close_connections(source_conn)
            return 1
        logger.info(
            "   ✅ Source connection established (read-only mode); "
            f"chart tables: {', '.join(chart_tables)}."
        )
        target_conn = open_target_connection(target_path, target_exists)
    except sqlite3.Error as e:
        logger.error(f"   ❌ Database connection error: {e}")
        close_connections(source_conn, target_conn)
        return 1

    logger.info("\n4. 📋 INITIALIZING TARGET SCHEMA...")
    try:
        initialize_target_schema(target_conn)
        initial_count, _initial_max_id = get_catalog_statistics(target_conn)
        logger.info(f"   📊 Current catalog size: {initial_count:,} records")
    except sqlite3.Error as e:
        logger.error(f"   ❌ Schema initialization failed: {e}")
        close_connections(source_conn, target_conn)
        return 1

    logger.info("\n5. 🔧 REPAIRING HISTORICAL INCOMPLETE RECORDS...")
    status, repaired_count = repair_incomplete_records(
        target_conn, artist_lookup
    )
    if status != 0:
        close_connections(source_conn, target_conn)
        return 1

    logger.info("\n6. 📤 EXTRACTING ARTIST-TRACK PAIRS FROM CURRENT CHART...")
    status, all_rows = extract_artist_track_pairs(source_conn, chart_tables)
    if status != 0:
        close_connections(source_conn, target_conn)
        return 1
    if not all_rows:
        close_connections(source_conn, target_conn)
        return 0

    logger.info("\n7. 💾 PROCESSING CURRENT CHART (INSERT NEW SONGS ONLY)...")
    status, inserted_count, _skipped_count, _error_count = insert_new_songs(
        target_conn, all_rows, artist_lookup
    )
    if status != 0:
        close_connections(source_conn, target_conn)
        return 1

    report_catalog_statistics(
        target_conn, target_path, initial_count, inserted_count
    )

    close_connections(source_conn, target_conn)
    print_completion_summary(repaired_count, inserted_count)
    return 0
