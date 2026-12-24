"""
Phase 7 - Summarize Enrichment Results
============================================================================
Prints aggregate statistics across all enriched output tables.

Features
--------
- Logs total songs, country/genre diversity, error, and catalog-match counts.
- Reports per-table row counts for the multi-table output layout.
- Marks successful pipeline completion in console output.

Dependencies
------------
- Internal: `config`, `storage.output_repository`.
- External: `pathlib` (stdlib).
- Downstream: `pipeline.orchestrator`.

Requirements
------------
- Python 3.10+

Notes
-----
- Statistics are read from the reopened output database after Phase 6 commits.
- Percentage formatting guards against an empty output when computing ratios.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from pathlib import Path

from ...config import logger
from ...storage.output_repository import OutputRepository


# ============================================================================
# SUMMARY REPORTING
# ============================================================================
def print_summary(output_repo: OutputRepository, output_db_path: Path, allowed_tables=None):
    """Print final pipeline summary statistics for current-run enriched tables."""
    logger.info("\n7. 📊 FINAL SUMMARY:")

    stats = output_repo.get_summary_stats(allowed_tables=allowed_tables)
    total = stats["total"]

    def _pct(count: int) -> str:
        return f"{(count / total * 100) if total else 0.0:.1f}%"

    logger.info(f"   💾 Output database: {output_db_path}")
    logger.info(f"      📊 Total songs:              {total}")
    logger.info(
        f"      🌐 Multi-country collabs:    {stats['multi_country']} "
        f"({_pct(stats['multi_country'])})"
    )
    logger.info(f"      🗺️  Distinct countries:       {stats['unique_countries']}")
    logger.info(f"      🎵 Distinct genres:           {stats['unique_genres']}")
    logger.info(
        f"      ❓ Songs with unknown country: {stats['unknown_count']} "
        f"({_pct(stats['unknown_count'])})"
    )
    logger.info(
        f"      ⚠️  Songs with metadata errors: {stats['error_count']} "
        f"({_pct(stats['error_count'])})"
    )
    logger.info(
        f"      🆔 Songs with catalog ID:      {stats['songs_with_id']} "
        f"({_pct(stats['songs_with_id'])})"
    )

    logger.info("      📋 Per-table breakdown:")
    for table, count in stats["per_table"].items():
        logger.info(f"         {table}: {count} songs")

    logger.info("\n" + "=" * 70)
    logger.info("✅ ENRICHMENT PIPELINE COMPLETED SUCCESSFULLY")
    logger.info("=" * 70)
