"""
Extraction Debug Artifacts
============================================================================
Persists screenshot, HTML and shadow text when extraction fails, so a failed
cron run leaves enough evidence to diagnose the site without a manual
reproduction.

Features
--------
- Timestamped screenshot, HTML and text files under ``logs/debug``.
- Shadow-DOM-aware text capture.
- Best-effort operation: a failing artifact never aborts the run.

Dependencies
------------
- Internal: config (DEBUG_DIR), extraction.dom (shadow text).
- External: datetime, logging (stdlib); Playwright page object.
- Downstream: download.playwright, extraction.dom.

Requirements
------------
- Python 3.10+
- Write access to the configured logs directory.

Notes
-----
- Artifacts are written only on failure, never on the happy path.
- The multi-country phase tags each artifact with the current URL, so country
  failures can be identified from the file name and body header.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import logging
from datetime import datetime

from ...config import DEBUG_DIR
from .dom import page_text_with_shadow

log = logging.getLogger("youtube_charts")


async def save_debug_artifacts(page, url: str, tag: str = "fail") -> None:
    """Persist screenshot, HTML and text when extraction returns nothing.

    Kept in the run itself so a failed cron execution leaves evidence without
    requiring a manual reproduction.
    """
    try:
        DEBUG_DIR.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        try:
            await page.screenshot(
                path=str(DEBUG_DIR / f"debug_{tag}_{stamp}.png"),
                full_page=False,
                timeout=15000,
            )
            log.info("Debug screenshot: logs/debug/debug_%s_%s.png", tag, stamp)
        except Exception as exc:
            log.info("Debug screenshot failed: %s", exc)

        try:
            html = await page.content()
            (DEBUG_DIR / f"debug_{tag}_{stamp}.html").write_text(html, encoding="utf-8")
            log.info("Debug HTML: %d bytes", len(html))
        except Exception as exc:
            log.info("Debug HTML failed: %s", exc)

        try:
            text = await page_text_with_shadow(page)
            title = await page.evaluate("() => document.title")
            body = (
                f"URL: {url}\nTitle: {title}\nFinal URL: {page.url}\n"
                f"Body len: {len(text)}\n\n--- BODY ---\n{text[:8000]}"
            )
            (DEBUG_DIR / f"debug_{tag}_{stamp}.txt").write_text(body, encoding="utf-8")
            log.info("Debug text: %d chars", len(text))
            log.info("Debug body snippet[:800]: %s", text[:800].replace("\n", " | "))
        except Exception as exc:
            log.info("Debug text failed: %s", exc)
    except Exception as exc:
        log.info("Debug artifact collection failed: %s", exc)
