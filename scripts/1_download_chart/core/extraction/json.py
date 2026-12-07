"""
Embedded JSON and Payload Extraction
============================================================================
Structure-agnostic parsers for the JSON payloads exposed by YouTube Charts:
``__NEXT_DATA__`` islands, ``ytInitialData`` bootstrap objects and captured
network responses.

Features
--------
- Recursive video-id harvesting across changing YouTube payload shapes.
- Generic title/artist/views fallback for payloads without a video id.
- Parsers for the ``__NEXT_DATA__`` and ``ytInitialData`` HTML islands.
- Parser for ``youtubei/v1/browse`` renderers.

Dependencies
------------
- Internal: none.
- External: json, logging, re, typing (stdlib).
- Downstream: download.http, download.playwright, extraction.youtubei.

Requirements
------------
- Python 3.10+

Notes
-----
- The parsers intentionally ignore the surrounding schema: YouTube reshapes
  payloads without notice, but video ids, titles and bylines stay stable.
- Positional heuristics are used only as a last resort; normalization happens
  later at the persistence boundary.
- The multi-country phase reuses the same parsers for every country chart.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations

import json
import logging
import re
from typing import Any, Dict, List, Optional

log = logging.getLogger("youtube_charts")


def text_from_yt_node(node: Any) -> str:
    """Flatten a YouTube text node (``simpleText``, ``runs`` or ``text``)."""
    if node is None:
        return ""
    if isinstance(node, str):
        return node
    if isinstance(node, dict):
        if "simpleText" in node:
            return str(node["simpleText"])
        if isinstance(node.get("runs"), list):
            return "".join(
                str(run.get("text", "")) for run in node["runs"] if isinstance(run, dict)
            )
        if isinstance(node.get("text"), str):
            return node["text"]
    return ""


def extract_rows_from_yt_json(
    payload: Any, seen: Optional[set] = None
) -> List[Dict[str, Any]]:
    """Recursively harvest any object carrying a ``videoId`` and a title.

    Structure-agnostic on purpose: YouTube reshapes the payload without notice,
    but the video id, title, byline and view count keys are stable.
    """
    seen = seen if seen is not None else set()
    rows: List[Dict[str, Any]] = []

    def walk(node: Any) -> None:
        if isinstance(node, dict):
            video_id = node.get("videoId") or node.get("video_id")
            if (
                isinstance(video_id, str)
                and len(video_id) == 11
                and video_id not in seen
            ):
                title = ""
                artist = ""
                views_raw = ""
                for key in ("title", "headline"):
                    if key in node:
                        candidate = text_from_yt_node(node[key])
                        if candidate:
                            title = candidate
                            break
                for key in ("subtitle", "shortBylineText", "longBylineText", "bylineText"):
                    if key in node:
                        candidate = text_from_yt_node(node[key])
                        if candidate:
                            artist = candidate
                            break
                for key in ("viewCountText", "views", "viewCount"):
                    if key in node:
                        candidate = text_from_yt_node(node[key])
                        if candidate:
                            views_raw = candidate
                            break
                if title:
                    seen.add(video_id)
                    rows.append(
                        {
                            "Rank": len(rows) + 1,
                            "Track Name": title,
                            "Artist Names": artist,
                            "Views": views_raw,
                            "Views Raw": views_raw,
                            "YouTube URL": f"https://www.youtube.com/watch?v={video_id}",
                            "videoId": video_id,
                        }
                    )
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(payload)
    return rows


def extract_rows_from_generic_json(payload: Any) -> List[Dict[str, Any]]:
    """Fallback for payloads without ``videoId``: title plus artist or views."""
    rows: List[Dict[str, Any]] = []
    seen: set = set()

    def walk(node: Any) -> None:
        if isinstance(node, dict):
            title = (
                node.get("title")
                or node.get("name")
                or node.get("track")
                or node.get("songTitle")
            )
            artist = (
                node.get("artist")
                or node.get("artistName")
                or node.get("artists")
                or node.get("artistNames")
            )
            views = (
                node.get("views")
                or node.get("weeklyViews")
                or node.get("viewCount")
                or node.get("viewsCount")
            )
            rank = node.get("rank") or node.get("position") or node.get("chartPosition")
            if isinstance(title, str) and title and isinstance(artist, (str, list)):
                if isinstance(artist, list):
                    artist = ", ".join(
                        str(item.get("name", item) if isinstance(item, dict) else item)
                        for item in artist
                    )
                key = (title, str(artist))
                if key not in seen:
                    seen.add(key)
                    rows.append(
                        {
                            "Rank": rank or len(rows) + 1,
                            "Track Name": title,
                            "Artist Names": str(artist),
                            "Views": "" if views is None else str(views),
                            "Views Raw": "" if views is None else str(views),
                            "YouTube URL": node.get("url") or node.get("youtubeUrl") or "",
                        }
                    )
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(payload)
    return rows


def parse_next_data(html: str) -> List[Dict[str, Any]]:
    """Extract rows from the Next.js ``__NEXT_DATA__`` island, if present."""
    match = re.search(
        r'<script id="__NEXT_DATA__"[^>]*>(.+?)</script>', html, flags=re.DOTALL
    )
    if not match:
        return []
    try:
        payload = json.loads(match.group(1))
        rows = extract_rows_from_yt_json(payload)
        if len(rows) >= 10:
            return rows
        return extract_rows_from_generic_json(payload)
    except Exception as exc:
        log.info("__NEXT_DATA__ parsing failed: %s", exc)
        return []


def parse_yt_initial_data(html: str) -> List[Dict[str, Any]]:
    """Extract rows from the ``ytInitialData`` bootstrap object."""
    patterns = (
        r"var\s+ytInitialData\s*=\s*(\{.+?\});\s*</script>",
        r"ytInitialData\s*=\s*(\{.+?\});",
        r"window\[\"ytInitialData\"\]\s*=\s*(\{.+?\});",
    )
    for pattern in patterns:
        match = re.search(pattern, html, flags=re.DOTALL)
        if not match:
            continue
        try:
            rows = extract_rows_from_yt_json(json.loads(match.group(1)))
            if len(rows) >= 10:
                return rows
        except Exception:
            continue
    return []
