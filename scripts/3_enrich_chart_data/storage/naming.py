"""
Storage Naming - Chart and Enriched Table Name Conventions
============================================================================
Maps source chart tables to per-table enriched output table names.

Features
--------
- Detection of `chart_data`, `chart_data_global`, and `chart_data_<suffix>`.
- Detection and validation of `enriched_songs_<suffix>` tables.
- Deterministic processing order: global, legacy, then countries.
- Bidirectional suffix/table-name conversion helpers.

Dependencies
------------
- Internal: None.
- External: `re` (stdlib).
- Downstream: `storage.input_repository`, `storage.output_repository`,
  `storage.__init__`, and pipeline phases.

Requirements
------------
- Python 3.10+

Notes
-----
- `chart_data` is the legacy single-table layout and maps to
  `enriched_songs_legacy`; every other source maps by its suffix.
- Unrecognized table names return themselves from `chart_table_to_suffix`
  as a defensive fallback; callers should validate before use.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import re


# ============================================================================
# TABLE NAME CONSTANTS
# ============================================================================
CHART_TABLE_PREFIX = "chart_data_"
LEGACY_CHART_TABLE = "chart_data"
GLOBAL_CHART_TABLE = "chart_data_global"

ENRICHED_TABLE_PREFIX = "enriched_songs_"
ENRICHED_TABLE_PATTERN = re.compile(r"^enriched_songs_[A-Za-z0-9_]+$")
_CHART_TABLE_NAME_PATTERN = re.compile(r"^chart_data(?:_[A-Za-z0-9_]+)?$")

SUFFIX_LEGACY = "legacy"
SUFFIX_GLOBAL = "global"


# ============================================================================
# SQL IDENTIFIER QUOTING
# ============================================================================
def quote_ident(ident: str) -> str:
    """Quote a SQLite identifier for safe interpolation into SQL."""
    return '"' + ident.replace('"', '""') + '"'


# ============================================================================
# TABLE TYPE DETECTION
# ============================================================================
def is_chart_table(table_name: str) -> bool:
    """Return True if table_name matches chart_data or chart_data_<suffix>."""
    return (
        table_name == LEGACY_CHART_TABLE
        or table_name == GLOBAL_CHART_TABLE
        or table_name.startswith(CHART_TABLE_PREFIX)
    )


def is_enriched_table(table_name: str) -> bool:
    """Return True if table_name matches enriched_songs_<suffix>."""
    return bool(ENRICHED_TABLE_PATTERN.match(table_name))


# ============================================================================
# PROCESSING ORDER
# ============================================================================
def chart_table_sort_key(table_name: str) -> tuple:
    """
    Build the processing-order sort key for a chart table.

    Order:
        0 = chart_data_global (global first)
        1 = chart_data (legacy second)
        2 = chart_data_<country> (countries last, alphabetical)
    """
    if table_name == GLOBAL_CHART_TABLE:
        return (0, table_name)
    if table_name == LEGACY_CHART_TABLE:
        return (1, table_name)
    return (2, table_name)


def get_chart_tables(cursor) -> list:
    """
    Discover all chart tables using an open SQLite cursor.

    Returns a sorted list: global, legacy, then countries alphabetically.
    """
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    table_names = [row[0] for row in cursor.fetchall()]
    chart_tables = [
        validate_chart_table_name(name)
        for name in table_names
        if is_chart_table(name)
    ]
    return sorted(chart_tables, key=chart_table_sort_key)


# ============================================================================
# TABLE NAME MAPPING
# ============================================================================
def chart_table_to_suffix(chart_table: str) -> str:
    """
    Convert a chart table name to its enriched table suffix.

    Examples:
        'chart_data'          -> 'legacy'
        'chart_data_global'   -> 'global'
        'chart_data_us'       -> 'us'
        'chart_data_br'       -> 'br'
    """
    if chart_table == LEGACY_CHART_TABLE:
        return SUFFIX_LEGACY
    if chart_table == GLOBAL_CHART_TABLE:
        return SUFFIX_GLOBAL
    if chart_table.startswith(CHART_TABLE_PREFIX):
        return chart_table[len(CHART_TABLE_PREFIX):]
    # Defensive fallback for invalid input; validate before relying on it.
    return chart_table


def suffix_to_enriched_table(suffix: str) -> str:
    """Convert a suffix to its full enriched table name."""
    return f"{ENRICHED_TABLE_PREFIX}{suffix}"


def chart_table_to_enriched_table(chart_table: str) -> str:
    """Map chart_data_X directly to enriched_songs_X."""
    return suffix_to_enriched_table(chart_table_to_suffix(chart_table))


def enriched_table_to_suffix(enriched_table: str) -> str:
    """Extract the suffix from an enriched table name."""
    if not is_enriched_table(enriched_table):
        raise ValueError(f"Not an enriched table: {enriched_table}")
    return enriched_table[len(ENRICHED_TABLE_PREFIX):]


# ============================================================================
# TABLE NAME VALIDATION
# ============================================================================
def validate_chart_table_name(name: str) -> str:
    """Validate a chart table name and return it; raise ValueError otherwise."""
    if not isinstance(name, str) or not _CHART_TABLE_NAME_PATTERN.fullmatch(name):
        raise ValueError(f"invalid chart table name: {name!r}")
    return name
