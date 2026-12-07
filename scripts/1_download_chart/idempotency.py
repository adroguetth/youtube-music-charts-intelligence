"""
Per-Country Idempotency Guard
============================================================================
Decides which selected countries still need a download for the target week.

Features
--------
- Skips countries that already hold enough real rows.
- Ignores synthetic placeholders when measuring completeness.
- Honours the explicit ``--force`` override.
- Treats an unreadable database as incomplete instead of aborting the run.

Dependencies
------------
- Internal: config, persistence.sqlite_handler, utils.logging_setup.
- External: pathlib, typing (stdlib).
- Downstream: pipeline.

Requirements
------------
- Python 3.10+

Notes
-----
- The guard is intentionally per country: one missing country never forces a
  re-scrape of the countries that are already complete.
- A failure while reading the database is logged and treated as zero rows, so a
  corrupt database does not silently block a retry.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

from pathlib import Path
from typing import List

from .config import MIN_ROWS_IDEMPOTENCY
from .core.sqlite import count_real_rows
from .utils.logging_setup import get_logger

log = get_logger()


# ============================================================================
# IDEMPOTENCY
# ============================================================================
def pending_countries(
    args, countries: List[str], db_path: Path, week_id: str
) -> List[str]:
    """Return the countries that still need a download for this week."""
    if args.force or not db_path.exists():
        return list(countries)

    pending: List[str] = []
    for country in countries:
        try:
            existing = count_real_rows(db_path, week_id, country)
        except Exception as exc:
            log.info(
                "Idempotency check failed for %s (ignored): %s", country, exc
            )
            existing = 0
        if existing >= MIN_ROWS_IDEMPOTENCY:
            log.info(
                "Country %s already holds %d real rows for %s; skipping "
                "(use --force to re-scrape)",
                country,
                existing,
                week_id,
            )
        else:
            pending.append(country)
    return pending

