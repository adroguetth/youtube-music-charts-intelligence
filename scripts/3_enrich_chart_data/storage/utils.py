"""
Storage Utils - Repository-Level Helpers
============================================================================
Provides sorting and row-shaping helpers used by storage repositories.

Features
--------
- Numeric rank sort key tolerating NULL and non-numeric values.
- Re-export of shared SQL and YouTube URL helpers from `utils` package.
- Input chart to output schema column mapping.

Dependencies
------------
- Internal: `utils`, `storage.schema`.
- External: None (stdlib only via `utils`).
- Downstream: `storage.input_repository`, `pipeline.phases.enrich`.

Requirements
------------
- Python 3.10+

Notes
-----
- `rank_sort_key` places invalid ranks after valid ones so malformed rows do
  not disrupt chart ordering.
- `map_input_to_output_columns` imports schema lazily to avoid import cycles;
  missing optional source columns map to `None`.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from ..utils import extract_video_id, quote_identifier


# ============================================================================
# RANK SORTING
# ============================================================================
def rank_sort_key(song: dict) -> tuple:
    """
    Return a numeric sort key for Rank that tolerates NULL and non-numeric values.

    Returns (0, rank) for valid numeric ranks and (1, 0) for invalid values,
    sorting valid ranks first and invalid/NULL entries last.
    """
    rank = song.get("Rank")
    if isinstance(rank, bool):
        return (1, 0)
    if isinstance(rank, (int, float)):
        return (0, rank)
    try:
        return (0, int(rank))
    except (TypeError, ValueError):
        return (1, 0)


# ============================================================================
# COLUMN MAPPING
# ============================================================================
def map_input_to_output_columns(row: dict) -> dict:
    """
    Map input chart column names to output schema names.

    Uses `INPUT_TO_OUTPUT_COLUMN_MAP` from `storage.schema`. Optional input
    columns absent from the source row are mapped to `None` so the output
    insert always receives the complete mapped column set.
    """
    from .schema import INPUT_TO_OUTPUT_COLUMN_MAP

    return {
        output_col: row.get(input_col)
        for input_col, output_col in INPUT_TO_OUTPUT_COLUMN_MAP.items()
    }


# ============================================================================
# PUBLIC API
# ============================================================================
__all__ = [
    "quote_identifier",
    "extract_video_id",
    "rank_sort_key",
    "map_input_to_output_columns",
]
