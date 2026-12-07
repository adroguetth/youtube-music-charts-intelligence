"""
YouTubei Renderer Parser
============================================================================
Parses ``youtubei/v1/browse`` responses into raw chart rows.

Features
--------
- Walks arbitrary payload shapes looking for chart list renderers.
- Resolves title, artist and views from flexible column layouts.
- Splits combined ``Artist • views`` subtitles.
- Rebuilds the YouTube URL from the watch endpoint or the raw video id.

Dependencies
------------
- Internal: none.
- External: json, re, typing (stdlib).
- Downstream: extraction.youtubei.

Requirements
------------
- Python 3.10+

Notes
-----
- The endpoint is optional and its schema changes without notice; the parser is
  deliberately structure-agnostic and returns an empty list on unknown shapes.
- Normalization to canonical columns happens later at the persistence boundary.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import json
import re
from typing import Any, Dict, List


def extract_rows_from_youtubei_json(payload: Any) -> List[Dict[str, Any]]:
    """Parse a ``youtubei/v1/browse`` response for chart renderers."""
    rows: List[Dict[str, Any]] = []

    def flatten(node: Any) -> str:
        if isinstance(node, str):
            return node
        if isinstance(node, dict):
            if "simpleText" in node:
                return str(node.get("simpleText") or "")
            if isinstance(node.get("runs"), list):
                return "".join(
                    str(run.get("text", ""))
                    for run in node["runs"]
                    if isinstance(run, dict)
                )
        return ""

    def walk(node: Any) -> None:
        if isinstance(node, dict):
            if "musicResponsiveListItemRenderer" in node:
                renderer = node["musicResponsiveListItemRenderer"]
                columns = renderer.get("flexColumns", []) or []
                texts: List[str] = []
                for column in columns:
                    cell = column.get("musicResponsiveListItemFlexColumnRenderer") or {}
                    runs = (cell.get("text") or {}).get("runs", []) or []
                    for run in runs:
                        if isinstance(run, dict) and run.get("text"):
                            texts.append(str(run["text"]))

                video_id = ""
                try:
                    navigation = renderer.get("navigationEndpoint", {}) or {}
                    watch = navigation.get("watchEndpoint", {}) or {}
                    video_id = watch.get("videoId", "") or ""
                except Exception:
                    pass
                if not video_id:
                    match = re.search(
                        r'"videoId"\s*:\s*"([A-Za-z0-9_-]{11})"',
                        json.dumps(renderer),
                    )
                    if match:
                        video_id = match.group(1)

                if texts:
                    values = [text.strip() for text in texts if text.strip()]
                    # Some layouts prefix the row with its rank; drop it before
                    # mapping title, artist and views.
                    if values and re.fullmatch(r"\d{1,3}", values[0]):
                        values = values[1:]
                    title = values[0] if values else ""
                    artist = values[1] if len(values) > 1 else ""
                    views = values[2] if len(values) > 2 else ""
                    if not views and artist:
                        # Subtitle layouts pack "Artist • 1.2M views" together.
                        parts = [
                            part.strip()
                            for part in re.split(r"\s*[•·]\s*", artist)
                            if part.strip()
                        ]
                        if len(parts) > 1:
                            artist = parts[0]
                            views = parts[-1]
                    rows.append(
                        {
                            "Rank": len(rows) + 1,
                            "Track Name": title,
                            "Artist Names": artist,
                            "Views": views,
                            "Views Raw": views,
                            "YouTube URL": (
                                f"https://www.youtube.com/watch?v={video_id}"
                                if video_id
                                else ""
                            ),
                            "videoId": video_id,
                        }
                    )
                return
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(payload)
    return rows

