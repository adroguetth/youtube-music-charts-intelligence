"""
Chart Page Navigation
============================================================================
Warm-up navigation, consent handling and gradual scrolling before extraction.

Features
--------
- Warm-up navigation that establishes consent and session state.
- English consent handling for the cookie interstitial.
- Randomized gradual scrolling that triggers lazy rendering.
- Return to the top for stable screenshots and diagnostics.

Dependencies
------------
- Internal: core.human.
- External: logging, random, re, typing (stdlib); Playwright page object.
- Downstream: browser.page_prep, download.playwright.

Requirements
------------
- Python 3.10+
- A Playwright page object.

Notes
-----
- A cold profile that lands directly on a chart is the most common challenge
  trigger, so the warm-up is always attempted first.
- Delays and scroll distances are jittered to avoid a regular pattern.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import logging
import random
import re
from typing import Optional

from .human import human_move_and_click, human_pause

log = logging.getLogger("youtube_charts")


# ============================================================================
# CONSTANTS
# ============================================================================
WARM_UP_URL = "https://charts.youtube.com/"

CONSENT_LABELS = (
    r"Accept all",
    r"Reject all",
    r"Accept",
    r"Reject",
)


WARM_UP_URL = "https://charts.youtube.com/"

CONSENT_LABELS = (
    r"Accept all",
    r"Reject all",
    r"Accept",
    r"Reject",
)


async def accept_consent(page) -> None:
    """Dismiss the cookie/consent interstitial when it is shown."""
    for label in CONSENT_LABELS:
        try:
            button = page.get_by_role("button", name=re.compile(label, re.I))
            if await button.count() > 0:
                if await human_move_and_click(page, button.first, timeout=3000):
                    log.info("Consent dismissed via: %s", label)
                    await human_pause(page, 900, 1800)
                    return
        except Exception:
            continue


async def warm_up(page) -> None:
    """Prime the session on the site root before requesting a chart.

    Landing on the chart directly from a cold profile is the single most common
    trigger for the interstitial: the root navigation sets the consent cookie
    and the session identifiers that the chart request then reuses.
    """
    try:
        await page.goto(WARM_UP_URL, wait_until="domcontentloaded", timeout=45_000)
        await human_pause(page, 1500, 3000)
        await accept_consent(page)
        try:
            await page.mouse.move(
                random.randint(200, 1700),
                random.randint(200, 900),
                steps=random.randint(3, 8),
            )
        except Exception:
            pass
        log.info("Warm-up navigation completed")
    except Exception as exc:
        log.info("Warm-up navigation failed (ignored): %s", exc)


async def scroll_page(
    page, steps: Optional[int] = None, delta: int = 900
) -> None:
    """Trigger lazy rendering with randomized steps, then return to the top."""
    total_steps = steps if steps is not None else random.randint(3, 6)
    for _ in range(total_steps):
        try:
            current_delta = int(delta * random.uniform(0.6, 1.4))
            await page.evaluate(f"window.scrollBy(0, {current_delta})")
        except Exception:
            pass
        await human_pause(page, 500, 1600)
        if random.random() < 0.35:
            try:
                await page.mouse.move(
                    random.randint(200, 1700),
                    random.randint(200, 900),
                    steps=random.randint(3, 8),
                )
            except Exception:
                pass
    try:
        await page.evaluate("window.scrollTo(0,0)")
    except Exception:
        pass
    await human_pause(page, 600, 1400)
