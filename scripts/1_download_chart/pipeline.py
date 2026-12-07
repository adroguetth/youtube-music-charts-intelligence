"""
Multi-Country Download Pipeline
============================================================================
Orchestrates dependency checks, per-country downloads, validation, SQLite
persistence, retention cleanup and the final inventory summary.

Features
--------
- Per-country download attempts delegated to ``country_download``.
- Per-country idempotency: complete countries are skipped, missing ones run.
- Country isolation: one failure never overwrites another country's table.
- Circuit breaker after consecutive challenges or failures to protect the IP.
- Random delay between countries to avoid a burst of automated sessions.
- Explicit synthetic fallback gate per country.

Dependencies
------------
- Internal: config, country_download, core.browser, fallbacks.synthetic,
  models.enums, persistence.*, utils.*.
- External: os, random, time, pathlib, typing (stdlib).
- Downstream: __main__.

Requirements
------------
- Python 3.10+
- Playwright with Chromium or Chrome installed.
- A local display for headed Chrome.

Notes
-----
- The database is prepared once, before the first successful write, so a run
  with no usable data does not create empty weekly databases.
- Direct HTTP is skipped after a browser challenge; retrying with a different
  TLS fingerprint usually worsens the IP reputation.
- Exit code ``21`` is returned only when no country could be stored and at
  least one challenge was detected.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import os
import random
import time
from pathlib import Path
from typing import List

from .config import (
    BACKUP_RETENTION_DAYS,
    DATABASE_DIR,
    DATABASE_RETENTION_WEEKS,
    IS_GITHUB_ACTIONS,
    get_week_identifier,
    parse_country_selection,
    proxy_candidates,
)
from .country_download import download_country, resolve_csv
from .idempotency import pending_countries
from .core.browser import ensure_playwright_available
from .models.enums import ExitCode
from .persistence.backup import cleanup_old_backups, cleanup_old_databases
from .core.sqlite import (
    ensure_week_database,
    list_available_databases,
    update_sqlite_database,
)
from .utils.logging_setup import get_logger

log = get_logger()


# ============================================================================
# CONSTANTS
# ============================================================================
COUNTRY_DELAY_RANGE = (6.0, 15.0)
MAX_CONSECUTIVE_CHALLENGES = 2
MAX_CONSECUTIVE_FAILURES = 3


# ============================================================================
# PIPELINE
# ============================================================================
def run_pipeline(args) -> int:
    """Execute the pipeline for every selected country.

    Parameters
    ----------
    args : argparse.Namespace
        Parsed CLI arguments.

    Returns
    -------
    int
        Process exit code (``0`` on a successful real write).

    Notes
    -----
    Download attempts rotate through ``proxy_candidates()`` and stop on the
    first CSV that passes ``MIN_ROWS_PRIMARY``. ``ChallengeDetected`` triggers
    the next attempt. A circuit breaker stops the run after repeated failures
    so the host does not keep hammering a challenged IP.
    """
    if IS_GITHUB_ACTIONS:
        log.error("This build runs on local hosts only, not on CI runners")
        return ExitCode.NO_DATA

    if args.terminal:
        log.info(
            "Terminal mode: non-interactive, DISPLAY=%s",
            os.environ.get("DISPLAY", "(none)"),
        )
    else:
        log.info(
            "Local mode: persistent_profile=%s timezone=%s DISPLAY=%s",
            not args.no_profile,
            os.environ.get("TZ", "(system)"),
            os.environ.get("DISPLAY", "(none)"),
        )

    week_id = args.week or get_week_identifier()
    countries = parse_country_selection(args.country)
    db_path = DATABASE_DIR / f"youtube_charts_{week_id}.db"

    pending = pending_countries(args, countries, db_path, week_id)
    if not pending:
        log.info(
            "Week %s already holds every requested country; nothing to do",
            week_id,
        )
        return ExitCode.IDEMPOTENT_SKIP

    log.info("Target week: %s", week_id)
    log.info("Countries selected: %s", ", ".join(countries))
    log.info("Countries to download: %s", ", ".join(pending))

    print("\n0. CHECKING DEPENDENCIES...")
    playwright_ready = False
    if not args.no_browser:
        playwright_ready = ensure_playwright_available()
        if not playwright_ready:
            log.warning("Playwright unavailable; falling back to direct HTTP")
    else:
        log.info("--no-browser: skipping Playwright")

    show_browser = not args.headless
    if playwright_ready:
        if args.headless:
            log.warning(
                "Explicit --headless: Google challenges headless sessions; "
                "run without it if the download fails"
            )
        elif args.terminal:
            log.info(
                "Terminal mode with DISPLAY=%s: headed window",
                os.environ.get("DISPLAY", "(none)"),
            )
        else:
            log.info("Headed mode: headless sessions are challenged more often")

    proxies = proxy_candidates() if playwright_ready else [None]
    if playwright_ready:
        if len(proxies) > 1:
            log.info("Proxy rotation enabled with %d endpoints", len(proxies))
        elif proxies[0]:
            log.info("Using proxy %s", proxies[0]["server"])

    print("\n1. DOWNLOADING YOUTUBE CHARTS...")
    completed: List[str] = []
    failed: List[str] = []
    any_challenged = False
    challenge_count = 0
    used_synthetic = False
    database_ready = False
    consecutive_challenges = 0
    consecutive_failures = 0

    for index, country in enumerate(pending):
        if index > 0:
            delay = random.uniform(*COUNTRY_DELAY_RANGE)
            log.info("Waiting %.1fs before the next country", delay)
            time.sleep(delay)

        print(f"\n--- {country.upper()} ---")
        csv_path, challenged = download_country(
            args=args,
            country=country,
            playwright_ready=playwright_ready,
            show_browser=show_browser,
            proxies=proxies,
        )
        any_challenged = any_challenged or challenged
        if challenged:
            challenge_count += 1

        csv_path, is_synthetic = resolve_csv(
            args=args,
            country=country,
            week_id=week_id,
            csv_path=csv_path,
        )
        if csv_path is None:
            failed.append(country)
            consecutive_failures += 1
            consecutive_challenges = (
                consecutive_challenges + 1 if challenged else 0
            )
            if consecutive_challenges >= MAX_CONSECUTIVE_CHALLENGES:
                remaining = pending[index + 1 :]
                if remaining:
                    failed.extend(remaining)
                    log.error(
                        "Circuit breaker: %d consecutive challenges; skipping %s",
                        consecutive_challenges,
                        ", ".join(remaining),
                    )
                break
            if consecutive_failures >= MAX_CONSECUTIVE_FAILURES:
                remaining = pending[index + 1 :]
                if remaining:
                    failed.extend(remaining)
                    log.error(
                        "Circuit breaker: %d consecutive failures; skipping %s",
                        consecutive_failures,
                        ", ".join(remaining),
                    )
                break
            continue

        consecutive_failures = 0
        consecutive_challenges = 0
        used_synthetic = used_synthetic or is_synthetic

        if not database_ready:
            prepared = ensure_week_database(week_id, countries)
            if prepared is None:
                log.error("Database could not be prepared; stopping the run")
                return ExitCode.GENERIC_ERROR
            database_ready = True

        print(f"\n3. WRITING {country.upper()} TO SQLITE...")
        db_result = update_sqlite_database(
            Path(csv_path),
            week_id,
            is_synthetic=is_synthetic,
            country=country,
            backup=False,
        )
        if not db_result:
            log.error("Database update failed for %s", country)
            failed.append(country)
            continue
        completed.append(country)

    print("\n4. CLEANING OLD FILES...")
    cleanup_old_backups(BACKUP_RETENTION_DAYS)
    cleanup_old_databases(DATABASE_RETENTION_WEEKS)

    print("\n5. SUMMARY:")
    list_available_databases()

    print("\n" + "=" * 70)
    if used_synthetic:
        print("WARNING: SYNTHETIC ROWS WERE WRITTEN (is_synthetic=1)")
    else:
        print("COMPLETED - REAL DATA")
    print(f"Stored countries: {', '.join(completed) if completed else '(none)'}")
    if failed:
        print(f"Failed countries: {', '.join(failed)}")
    log.info(
        "Run summary: stored=%d failed=%d challenges=%d",
        len(completed),
        len(failed),
        challenge_count,
    )
    print("=" * 70)

    if failed:
        if not completed and any_challenged:
            log.error("Every requested country was blocked by a challenge")
            return ExitCode.CAPTCHA_BLOCKED
        log.error("Run finished with missing countries: %s", ", ".join(failed))
        return ExitCode.NO_DATA
    return ExitCode.OK
