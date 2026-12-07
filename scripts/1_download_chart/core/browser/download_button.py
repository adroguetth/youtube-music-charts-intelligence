"""
Official Download Button Strategy
============================================================================
Clicks the site's CSV export control when the current layout exposes one.

Features
--------
- Resolves candidates by accessible role first, then by attribute.
- Humanized click with a scroll-into-view fallback.
- Writes the export to a temporary sibling for caller validation.
- Best-effort operation: a missing button returns ``None``.

Dependencies
------------
- Internal: core.human.
- External: logging, re, pathlib, typing (stdlib); Playwright page object.
- Downstream: browser.page_prep, download.playwright.

Requirements
------------
- Python 3.10+
- A Playwright page object.

Notes
-----
- The caller promotes the temporary file over the previous CSV only after the
  row count is validated, so a truncated export cannot destroy good data.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import logging
import re
from pathlib import Path
from typing import Optional

from .human import human_move_and_click

log = logging.getLogger("youtube_charts")


# ============================================================================
# CONSTANTS
# ============================================================================
DOWNLOAD_BUTTON_PATTERNS = (r"download", r"export", r"csv")

DOWNLOAD_BUTTON_SELECTORS = (
    'button[aria-label*="download" i]',
    'a[aria-label*="download" i]',
    '[aria-label*="Download" i]',
    'button[title*="download" i]',
    'a[download]',
)


async def try_download_button(page, filename: Path) -> Optional[Path]:
    """Click the official download control, if the page exposes one.

    Candidates are resolved by accessible role first, then by attribute, so a
    tag or icon change does not break the strategy. The export is written to a
    temporary sibling and returned; the caller validates its row count before
    promoting it over the previous CSV.
    """
    candidates = []
    for pattern in DOWNLOAD_BUTTON_PATTERNS:
        try:
            locator = page.get_by_role("button", name=re.compile(pattern, re.I))
            if await locator.count() > 0:
                candidates.append(locator.first)
        except Exception:
            pass
    for selector in DOWNLOAD_BUTTON_SELECTORS:
        try:
            locator = page.locator(selector)
            if await locator.count() > 0:
                candidates.append(locator.first)
        except Exception:
            pass

    # Save beside the destination and let the caller promote it only after the
    # row count is validated, so a truncated export cannot clobber good data.
    temporary = filename.with_name(filename.name + ".download")

    for button in candidates:
        try:
            if not await button.is_visible():
                try:
                    await button.scroll_into_view_if_needed(timeout=3000)
                except Exception:
                    pass
            async with page.expect_download(timeout=20_000) as download_info:
                clicked = await human_move_and_click(page, button, timeout=5000)
                if not clicked:
                    raise RuntimeError("download button click failed")
            download = await download_info.value
            await download.save_as(temporary)
            if temporary.exists() and temporary.stat().st_size > 1000:
                log.info("Download button produced %s", temporary)
                return temporary
            temporary.unlink(missing_ok=True)
        except Exception as exc:
            log.info("Download button candidate failed: %s", str(exc)[:200])
            try:
                temporary.unlink(missing_ok=True)
            except Exception:
                pass
            continue
    return None
