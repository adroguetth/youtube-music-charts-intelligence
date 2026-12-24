"""
Storage Package - SQLite Repository Layer
============================================================================
Exposes schema definitions, table naming rules, and database repositories.

Features
--------
- Re-exports DDL builders and schema constants.
- Re-exports chart/enriched table naming utilities.
- Re-exports input, catalog, and output repository classes.

Dependencies
------------
- Internal: `config`, `storage.schema`, `storage.naming`, and repository modules.
- External: `sqlite3`, `pathlib`, `typing` (stdlib).
- Downstream: pipeline phases and any caller reading or writing chart databases.

Requirements
------------
- Python 3.10+

Notes
-----
- Repositories own SQLite connections; callers should use context managers
  where available to guarantee cleanup.
- Table naming conventions are centralized in `storage.naming`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

# ============================================================================
# SCHEMA EXPORTS
# ============================================================================
from .schema import (
    CHART_REQUIRED_COLUMNS,
    CATALOG_TABLE,
    CATALOG_LOOKUP_KEY,
    CATALOG_LOOKUP_VALUE,
    ENRICHED_INSERT_COLUMNS,
    INPUT_TO_OUTPUT_COLUMN_MAP,
    build_create_table_sql,
    build_create_indexes_sql,
    build_drop_table_sql,
)

# ============================================================================
# NAMING EXPORTS
# ============================================================================
from .naming import (
    CHART_TABLE_PREFIX,
    LEGACY_CHART_TABLE,
    GLOBAL_CHART_TABLE,
    ENRICHED_TABLE_PREFIX,
    is_chart_table,
    is_enriched_table,
    chart_table_sort_key,
    get_chart_tables,
    chart_table_to_suffix,
    suffix_to_enriched_table,
    chart_table_to_enriched_table,
    enriched_table_to_suffix,
    validate_chart_table_name,
)

# ============================================================================
# REPOSITORY EXPORTS
# ============================================================================
from .input_repository import ChartInputRepository
from .catalog_repository import CatalogRepository
from .output_repository import OutputRepository

# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    # Schema
    "CHART_REQUIRED_COLUMNS",
    "CATALOG_TABLE",
    "CATALOG_LOOKUP_KEY",
    "CATALOG_LOOKUP_VALUE",
    "ENRICHED_INSERT_COLUMNS",
    "INPUT_TO_OUTPUT_COLUMN_MAP",
    "build_create_table_sql",
    "build_create_indexes_sql",
    "build_drop_table_sql",
    # Naming
    "CHART_TABLE_PREFIX",
    "LEGACY_CHART_TABLE",
    "GLOBAL_CHART_TABLE",
    "ENRICHED_TABLE_PREFIX",
    "is_chart_table",
    "is_enriched_table",
    "chart_table_sort_key",
    "get_chart_tables",
    "chart_table_to_suffix",
    "suffix_to_enriched_table",
    "chart_table_to_enriched_table",
    "enriched_table_to_suffix",
    "validate_chart_table_name",
    # Repositories
    "ChartInputRepository",
    "CatalogRepository",
    "OutputRepository",
]
