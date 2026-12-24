"""
Phase 6 - Enrich Songs
============================================================================
Enriches each chart song with YouTube metadata and catalog attributes.

Features
--------
- Fetches metadata through the three-layer fallback chain with video-ID cache.
- Resolves country, genre, macro-genre, scene, catalog ID, and artists found.
- Maps chart input columns plus metadata into the output row schema.
- Writes rows to the matching per-source enriched table.
- Coerces NULL and non-string SQLite values before slicing or lookups.
- Emits compact per-song console progress and status badges.

Dependencies
------------
- Internal: `config`, `metadata`, `storage.catalog_repository`,
  `storage.output_repository`, `storage.utils`, `pipeline.runtime`.
- External: `time`, `pathlib`, `typing` (stdlib).
- Downstream: `pipeline.orchestrator`.

Requirements
------------
- Python 3.10+

Notes
-----
- A short sleep between songs throttles non-API retrieval paths; it does not
  affect correctness and can be tuned if needed.
- Catalog lookup is O(1) against the in-memory lookup built in Phase 2.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import time
from typing import Dict, List

from ...config import YOUTUBE_API_KEY, logger
from ...metadata import fetch_video_metadata
from ...metadata.redaction import sanitize_error
from ...storage.catalog_repository import CatalogRepository
from ...storage.output_repository import OutputRepository
from ..runtime import format_status_badges


# ============================================================================
# VALUE COERCION
# ============================================================================
def _as_text(value) -> str:
    """Coerce a possibly NULL or non-string SQLite value to text."""
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    return str(value)


# ============================================================================
# ENRICHMENT LOOP
# ============================================================================
def enrich_songs(
    songs_by_table: Dict[str, List[dict]],
    catalog_lookup: dict,
    output_repo: OutputRepository,
    table_mapping: Dict[str, str],
) -> int:
    """
    Enrich all songs and write rows to their matching output tables.

    Parameters
    ----------
    songs_by_table : Dict[str, List[dict]]
        Mapping of source chart table to raw song dicts.
    catalog_lookup : dict
        In-memory catalog from Phase 2.
    output_repo : OutputRepository
        Already-opened output repository.
    table_mapping : Dict[str, str]
        Mapping of `chart_table -> enriched_table_name`.

    Returns
    -------
    int
        Total number of songs processed.
    """
    total_songs = sum(len(s) for s in songs_by_table.values())
    catalog_repo = CatalogRepository()

    logger.info(f"\n6. 🎬 ENRICHING {total_songs} SONGS...")
    logger.info("   ⏱️  This may take several minutes depending on the retrieval layer used...")

    global_index = 0

    for src_table, songs in songs_by_table.items():
        out_table = table_mapping[src_table]
        logger.info(f"\n   📊 Processing {src_table} → {out_table} ({len(songs)} songs)")

        for song in songs:
            global_index += 1
            url = song.get("YouTube URL")
            track_name = _as_text(song.get("Track Name"))
            track = track_name[:30]
            artists_csv = _as_text(song.get("Artist Names"))

            print(f"   [{global_index:2d}/{total_songs}] {track:30}... ", end="", flush=True)

            metadata = fetch_video_metadata(url, artists_csv, YOUTUBE_API_KEY)

            (
                song_id,
                artist_country,
                genre,
                macro_genre,
                genre_scene,
                artists_found,
            ) = catalog_repo.resolve(catalog_lookup, artists_csv, track_name)

            row = _build_output_row(
                song,
                metadata,
                song_id,
                artist_country,
                genre,
                macro_genre,
                genre_scene,
                artists_found,
            )
            output_repo.insert_row(out_table, row)

            metadata_for_display = {**metadata, "_macro_genre": macro_genre}
            print(format_status_badges(metadata_for_display, artist_country, song_id))

            # Throttle non-API retrieval to reduce endpoint pressure.
            time.sleep(0.1)

    return total_songs


# ============================================================================
# ROW CONSTRUCTION
# ============================================================================
def _build_output_row(
    song: dict,
    metadata: dict,
    song_id: int | None,
    artist_country: str,
    genre: str,
    macro_genre: str,
    genre_scene: str,
    artists_found: str,
) -> dict:
    """Build an enriched output row from chart song, metadata, and catalog data."""
    from ...storage.utils import map_input_to_output_columns

    row = map_input_to_output_columns(song)

    row.update({
        "id": song_id,
        "duration_s": metadata["Duration (s)"],
        "duration_ms": metadata["duration (m:s)"],
        "upload_date": metadata["upload_date"],
        "likes": metadata["likes"],
        "comment_count": metadata["comment_count"],
        "audio_language": metadata["audio_language"],
        "is_official_video": metadata["is_official_video"],
        "is_lyric_video": metadata["is_lyric_video"],
        "is_live_performance": metadata["is_live_performance"],
        "upload_season": metadata["upload_season"],
        "channel_type": metadata["channel_type"],
        "is_collaboration": metadata["is_collaboration"],
        "artist_count": metadata["artist_count"],
        "region_restricted": metadata["region_restricted"],
        "artist_country": artist_country,
        "genre": genre,
        "macro_genre": macro_genre,
        "genre_scene": genre_scene,
        "artists_found": artists_found,
        "error": sanitize_error(
            metadata["error"], (YOUTUBE_API_KEY,) if YOUTUBE_API_KEY else ()
        ),
    })

    return row
