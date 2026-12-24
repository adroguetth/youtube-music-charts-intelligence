"""
Pipeline Orchestrator - End-to-End Chart Enrichment Coordination
============================================================================
Coordinates all enrichment phases without embedding domain logic.

Features
--------
- Sequentially executes database discovery, catalog load, dependency check,
  chart load, output preparation, enrichment, and summary phases.
- Exposes `run_pipeline()` for non-interactive execution and `main()` for CLI
  runs with an interactive API-key warning.
- Returns shell-friendly exit codes (0 success, 1 failure).

Dependencies
------------
- Internal: `config`, `metadata`, `pipeline.phases`, `pipeline.runtime`,
  `storage.output_repository`.
- External: `pathlib`, `datetime`, `sys` (stdlib).
- Downstream: `__main__`, `pipeline.__init__`.

Requirements
------------
- Python 3.10+

Notes
-----
- The interactive prompt is skipped automatically in GitHub Actions and on
  non-interactive stdin (`EOFError` also continues automatically).
- Phase 7 reopens the output database for read-only summary statistics after
  the enrichment repository commits and closes its connection.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sys
from datetime import datetime

from ..config import logger, IN_GITHUB_ACTIONS, YOUTUBE_API_KEY
from ..metadata import fetch_video_metadata  # noqa: F401 (ensure metadata loads)

from .phases import (
    discover,
    load_catalog,
    load_charts,
    prepare_output,
    enrich,
    summarize,
)
from .runtime import ensure_ytdlp


# ============================================================================
# PIPELINE EXECUTION
# ============================================================================
def run_pipeline() -> int:
    """
    Execute the full chart enrichment pipeline.

    Returns
    -------
    int
        Exit code: 0 on success, 1 on a critical discovery error.
    """
    logger.info("\n" + "=" * 70)
    logger.info("🎵 CHART ENRICHMENT PIPELINE (API → yt-dlp → Selenium)")
    logger.info("   METADATA EXTRACTION + CATALOG INTEGRATION")
    logger.info(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("=" * 70)

    # ========================================================================
    # PHASE 1: DISCOVER LATEST CHART DATABASE
    # ========================================================================
    logger.info("\n1. 📂 LOCATING LATEST CHART DATABASE...")
    try:
        chart_db_path = discover.find_latest_chart_db()
    except Exception as e:
        logger.error(f"   ❌ {e}")
        return 1

    # ========================================================================
    # PHASE 2: LOAD SONG CATALOG
    # ========================================================================
    catalog_lookup = load_catalog.load_song_catalog()

    # ========================================================================
    # PHASE 3: VERIFY RUNTIME DEPENDENCIES
    # ========================================================================
    logger.info("\n3. 🔧 CHECKING DEPENDENCIES...")
    ensure_ytdlp()

    # ========================================================================
    # PHASE 4: LOAD CHART SONGS
    # ========================================================================
    songs_by_table = load_charts.load_chart_songs(chart_db_path)

    # ========================================================================
    # PHASE 5: PREPARE OUTPUT DATABASE
    # ========================================================================
    chart_tables = list(songs_by_table.keys())
    output_repo, output_db_path, table_mapping = prepare_output.prepare_output_database(
        chart_db_path, chart_tables
    )

    # ========================================================================
    # PHASE 6: ENRICH SONGS
    # ========================================================================
    try:
        enrich.enrich_songs(songs_by_table, catalog_lookup, output_repo, table_mapping)

        # Commit and atomically publish before reopening for summary stats.
        output_repo.close()
        output_repo = None
    except Exception as exc:
        logger.error(f"   ❌ Enrichment failed; previous output preserved: {exc}")
        return 1
    finally:
        if output_repo is not None:
            output_repo.abort()

    # ========================================================================
    # PHASE 7: PRINT SUMMARY STATISTICS
    # ========================================================================
    from ..storage.output_repository import OutputRepository
    stats_repo = OutputRepository()
    try:
        stats_repo.open_existing(chart_db_path.stem)
        summarize.print_summary(
            stats_repo, output_db_path, allowed_tables=set(table_mapping.values())
        )
    finally:
        stats_repo.close()

    return 0


# ============================================================================
# CLI ENTRY POINT
# ============================================================================
def main() -> int:
    """
    Run the pipeline with an interactive warning when no API key is configured.

    The prompt is limited to local runs; CI skips it entirely.
    """
    if not IN_GITHUB_ACTIONS and not YOUTUBE_API_KEY:
        logger.warning("\n⚠️  YOUTUBE_API_KEY environment variable is not set.")
        logger.warning("   Metadata will be fetched via yt-dlp and Selenium (slower).")
        stdin = sys.stdin
        interactive = bool(
            stdin is not None
            and hasattr(stdin, "isatty")
            and stdin.isatty()
        )
        if not interactive:
            logger.warning("   Non-interactive input detected; continuing automatically.")
        else:
            try:
                answer = input("Continue anyway? (y/n): ").strip().lower()
            except EOFError:
                logger.warning("   No input received; continuing automatically.")
                answer = "y"
            if answer not in ["y", "yes"]:
                logger.info("Process cancelled.")
                return 0

    return run_pipeline()
