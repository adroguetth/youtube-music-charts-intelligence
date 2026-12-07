"""
Artist Database Orchestrator
============================================================================
Entry point that enriches every artist found in the latest weekly chart
database with a country of origin and a macro-genre.

Features
--------
- Resolves the newest `youtube_charts_YYYY-WW.db` from the download archive.
- Iterates every chart table in the file: the legacy `chart_data` table and
  the multi-country `chart_data_<country>` family, one table at a time.
- Skips artists that already have both country and genre in the artist
  database, and fills only the missing field for incomplete artists.
- Deduplicates artists repeated across tables within the same run.
- Reports per-table and global statistics, including duplicates skipped.
- Persists partial progress so a timed-out GitHub Actions run keeps the
  resolved metadata.

Dependencies
------------
- Internal: `.config` (paths, logging), `.utils.db_utils` (schema, lookup,
  upsert, chart-table discovery), `.country_detector.search_country`,
  `.genre_detector.search_artist_genre`.
- External: sys, pathlib, typing (stdlib).
- Downstream: none (this is the pipeline entry point).

Requirements
------------
- Python 3.7+.
- Run from the repository root with
  `python -m scripts.2_1_country_genre` (GitHub Actions does this).
- Network access to MusicBrainz, Wikidata, Wikipedia and the configured AI
  providers (`DEEPSEEK_API_KEY`, `GROQ_API_KEY`, `META_API_KEY`).

Notes
-----
- **Per-table processing is the key change for the multi-country phase**:
  every `chart_data_<country>` table is read independently, so the log shows
  which country chart contributed each new artist. The artist database
  schema is unchanged (`name`, `country`, `macro_genre`).
- **Only missing fields are queried**: an artist that already has a country
  but no genre does not spend network calls re-resolving the country.
- **In-run deduplication**: an artist repeated in a later country table is
  skipped even when the first attempt left it incomplete. Re-querying the
  same name within one run cannot produce new evidence and would waste API
  quota.
- **Existing rows are never overwritten with placeholders**: `insert_artist`
  keeps non-placeholder values and only fills `None`/`"Unknown"` fields.
- **Exit codes**: a missing chart database or a chart with no artists aborts
  with status 1 so the GitHub Actions job fails visibly.
- **Idempotency**: re-running the job is safe; complete artists are skipped
  and incomplete ones are retried.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import sys
from pathlib import Path
from typing import Optional, Set, Tuple

# ============================================================================
# PATH CONFIGURATION (for running as a module)
# ============================================================================
# Go up 3 levels: __main__.py -> 2_1_country_genre -> scripts -> project root
PROJECT_ROOT = Path(__file__).parent.parent.parent.absolute()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# ============================================================================
# IMPORTS FROM MODULAR PACKAGE
# ============================================================================
from .config import (
    CHARTS_DB_DIR,
    ARTIST_DB_PATH,
    setup_logging,
)
from .utils.db_utils import (
    create_database,
    artist_in_database,
    insert_artist,
    count_artists_in_database,
    get_latest_chart_database,
    get_artists_by_chart_table,
)
from .country_detector import search_country
from .genre_detector import search_artist_genre

# ============================================================================
# LOGGING SETUP
# ============================================================================
logger = setup_logging()

# ============================================================================
# CONSTANTS
# ============================================================================
_PLACEHOLDER_UNKNOWN = "Unknown"
_UNRESOLVED_VALUES = {"", "Unknown", "N/A", "None"}
_PROGRESS_INTERVAL = 10


# ============================================================================
# VALUE HELPERS
# ============================================================================
def _is_resolved(value: Optional[str]) -> bool:
    """
    Return True when a stored or resolved value is usable metadata.

    Parameters
    ----------
    value : str or None
        Country or macro-genre value.

    Returns
    -------
    bool
        False for `None`, empty strings, `"Unknown"`, `"N/A"` and `"None"`;
        True otherwise.

    Notes
    -----
    The artist database uses `"Unknown"` as its placeholder. AI clients can
    also return `"N/A"` or the string `"None"` as text, so all of them are
    treated as unresolved to avoid persisting junk.
    """
    return bool(value) and value not in _UNRESOLVED_VALUES


# ============================================================================
# ARTIST RESOLUTION
# ============================================================================
def _resolve_artist(
    artist: str,
    db_country: Optional[str],
    db_genre: Optional[str],
) -> Tuple[Optional[str], Optional[str], str, bool, bool]:
    """
    Resolve the missing metadata of a single artist.

    Parameters
    ----------
    artist : str
        Artist name.
    db_country : str or None
        Country already stored in the artist database.
    db_genre : str or None
        Macro-genre already stored in the artist database.

    Returns
    -------
    tuple
        `(country, genre, source, found_country, found_genre)` where
        `country`/`genre` are the final usable values (or None), `source` is
        a combined human-readable attribution string, and the two booleans
        indicate whether this run found a value that was missing before.

    Notes
    -----
    - Structured/AI lookups are invoked **only** for the fields that are not
      already resolved.
    - The genre lookup receives the best country available at that point
      (stored or newly resolved), which improves the country-specific genre
      voting rules.
    - A source label is only appended when it reports success; "Not found"
      and "Genre not found" are filtered out.
    """
    country = db_country if _is_resolved(db_country) else None
    genre = db_genre if _is_resolved(db_genre) else None

    source_parts = []
    found_country = False
    found_genre = False

    if country is None:
        resolved_country, country_source = search_country(artist)
        if _is_resolved(resolved_country):
            country = resolved_country
            found_country = True
            if country_source and country_source != "Not found":
                source_parts.append(country_source)

    if genre is None:
        resolved_genre, genre_source = search_artist_genre(artist, country)
        if _is_resolved(resolved_genre):
            genre = resolved_genre
            found_genre = True
            if genre_source and genre_source != "Genre not found":
                source_parts.append(genre_source)

    return country, genre, " | ".join(source_parts), found_country, found_genre


# ============================================================================
# MAIN FUNCTION
# ============================================================================
def main() -> None:
    """Main execution function for the artist database builder."""
    logger.info("=" * 80)
    logger.info("🎵 Artist Country + Genre Detection System - MULTI-COUNTRY MODE")
    logger.info(f"📁 Chart DB directory: {CHARTS_DB_DIR}")
    logger.info(f"💾 Artist DB path: {ARTIST_DB_PATH}")
    logger.info("=" * 80)

    # Ensure the artist table exists (and migrate it when needed).
    create_database()

    # Find the latest chart database produced by the downloader.
    chart_db = get_latest_chart_database()
    if not chart_db:
        logger.error("❌ Could not obtain chart database. Aborting.")
        sys.exit(1)

    # Enumerate artists per chart table (global + every country chart).
    artists_by_table = get_artists_by_chart_table(chart_db)
    if not artists_by_table:
        logger.error("❌ No artists found in the chart database.")
        sys.exit(1)

    all_artists: Set[str] = set()
    for table_artists in artists_by_table.values():
        all_artists.update(table_artists)

    total_unique = len(all_artists)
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
            if artist in seen_in_run:
                duplicates_skipped += 1
                table_duplicates += 1
                logger.debug(
                    f"  ⏭️ {artist} (already processed in this run)"
                )
                continue

            seen_in_run.add(artist)
            processed_total += 1

            exists, db_country, db_genre = artist_in_database(artist)
            has_country = _is_resolved(db_country)
            has_genre = _is_resolved(db_genre)

            # --- Complete artist: no work needed ---
            if exists and has_country and has_genre:
                logger.info(f"  ✅ {artist} → {db_country} | {db_genre}")
                in_db_complete += 1
                table_complete += 1
            else:
                if exists:
                    logger.info(
                        f"  🔍 {artist} (in DB - Country: "
                        f"{db_country or '?'} | Genre: {db_genre or '?'}, "
                        f"searching missing info...)"
                    )
                else:
                    logger.info(f"  🔍 {artist} (new, searching...)")

                country, genre, source, found_country, found_genre = (
                    _resolve_artist(artist, db_country, db_genre)
                )

                insert_artist(
                    artist,
                    country or _PLACEHOLDER_UNKNOWN,
                    genre,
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


# ==============================================================================
# SCRIPT ENTRY POINT
# ==============================================================================
if __name__ == "__main__":
    main()
