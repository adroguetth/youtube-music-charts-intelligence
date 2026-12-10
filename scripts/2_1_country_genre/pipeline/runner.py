"""
Pipeline Runner
============================================================================
Enrich every artist found in the latest weekly chart database with a country
of origin, a specific canonical genre, and the macro-genre derived from that
genre.

The runner iterates the chart tables one at a time (the legacy `chart_data`
table and the multi-country `chart_data_<country>` family), skips artists
that are already complete, fills only the missing fields for incomplete
artists, and deduplicates artists repeated across tables within the same run.
Progress is persisted after every artist so a timed-out run keeps its work.

Dependencies
------------
- Internal: `..config` (paths, logger), `..utils.db_utils` (schema, lookup,
  upsert, chart-table discovery), `.resolution` (_is_resolved,
  _resolve_artist).
- External: sys, typing (stdlib).

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sys
from typing import Set

from .. import config
from ..config import logger
from ..genres import GENRE_TO_MACRO
from ..utils.db_utils import (
    artist_in_database,
    clean_invalid_artist_genres,
    count_artists_in_database,
    create_database,
    get_artists_by_chart_table,
    get_first_artists,
    get_first_chart_artists,
    get_latest_chart_database,
    insert_artist,
    merge_duplicate_artists,
)
from ..utils.text_utils import artist_key
from .resolution import _is_resolved, _resolve_artist

_PLACEHOLDER_UNKNOWN = "Unknown"
_PROGRESS_INTERVAL = 10


def main() -> None:
    """Main execution function for the artist database builder."""
    logger.info("=" * 80)
    logger.info("🎵 Artist Country + Genre Detection System - MULTI-COUNTRY MODE")
    logger.info(f"📁 Chart DB directory: {config.CHARTS_DB_DIR}")
    logger.info(f"💾 Artist DB path: {config.ARTIST_DB_PATH}")
    logger.info("=" * 80)

    # Ensure the artist table exists (and migrate it when needed).
    create_database()

    if config.TEST_ONLY_FIRST_N_ARTISTS:
        # Test scan: read the latest chart database (the same source as a
        # normal run) and process only its first N artists. This keeps
        # working on a fresh runner where the artist database does not exist
        # yet: the schema was just created above and the selected artists
        # are inserted as they are resolved.
        limit = config.TEST_ONLY_FIRST_N_ARTISTS
        logger.info(
            f"🧪 TEST MODE: only the first {limit} artists will be scanned"
        )
        # Repair legacy labels even in test mode, so a previously stored
        # non-genre (for example `Languages As Genres`) is corrected before
        # completeness checks would skip the artist.
        clean_invalid_artist_genres()
        chart_db = get_latest_chart_database()
        artists_by_table = (
            get_first_chart_artists(chart_db, limit) if chart_db else {}
        )
        if not any(artists_by_table.values()):
            # Fallback: no chart source available, use the existing artist
            # table so a previously built database can still be completed.
            logger.warning(
                "⚠️ No artists found in the latest chart database; "
                "falling back to the existing artist table."
            )
            test_artists = set(get_first_artists(limit))
            artists_by_table = {
                f"artist_db[first {limit}]": test_artists
            }
    else:
        # Normal mode: repair stored labels and merge artist variants before
        # reading the latest chart database.
        clean_invalid_artist_genres()
        merge_duplicate_artists()

        chart_db = get_latest_chart_database()
        if not chart_db:
            logger.error("❌ Could not obtain chart database. Aborting.")
            sys.exit(1)

        # Enumerate artists per chart table (global + every country chart).
        artists_by_table = get_artists_by_chart_table(chart_db)

    if not artists_by_table or not any(artists_by_table.values()):
        logger.error("❌ No artists found in the selected source.")
        sys.exit(1)

    all_artists: Set[str] = set()
    for table_artists in artists_by_table.values():
        all_artists.update(table_artists)

    use_exact_identity = bool(config.TEST_ONLY_FIRST_N_ARTISTS)
    total_unique = (
        len(all_artists)
        if use_exact_identity
        else len({artist_key(artist) for artist in all_artists})
    )
    logger.info(
        f"🎯 {total_unique} unique artists across "
        f"{len(artists_by_table)} chart table(s)\n"
    )

    # Global statistics.
    in_db_complete = 0       # Already complete (country + genre).
    new_artists = 0          # Inserted for the first time.
    updated_artists = 0      # Existing row that received missing data.
    new_country_found = 0    # Country resolved for a previously missing field.
    new_genre_found = 0      # Genre resolved for a previously missing field.
    no_info_found = 0        # Attempted but neither field could be resolved.
    duplicates_skipped = 0   # Repeated artist already seen in this run.
    processed_total = 0

    # Artists already processed during this run, across all chart tables.
    seen_in_run: Set[str] = set()

    for table_name, table_artists in artists_by_table.items():
        if not table_artists:
            logger.info(f"📑 {table_name}: empty table, skipping")
            continue

        logger.info("=" * 80)
        logger.info(
            f"📑 TABLE {table_name} — {len(table_artists)} unique artists"
        )
        logger.info("=" * 80)

        table_complete = 0
        table_new = 0
        table_updated = 0
        table_duplicates = 0
        table_no_info = 0

        for artist in sorted(table_artists):
            # --- In-run deduplication across country tables ---
            # The test scan iterates unique primary keys already, so it uses
            # the exact name; normal runs merge spelling variants by key.
            identity = artist if use_exact_identity else artist_key(artist)
            if identity in seen_in_run:
                duplicates_skipped += 1
                table_duplicates += 1
                logger.debug(
                    f"  ⏭️ {artist} (already processed in this run)"
                )
                continue

            seen_in_run.add(identity)
            processed_total += 1

            exists, db_country, db_macro_genre, db_genre = artist_in_database(
                artist
            )
            has_country = _is_resolved(db_country)
            # Genre-first completeness: a row is complete only when its
            # stored macro is exactly the one derived from its genre. An
            # inconsistent pair is corrected locally (no genre re-lookup).
            has_genre = (
                _is_resolved(db_genre)
                and db_genre in GENRE_TO_MACRO
                and _is_resolved(db_macro_genre)
                and GENRE_TO_MACRO[db_genre] == db_macro_genre
            )

            # --- Complete artist: no work needed ---
            if exists and has_country and has_genre:
                logger.info(
                    f"  ✅ {artist} → {db_country} | "
                    f"{db_genre} ({db_macro_genre})"
                )
                in_db_complete += 1
                table_complete += 1
            else:
                if exists:
                    logger.info(
                        f"  🔍 {artist} (in DB - Country: "
                        f"{db_country or '?'} | Genre: {db_genre or '?'} | "
                        f"Macro: {db_macro_genre or '?'}, "
                        f"searching missing info...)"
                    )
                else:
                    logger.info(f"  🔍 {artist} (new, searching...)")

                (
                    country,
                    genre,
                    macro_genre,
                    source,
                    found_country,
                    found_genre,
                ) = _resolve_artist(
                    artist, db_country, db_genre, db_macro_genre
                )

                insert_artist(
                    artist,
                    country or _PLACEHOLDER_UNKNOWN,
                    genre,
                    macro_genre,
                    source,
                )

                # --- Statistics ---
                if found_country:
                    new_country_found += 1
                if found_genre:
                    new_genre_found += 1

                if exists:
                    if found_country or found_genre:
                        updated_artists += 1
                        table_updated += 1
                else:
                    new_artists += 1
                    table_new += 1

                if not found_country and not found_genre:
                    no_info_found += 1
                    table_no_info += 1

            # --- Progress report ---
            if processed_total % _PROGRESS_INTERVAL == 0:
                logger.info(
                    f"\n  📊 {processed_total}/{total_unique} | "
                    f"✅ Complete: {in_db_complete} | "
                    f"➕ New: {new_artists} | "
                    f"🔄 Updated: {updated_artists} | "
                    f"🔍 New country: {new_country_found} | "
                    f"🎵 New genre: {new_genre_found} | "
                    f"⏭️ Duplicates: {duplicates_skipped} | "
                    f"❌ No info: {no_info_found}\n"
                )

        logger.info(
            f"  📋 {table_name} summary → "
            f"complete: {table_complete} | "
            f"new: {table_new} | "
            f"updated: {table_updated} | "
            f"duplicates: {table_duplicates} | "
            f"no info: {table_no_info}"
        )

    # ==========================================================================
    # FINAL SUMMARY
    # ==========================================================================
    logger.info("\n" + "=" * 80)
    logger.info("📈 EXECUTION SUMMARY")
    logger.info(f"   Chart tables processed: {len(artists_by_table)}")
    logger.info(f"   Unique artists in charts: {total_unique}")
    logger.info(f"   Artists processed this run: {processed_total}")
    logger.info(f"   ⏭️  Duplicates skipped in this run: {duplicates_skipped}")

    if processed_total > 0:
        pct_complete = (in_db_complete / processed_total) * 100
        pct_country = (new_country_found / processed_total) * 100
        pct_genre = (new_genre_found / processed_total) * 100
        pct_none = (no_info_found / processed_total) * 100

        logger.info(
            f"   ✅ Already complete (country+genre): {in_db_complete} "
            f"({pct_complete:.1f}%)"
        )
        logger.info(
            f"   ➕ New artists inserted: {new_artists}"
        )
        logger.info(
            f"   🔄 Existing artists updated: {updated_artists}"
        )
        logger.info(
            f"   🔍 New country found: {new_country_found} "
            f"({pct_country:.1f}%)"
        )
        logger.info(
            f"   🎵 New genre found: {new_genre_found} "
            f"({pct_genre:.1f}%)"
        )
        logger.info(
            f"   ❌ No information found: {no_info_found} "
            f"({pct_none:.1f}%)"
        )

    total_in_db = count_artists_in_database()
    logger.info(f"   🗃️  Total artists in database: {total_in_db}")
    logger.info("=" * 80)
