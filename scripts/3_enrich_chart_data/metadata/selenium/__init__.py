"""
Selenium Package - Lazy Browser Automation Layer
============================================================================
Exposes Selenium fallback helpers without importing Selenium at import time.

Features
--------
- Lazy attribute loading via module-level `__getattr__`.
- Exposes driver creation, DOM extraction, consent handling, and utilities.
- Re-exports detector helpers for convenience.

Dependencies
------------
- Internal: `metadata.selenium.browser`, `parser`, `consent`, `utils`,
  `metadata.detector`.
- External: Selenium WebDriver (imported only on demand).
- Downstream: `metadata.extractors.selenium_extractor`.

Requirements
------------
- Python 3.10+
- `selenium`, `webdriver-manager` only when Layer 3 is used.

Notes
-----
- Importing this package must succeed when Selenium is not installed; that is
  why submodules and attributes are resolved lazily.
- Selenium does not return likes, comment counts, or audio language; those
  remain at zero defaults and are populated by Layer 1 when available.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

__all__ = [
    "create_driver",
    "extract_metadata_from_page",
    "handle_consent_dialog",
    "get_user_agent",
    "parse_duration_text",
    "detect_channel_type",
    "detect_collaboration",
    "detect_video_type",
    "parse_upload_season",
]


# ============================================================================
# LAZY PUBLIC API
# ============================================================================
def __getattr__(name: str):
    """Resolve public attributes lazily to keep Selenium optional."""
    if name == "create_driver":
        from .browser import create_driver
        return create_driver
    if name == "extract_metadata_from_page":
        from .parser import extract_metadata_from_page
        return extract_metadata_from_page
    if name == "handle_consent_dialog":
        from .consent import handle_consent_dialog
        return handle_consent_dialog
    if name == "get_user_agent":
        from .utils import get_user_agent
        return get_user_agent
    if name == "parse_duration_text":
        from .utils import parse_duration_text
        return parse_duration_text
    if name == "detect_channel_type":
        from ..detector import detect_channel_type
        return detect_channel_type
    if name == "detect_collaboration":
        from ..detector import detect_collaboration
        return detect_collaboration
    if name == "detect_video_type":
        from ..detector import detect_video_type
        return detect_video_type
    if name == "parse_upload_season":
        from ..detector import parse_upload_season
        return parse_upload_season

    raise AttributeError(f"module 'selenium' has no attribute '{name}'")
