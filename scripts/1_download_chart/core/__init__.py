"""
Core Runtime
============================================================================
Package root for the scraper's runtime concerns, split into focused
subpackages.

Features
--------
- ``extraction``: DOM, embedded JSON, YouTubei and debug extraction.
- ``browser``: lifecycle, identity, navigation, diagnostics and interaction.
- ``download``: Playwright orchestration and direct HTTP fallback.
- ``captcha``: detection, shared state and automatic recovery.
- ``sqlite``: weekly schema, preparation, writes and inventory queries.

Dependencies
------------
- Internal: extraction, browser, download, captcha, sqlite.
- External: playwright, sqlite3, logging, random (stdlib).
- Downstream: pipeline, country_download, idempotency, __main__.

Requirements
------------
- Python 3.10+
- Playwright with Chromium or Chrome installed.

Notes
-----
- Modules are country-agnostic and receive the country code from callers.
- Historical module paths are preserved through small compatibility facades.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""
