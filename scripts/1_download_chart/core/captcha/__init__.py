"""
Challenge Handling Facade
============================================================================
Stable import surface for challenge detection, shared state and automatic
recovery.

Features
--------
- Re-exports every challenge helper used by the downloader.
- Keeps the historical ``core.captcha`` import path.
- Separates detection, recovery and shared state into focused modules.

Dependencies
------------
- Internal: captcha.base, captcha.detect, captcha.recovery.
- External: none.
- Downstream: download.playwright, country_download.

Requirements
------------
- Python 3.10+

Notes
-----
- New challenge logic belongs in the focused module, not in this facade.
- The multi-country phase uses the same state across countries on purpose.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

from .base import (
    ChallengeDetected,
    challenge_streak,
    has_chart_content,
    reset_challenge_streak,
)
from .detect import detect_captcha, wait_for_chart
from .recovery import attempt_challenge_escape

__all__ = [
    "ChallengeDetected",
    "attempt_challenge_escape",
    "challenge_streak",
    "detect_captcha",
    "has_chart_content",
    "reset_challenge_streak",
    "wait_for_chart",
]
