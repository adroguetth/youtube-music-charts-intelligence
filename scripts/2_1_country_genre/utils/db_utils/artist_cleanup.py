"""
Artist Cleanup
============================================================================
Merge artist rows that are spelling variants of the same name.

The chart sources change punctuation, accents, spacing and case between
weeks (`Boney M.` / `Boney M`, `Lenin Ramírez` / `Lenin Ramirez`,
`T.M. Revolution` / `T.M.Revolution`). The selective upsert alone cannot
repair those rows because it never overwrites an existing value, so this
pass merges them into one row before enrichment starts.

Rules
-----
- Rows are grouped by `artist_key` and conservative fuzzy matching.
- Accent, punctuation and spacing variants always merge; case-only variants
  merge only when their resolved countries are compatible, because names
  such as `LISA` (Thailand) and `LiSA` (Japan) are different artists.
- The survivor keeps the highest-quality display name and receives the
  first non-empty country, genre/macro pair and source from the group.
- The merge is idempotent: a second run finds nothing to merge.

Dependencies
------------
- Internal: `...config` (ARTIST_DB_PATH, logger), `..text_utils`
  (artist_key, artist_key_case, artist_name_quality, choose_artist_name,
  keys_are_similar), `.artist_schema` (_ARTIST_TABLE_NAME, _utc_now).
- External: sqlite3, typing (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sqlite3
from typing import Dict, List, Optional, Tuple

from ... import config
from ...config import logger
from ..text_utils import (
    artist_key,
    artist_key_case,
    artist_name_quality,
    choose_artist_name,
    keys_are_similar,
)
from .artist_schema import _ARTIST_TABLE_NAME, _utc_now

_PLACEHOLDER_UNKNOWN = "Unknown"

# rowid, name, country, macro_genre, genre, source
_ArtistRow = Tuple[int, str, Optional[str], Optional[str], Optional[str],
                   Optional[str]]
_Cluster = Dict[str, object]


def _is_filled(value: Optional[str]) -> bool:
    """Return True for a meaningful, non-placeholder value."""
    return bool(value) and value != _PLACEHOLDER_UNKNOWN


def _metadata_score(row: _ArtistRow) -> int:
    """Count the resolved metadata fields of a row."""
    return sum(
        _is_filled(value)
        for value in (row[2], row[3], row[4], row[5])
    )


def _row_country(row: _ArtistRow) -> Optional[str]:
    """Return the normalized country of a row, or None."""
    if not _is_filled(row[2]):
        return None
    return str(row[2]).casefold()


def _countries_compatible(
    first: Optional[str],
    second: Optional[str],
) -> bool:
    """Two rows may merge when their resolved countries do not conflict."""
    return not first or not second or first == second


def _split_case_variants(rows: List[_ArtistRow]) -> List[List[_ArtistRow]]:
    """
    Keep typographic variants together and split only case variants.

    Rows with the same case-preserving key are accent/punctuation variants
    of one spelling and always merge. Rows whose case-preserving keys
    differ are case-only variants; they merge only when their countries are
    compatible.
    """
    by_case: Dict[str, List[_ArtistRow]] = {}
    for row in rows:
        by_case.setdefault(artist_key_case(row[1]), []).append(row)

    clusters: List[List[_ArtistRow]] = []
    for part in by_case.values():
        part_country = next(
            (_row_country(row) for row in part if _row_country(row)),
            None,
        )
        target = None
        for candidate in clusters:
            candidate_country = next(
                (
                    _row_country(row)
                    for row in candidate
                    if _row_country(row)
                ),
                None,
            )
            if _countries_compatible(part_country, candidate_country):
                target = candidate
                break

        if target:
            target.extend(part)
        else:
            clusters.append(list(part))

    return clusters


def _group_clusters(rows: List[_ArtistRow]) -> List[_Cluster]:
    """Build exact-key clusters, then join conservative fuzzy variants."""
    exact: Dict[str, List[_ArtistRow]] = {}
    for row in rows:
        key = artist_key(row[1])
        if key:
            exact.setdefault(key, []).append(row)

    clusters: List[_Cluster] = []
    for key, group in exact.items():
        for part in _split_case_variants(group):
            clusters.append({"key": key, "rows": part})

    merged: List[_Cluster] = []
    for cluster in clusters:
        cluster_country = next(
            (
                _row_country(row)
                for row in cluster["rows"]
                if _row_country(row)
            ),
            None,
        )
        target = None
        for candidate in merged:
            candidate_country = next(
                (
                    _row_country(row)
                    for row in candidate["rows"]
                    if _row_country(row)
                ),
                None,
            )
            if not _countries_compatible(
                cluster_country, candidate_country
            ):
                continue
            if keys_are_similar(
                str(cluster["key"]), str(candidate["key"])
            ):
                target = candidate
                break

        if target:
            target["rows"].extend(cluster["rows"])
        else:
            merged.append(cluster)

    return merged


def _merge_cluster(
    cursor: sqlite3.Cursor,
    cluster: _Cluster,
) -> int:
    """Merge one cluster and return the number of rows removed."""
    rows: List[_ArtistRow] = cluster["rows"]

    survivor = max(
        rows,
        key=lambda row: (
            _metadata_score(row),
            artist_name_quality(row[1]),
            -row[0],
        ),
    )
    display_name = choose_artist_name([row[1] for row in rows])
    name_key = artist_key(display_name)

    country = next((row[2] for row in rows if _is_filled(row[2])), None)
    if country is None:
        # Older schemas declare `country` as NOT NULL, so use the existing
        # placeholder instead of NULL when every row is unresolved.
        country = _PLACEHOLDER_UNKNOWN
    genre_pair = next(
        (
            (row[4], row[3])
            for row in rows
            if _is_filled(row[4]) and _is_filled(row[3])
        ),
        (None, None),
    )
    genre, macro_genre = genre_pair
    if not genre:
        genre = next((row[4] for row in rows if _is_filled(row[4])), None)
    if not macro_genre:
        macro_genre = next(
            (row[3] for row in rows if _is_filled(row[3])), None
        )
    source = next((row[5] for row in rows if row[5]), None)

    removed = 0
    for row in rows:
        if row[0] != survivor[0]:
            cursor.execute(
                f"DELETE FROM {_ARTIST_TABLE_NAME} WHERE rowid = ?",
                (row[0],),
            )
            removed += 1

    cursor.execute(
        f"UPDATE {_ARTIST_TABLE_NAME} SET "
        "name = ?, name_key = ?, country = ?, macro_genre = ?, "
        "genre = ?, source = ?, updated_at = ? WHERE rowid = ?",
        (
            display_name,
            name_key,
            country,
            macro_genre,
            genre,
            source,
            _utc_now(),
            survivor[0],
        ),
    )
    return removed


def merge_duplicate_artists() -> int:
    """
    Merge artist rows that differ only by spelling and return rows removed.

    The function reads every row, groups it by normalized identity, keeps
    the best metadata and display name, deletes the extra rows and refreshes
    `name_key`. Case-only variants with conflicting resolved countries are
    preserved as distinct artists.

    Returns 0 when there is nothing to merge or the database cannot be read.
    """
    try:
        conn = sqlite3.connect(str(config.ARTIST_DB_PATH))
        cursor = conn.cursor()
        cursor.execute(
            f"SELECT rowid, name, country, macro_genre, genre, source "
            f"FROM {_ARTIST_TABLE_NAME} ORDER BY rowid"
        )
        rows = cursor.fetchall()

        removed = 0
        merged_names = 0
        for cluster in _group_clusters(rows):
            if len(cluster["rows"]) > 1:
                removed += _merge_cluster(cursor, cluster)
                merged_names += 1
            else:
                cursor.execute(
                    f"UPDATE {_ARTIST_TABLE_NAME} SET name_key = ? "
                    "WHERE rowid = ?",
                    (
                        cluster["key"],
                        cluster["rows"][0][0],
                    ),
                )

        conn.commit()
        conn.close()

        if removed:
            logger.info(
                f"🧹 Merged {removed} duplicate artist row(s) into "
                f"{merged_names} canonical name(s)"
            )
        return removed

    except Exception as exc:
        logger.error(f"Error merging duplicate artists: {exc}")
        return 0
