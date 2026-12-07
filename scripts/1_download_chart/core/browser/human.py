"""
Humanized Interaction Helpers
============================================================================
Pause and click helpers that avoid perfectly regular automation timing.

Features
--------
- Random waits instead of fixed sleeps.
- Mouse movement with positional jitter before clicking.
- Fallback click when an element has no usable bounding box.

Dependencies
------------
- Internal: none.
- External: random (stdlib); Playwright page and locator objects.
- Downstream: browser.navigation, browser.download_button.

Requirements
------------
- Python 3.10+
- A Playwright page object.

Notes
-----
- Jitter is intentionally small: the goal is to avoid a machine-perfect rhythm,
  not to simulate a full human session.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import random


async def human_pause(
    page, low_ms: int = 350, high_ms: int = 1200
) -> None:
    """Wait for a random interval instead of a fixed, detectable delay."""
    await page.wait_for_timeout(int(random.uniform(low_ms, high_ms)))


async def human_move_and_click(
    page, locator, timeout: int = 5000
) -> bool:
    """Move the mouse over a locator and click with small positional jitter.

    Returns ``True`` when the click was dispatched, ``False`` when every
    strategy failed. The fallback keeps the function safe on layouts where the
    element has no bounding box.
    """
    try:
        if not await locator.is_visible():
            await locator.scroll_into_view_if_needed(timeout=3000)
        box = await locator.bounding_box()
        if box:
            x = box["x"] + box["width"] * random.uniform(0.35, 0.65)
            y = box["y"] + box["height"] * random.uniform(0.35, 0.65)
            await page.mouse.move(x, y, steps=random.randint(4, 10))
            await human_pause(page, 80, 220)
            await page.mouse.click(x, y)
            return True
        await locator.click(timeout=timeout)
        return True
    except Exception:
        try:
            await locator.click(timeout=timeout)
            return True
        except Exception:
            return False
