"""
Extraction Package
============================================================================
DOM, embedded JSON, YouTubei and debug extraction strategies behind a single
import surface.

Features
--------
- Re-exports every extractor used by the downloader and captcha detector.
- Keeps extraction modules focused on one payload or document shape.
- Provides the historical ``core.extractor`` compatibility path.

Dependencies
------------
- Internal: extraction.dom, extraction.json, extraction.youtubei_json,
  extraction.youtubei, extraction.debug.
- External: none.
- Downstream: browser.captcha, download.

Requirements
------------
- Python 3.10+

Notes
-----
- New extraction code belongs in the focused module, not in this facade.
- The multi-country phase imports the same facade for every country chart.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

from .debug import save_debug_artifacts
from .dom import (
    JS_EXTRACT_DOM,
    JS_SHADOW_TEXT,
    extract_via_dom,
    extract_via_inner_text,
    page_text_with_shadow,
)
from .json import (
    extract_rows_from_generic_json,
    extract_rows_from_yt_json,
    parse_next_data,
    parse_yt_initial_data,
    text_from_yt_node,
)
from .youtubei import try_youtubei_browse
from .youtubei_json import extract_rows_from_youtubei_json

__all__ = [
    "JS_EXTRACT_DOM",
    "JS_SHADOW_TEXT",
    "extract_rows_from_generic_json",
    "extract_rows_from_yt_json",
    "extract_rows_from_youtubei_json",
    "extract_via_dom",
    "extract_via_inner_text",
    "page_text_with_shadow",
    "parse_next_data",
    "parse_yt_initial_data",
    "save_debug_artifacts",
    "text_from_yt_node",
    "try_youtubei_browse",
]
