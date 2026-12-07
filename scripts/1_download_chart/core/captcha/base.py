"""
Challenge State and Content Checks
============================================================================
Shared exception, chart-content heuristic and process-wide challenge streak.

Features
--------
- ``ChallengeDetected`` signal consumed by the retry loop.
- Chart-content heuristic shared by detection and recovery.
- Monotonic challenge streak with a hard safety cap.
- Reset hook called whenever a chart renders successfully.

Dependencies
------------
- Internal: none.
- External: none.
- Downstream: captcha.detect, captcha.recovery, captcha.

Requirements
------------
- Python 3.10+

Notes
-----
- The streak is process-wide on purpose: repeated challenges mean the egress is
  burnt, and continuing to reload only damages the profile reputation.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations


# ============================================================================
# CONSTANTS
# ============================================================================
CHART_HEADERS = ("weekly top songs", "weekly top artists")
CHART_METRICS = ("weekly views", "rank")

MAX_CHALLENGE_STREAK = 3

_challenge_streak = 0


# ============================================================================
# EXCEPTIONS AND CONTENT CHECKS
# ============================================================================
class ChallengeDetected(RuntimeError):
    """Raised when an anti-bot challenge blocks the chart after recovery."""

    def __init__(self, url: str, detail: str = ""):
        self.url = url
        self.detail = detail
        message = f"captcha challenge blocked {url}"
        if detail:
            message = f"{message} ({detail})"
        super().__init__(message)


def has_chart_content(text: str) -> bool:
    """True when the rendered text contains the chart header and its metrics."""
    lowered = (text or "").lower()
    return any(marker in lowered for marker in CHART_HEADERS) and any(
        marker in lowered for marker in CHART_METRICS
    )


def challenge_streak() -> int:
    """Number of consecutive challenges observed in this process."""
    return _challenge_streak


def reset_challenge_streak() -> None:
    """Clear the challenge streak after a chart renders successfully."""
    global _challenge_streak
    _challenge_streak = 0


def register_challenge() -> int:
    """Increment and return the consecutive-challenge counter."""
    global _challenge_streak
    _challenge_streak += 1
    return _challenge_streak
