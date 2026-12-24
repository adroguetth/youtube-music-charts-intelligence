"""
Selenium Utils - Browser and Duration Helpers
============================================================================
Provides user-agent generation and YouTube duration text parsing.

Features
--------
- Dynamic Chrome user-agent derived from the installed browser version.
- Graceful fallback to a recent Chrome version when detection fails.
- Duration parser supporting `MM:SS`, `HH:MM:SS`, seconds, and text formats.

Dependencies
------------
- Internal: None.
- External: `platform`, `re`, `subprocess` (stdlib).
- Downstream: `metadata.selenium.browser`, `metadata.selenium.parser`.

Requirements
------------
- Python 3.10+

Notes
-----
- User-agent probing runs local version commands with a 2-second timeout and
  silently falls back when Chrome is absent.
- The generated user-agent is cached per process to avoid repeated probes.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import platform
import re
import subprocess


# ============================================================================
# USER-AGENT DETECTION
# ============================================================================
# Process-local cache for the generated user-agent string.
_user_agent: str | None = None


def get_user_agent() -> str:
    """
    Generate a realistic Chrome user-agent string.

    Detects the installed Chrome major version on Linux and macOS, falling
    back to a recent known version elsewhere.
    """
    global _user_agent
    if _user_agent is not None:
        return _user_agent

    chrome_version = "126"
    try:
        if platform.system() == "Linux":
            result = subprocess.run(
                ["google-chrome", "--version"],
                capture_output=True, text=True, timeout=2
            )
            if result.returncode == 0:
                match = re.search(r"(\d+)\.\d+\.\d+\.\d+", result.stdout)
                if match:
                    chrome_version = match.group(1)
        elif platform.system() == "Darwin":
            result = subprocess.run(
                ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--version"],
                capture_output=True, text=True, timeout=2
            )
            if result.returncode == 0:
                match = re.search(r"(\d+)\.\d+\.\d+\.\d+", result.stdout)
                if match:
                    chrome_version = match.group(1)
    except Exception:
        pass

    _user_agent = (
        f"Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        f"AppleWebKit/537.36 (KHTML, like Gecko) "
        f"Chrome/{chrome_version}.0.0.0 Safari/537.36"
    )
    return _user_agent


# ============================================================================
# DURATION PARSING
# ============================================================================
def parse_duration_text(text: str) -> int:
    """
    Parse YouTube duration text into seconds.

    Supports `MM:SS`, `HH:MM:SS`, bare seconds, and text forms such as
    `1h 30m 15s` or `30m 15s`. Returns 0 for empty or unparseable input.
    """
    if not text:
        return 0

    text = text.strip()

    # Format: HH:MM:SS or MM:SS.
    if ":" in text:
        parts = text.split(":")
        try:
            if len(parts) == 2:
                return int(parts[0]) * 60 + int(parts[1])
            elif len(parts) == 3:
                return int(parts[0]) * 3600 + int(parts[1]) * 60 + int(parts[2])
        except ValueError:
            pass

    # Format: bare seconds such as "45".
    if text.isdigit():
        return int(text)

    # Format: "1h 30m 15s", "30m 15s", "1h 15s", etc.
    total = 0
    try:
        for match in re.finditer(r"(\d+)\s*([hms])", text, re.IGNORECASE):
            value = int(match.group(1))
            unit = match.group(2).lower()
            if unit == "h":
                total += value * 3600
            elif unit == "m":
                total += value * 60
            elif unit == "s":
                total += value
        if total > 0:
            return total
    except Exception:
        pass

    return 0
