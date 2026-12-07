"""
Playwright Download Orchestration
============================================================================
Runs every browser extraction strategy against the candidate chart URLs until
one produces a complete enough result to persist. Strategy order per URL:
official download button, ``youtubei/v1/browse``, DOM + shadow DOM, embedded
JSON, ``body.innerText`` heuristic and captured network payloads.

Features
--------
- Warm-up, humanized consent/scroll/click and automatic challenge recovery.
- Debug artifacts preserved whenever extraction fails.
- Destination CSV replaced only after a strategy validates enough rows.

Dependencies
------------
- Internal: config, persistence.csv_handler, browser, captcha,
  extraction, browser.page_prep.
- External: importlib.util, logging, pathlib, typing (stdlib); Playwright.
- Downstream: download, country_download.

Requirements
------------
- Python 3.10+
- Playwright with Chromium or Chrome installed.
- A local display for headed Chrome.

Notes
-----
- ``ChallengeDetected`` is propagated, never swallowed, so the caller can
  rotate egress and retry.
- The multi-country phase calls this module once per country and writes each
  result to a country-specific CSV.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import importlib.util
import logging
from pathlib import Path
from typing import Any, Dict, List, Optional

from ...config import (
    IS_GITHUB_ACTIONS,
    LATEST_CSV,
    MIN_ROWS_PRIMARY,
    MIN_ROWS_SECONDARY,
    ensure_directories,
    get_chart_urls,
)
from ...persistence.csv_handler import save_rows_to_csv
from ..browser import browser_session
from ..captcha import (
    ChallengeDetected,
    attempt_challenge_escape,
    detect_captcha,
    wait_for_chart,
)
from ..extraction import (
    extract_rows_from_yt_json,
    extract_via_dom,
    extract_via_inner_text,
    parse_next_data,
    parse_yt_initial_data,
    save_debug_artifacts,
    try_youtubei_browse,
)
from ..browser.page_prep import (
    accept_consent,
    capture_network,
    human_pause,
    log_network_capture,
    log_page_structure,
    log_shadow_diagnostics,
    scroll_page,
    try_download_button,
    warm_up,
)

log = logging.getLogger("youtube_charts")


# ============================================================================
# CONSTANTS
# ============================================================================
CHART_RENDER_TIMEOUT = 25.0


# ============================================================================
# PUBLIC API
# ============================================================================
async def download_youtube_charts(
    chart: str = "TopSongs",
    country: str = "global",
    show_browser: bool = False,
    use_chrome: bool = False,
    keep_profile: bool = True,
    proxy: Optional[Dict[str, str]] = None,
    output_csv: Optional[Path] = None,
) -> Optional[Path]:
    """Run every extraction strategy against the candidate chart URLs.

    Parameters
    ----------
    chart : str, optional
        Chart identifier, by default ``"TopSongs"``.
    country : str, optional
        Country code, by default ``"global"``.
    show_browser : bool, optional
        Request a headed browser, by default ``False``.
    use_chrome : bool, optional
        Use installed Google Chrome instead of bundled Chromium.
    keep_profile : bool, optional
        Reuse ``.browser-profile`` instead of an ephemeral context.
    proxy : dict or None, optional
        Playwright proxy settings for this attempt.
    output_csv : Path or None, optional
        Destination CSV, by default ``latest_chart.csv``.

    Returns
    -------
    Path or None
        Path to the destination CSV when a strategy succeeded, else ``None``.

    Raises
    ------
    ChallengeDetected
        When the automatic recovery ladder cannot clear the challenge.

    Notes
    -----
    A detected challenge is never handed to a human: the recovery ladder reloads
    the document and, if needed, bounces through the site root. When it still
    fails, ``ChallengeDetected`` lets the caller rotate egress and retry. The
    same routine is used for every country in the multi-country pipeline.
    """
    if IS_GITHUB_ACTIONS:
        log.error("This build runs on local hosts only, not on GitHub Actions")
        return None

    if importlib.util.find_spec("playwright") is None:
        log.error("Playwright is not installed")
        return None

    destination = Path(output_csv) if output_csv else LATEST_CSV
    log.info("Downloading YouTube Charts %s / %s with Playwright", chart, country)
    ensure_directories()

    async with browser_session(
        show_browser, use_chrome, keep_profile, proxy
    ) as (_, page):
        captured_json, captured_urls = capture_network(page)
        await warm_up(page)

        for url in get_chart_urls(chart, country):
            log.info("Navigating to %s", url)
            try:
                try:
                    await page.goto(url, wait_until="domcontentloaded", timeout=90_000)
                except Exception as exc:
                    log.info("goto domcontentloaded failed, continuing: %s", exc)
                await human_pause(page, 1800, 3500)

                if not await wait_for_chart(page, timeout_s=CHART_RENDER_TIMEOUT):
                    if await detect_captcha(page):
                        if not await attempt_challenge_escape(page, url):
                            raise ChallengeDetected(url)
                    else:
                        log.warning(
                            "Chart did not render and no challenge was detected; "
                            "running the extractors anyway"
                        )

                try:
                    await page.wait_for_load_state("networkidle", timeout=15000)
                except Exception:
                    pass
                await human_pause(page, 900, 1800)

                await log_page_structure(page)
                await log_shadow_diagnostics(page)
                await accept_consent(page)
                await scroll_page(page)

                # 1) Official download button.
                try:
                    downloaded = await try_download_button(page, destination)
                    if downloaded is not None:
                        try:
                            with open(
                                downloaded, "r", encoding="utf-8", errors="ignore"
                            ) as handle:
                                lines = handle.readlines()
                            if len(lines) >= MIN_ROWS_PRIMARY + 1:
                                log.info(
                                    "CSV from download button: %d lines - using it",
                                    len(lines),
                                )
                                downloaded.replace(destination)
                                return destination
                            log.warning(
                                "CSV from download button incomplete: %d lines; "
                                "falling back to extractors",
                                len(lines),
                            )
                            downloaded.unlink(missing_ok=True)
                        except Exception:
                            pass
                except Exception as exc:
                    log.info("Download button failed on %s: %s", url, exc)

                # 2) Internal youtubei endpoint.
                try:
                    youtubei_rows = await try_youtubei_browse(page, chart, country)
                    if len(youtubei_rows) >= MIN_ROWS_SECONDARY:
                        log.info(
                            "youtubei extraction on %s: %d rows - using it",
                            url,
                            len(youtubei_rows),
                        )
                        return save_rows_to_csv(youtubei_rows, destination)
                except Exception as exc:
                    log.warning("youtubei failed on %s: %s", url, exc)

                # 3) DOM and shadow DOM.
                rows = await extract_via_dom(page)
                log.info("DOM extraction on %s: %d rows", url, len(rows))

                # 3b) Embedded JSON islands.
                if len(rows) < MIN_ROWS_PRIMARY:
                    try:
                        html = await page.content()
                        next_rows = parse_next_data(html)
                        log.info(
                            "__NEXT_DATA__ extraction on %s: %d rows",
                            url,
                            len(next_rows),
                        )
                        if len(next_rows) >= MIN_ROWS_PRIMARY:
                            rows = next_rows
                        else:
                            yt_rows = parse_yt_initial_data(html)
                            log.info(
                                "ytInitialData extraction on %s: %d rows",
                                url,
                                len(yt_rows),
                            )
                            if len(yt_rows) > len(rows):
                                rows = yt_rows
                    except Exception as exc:
                        log.info("Embedded JSON parsing failed: %s", exc)

                # 3c) Flat text fallback. Its rows are frequently shifted; the
                # reassembler repairs them, but the download button is better.
                if len(rows) < MIN_ROWS_SECONDARY:
                    try:
                        text_rows = await extract_via_inner_text(page)
                        log.info(
                            "innerText extraction on %s: %d rows", url, len(text_rows)
                        )
                        if len(text_rows) > len(rows):
                            rows = text_rows
                    except Exception as exc:
                        log.info("innerText extraction failed: %s", exc)

                # 3d) Preserve evidence before moving on.
                if len(rows) < MIN_ROWS_SECONDARY:
                    await save_debug_artifacts(page, url, tag="zero_rows")

                log_network_capture(captured_urls, url)

                if len(rows) >= MIN_ROWS_PRIMARY:
                    return save_rows_to_csv(rows, destination)

                # 4) Captured network payloads.
                network_rows: List[Dict[str, Any]] = []
                seen_videos: set = set()
                for payload in captured_json:
                    network_rows.extend(
                        extract_rows_from_yt_json(payload, seen_videos)
                    )
                log.info("Network extraction: %d rows", len(network_rows))
                if len(network_rows) >= MIN_ROWS_PRIMARY:
                    return save_rows_to_csv(network_rows, destination)

                log.warning(
                    "No usable chart extracted from %s; trying next URL", url
                )
            except ChallengeDetected:
                raise
            except Exception as exc:
                log.warning("Error on %s: %s", url, exc)
                continue

        log.error("Could not download the chart from any candidate URL")
        return None
