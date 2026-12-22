"""
Migration Connections
============================================================================
Opens and closes the source and target SQLite connections.

Features
--------
- Opens the source database in read-only URI mode with `sqlite3.Row`.
- Opens or creates the target catalog database.
- Closes any opened connection silently during cleanup paths.

Dependencies
------------
- Internal: `..config` (logger).
- External: pathlib, sqlite3 (stdlib).
- Downstream: `migration.orchestrator`.

Requirements
------------
- Python 3.7+.

Notes
-----
- Read-only source mode prevents accidental modification of Script 1 data.
- The source path is resolved and percent-encoded through `Path.as_uri()`, so
  filenames containing `#`, `?` or `%` open the intended database.
- `close_connections()` ignores errors so cleanup never hides the original
  failure.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from pathlib import Path
from typing import Optional

from ..config import logger


# ============================================================================
# CONNECTION MANAGEMENT
# ============================================================================
def open_source_connection(source_path: Path) -> sqlite3.Connection:
    """Open the source chart database in read-only mode."""
    source_uri = f"{source_path.resolve().as_uri()}?mode=ro"
    connection = sqlite3.connect(source_uri, uri=True)
    connection.row_factory = sqlite3.Row
    return connection


def open_target_connection(
    target_path: Path, target_exists: bool
) -> sqlite3.Connection:
    """Open or create the target catalog database and log its state."""
    connection = sqlite3.connect(target_path)
    if target_exists:
        target_size_kb = target_path.stat().st_size / 1024
        logger.info(
            f"   ✅ Target connection established "
            f"(existing: {target_size_kb:.1f} KB)."
        )
    else:
        logger.info("   ✅ Target connection established (new database).")
    return connection


def close_connections(*connections: Optional[sqlite3.Connection]) -> None:
    """Close every non-None connection, ignoring close errors."""
    for conn in connections:
        if conn is not None:
            try:
                conn.close()
            except sqlite3.Error:
                pass
