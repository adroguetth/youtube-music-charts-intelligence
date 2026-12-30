"""
Calculations
============================================================================
Pure aggregations for the KPI cards and future pages. The frame arrives
normalised by utils.extractor, so every function reads the logical column
names declared in config.schema; physical renames never reach this module.

Features
--------
- One function per metric (songs, artists, countries, genres, views, likes,
  comments and averages).
- calculate_engagement(): derived likes/views rate on a copy.
- continent_distribution(): top continents plus an aggregated Other tail.
- genre_distribution(): top genres plus an aggregated Other tail, with each
  genre's dominant scene.
- language_distribution(): top audio languages plus an aggregated Other tail.
- genre_engagement(): genre ranking by mean engagement rate.
- top_countries(): country ranking by chart entries.
- channel_type_stats(): song count and average views by channel type.
- top_songs(): top entries by views with optional engagement, country and genre.
- top_songs_by_engagement(): top entries by engagement rate.
- full_chart_data(): every entry sorted by rank with the full-table columns.
- scene_view_share(): share of views by market scene group.
- view_concentration(): top 1, ranks 2-10 and rest share of views.
- tenure_distribution(): songs and views by weeks-on-chart bucket.
- engagement_quality(): valid engagement and comment intensity metrics.
- artist_collaboration_stats(): solo vs 2+ artists from artist_count.
- internationalization_share(): domestic vs international artist views.
- granular_genre_share(): top detailed genres plus Other by view share.
- raw_scene_share(): top raw genre_scene values plus Other by view share.
- brazil_core_stats(): Brazilian core genres share and average views.
- video_type_stats(): average views and entry counts by video format.
- collaboration_stats(): solo vs collaboration average metrics.
- chart_longevity(): rank/periods/views frame for the longevity scatter.
- metrics(): stable two-column frame consumed by components/kpis.py.
- get_summary_metrics(): optional dictionary with the full summary set.

Dependencies
------------
- Internal: config.constants, config.scenes, config.schema.
- External: numpy, pandas.
- Downstream: app.py, pages/*, components/kpis.py, components/charts.py,
  components/tables.py.

Requirements
------------
- numpy.
- pandas.

Notes
-----
- The extractor renames physical columns to logical names. COL maps each
  logical key to itself, so calculations never depend on physical names.
- Optional columns (likes, comments, artist_country, macro_genre, is_official,
  is_lyric, is_live) are guarded by the assemblers. Direct metric helpers
  assume their column is present.
- calculate_engagement() returns a copy: the cached DataFrame is never
  mutated.
- continent_distribution() keeps the buckets needed to reach the threshold
  and merges the rest into CONTINENT_OTHER; it also works on a copy.
- genre_distribution() applies the same cumulative cutoff to macro_genre and
  uses GENRE_OTHER for the aggregated tail; merge_tail=False keeps every
  genre so market scene colors stay visible, and min_count folds genres below
  the threshold (5 songs in app.py) into GENRE_OTHER. Each genre carries its
  dominant genre_scene.
- language_distribution() applies the same cumulative cutoff to audio_language,
  folds missing, blank or existing Other values into LANGUAGE_OTHER, and maps
  ISO codes to readable names through LANGUAGE_MAP.
- genre_engagement() computes engagement on a copy, folds missing or blank
  genres into GENRE_OTHER, and returns the top n by mean rate.
- top_songs() sorts a copy by views and appends engagement, country and genre
  only when their optional source columns are present, so the table renderer
  can skip absent optional columns.
- top_songs_by_engagement() reuses top_songs() and re-ranks the full frame by
  engagement; it requires likes and keeps the optional country/genre columns.
- collaboration_stats() classifies is_collab values other than 1 as solo,
  computes engagement on a copy and returns solo before collaboration.
- chart_longevity() keeps only rank, periods_on_chart, views, song and artist,
  coerces the numeric columns and drops rows without a usable position.
- video_type_stats() applies an explicit official > lyric > live > other
  precedence and treats missing flag columns as false. The output keys are
  logical identifiers; charts resolve their visible labels through i18n.
- channel_type_stats() drops missing or blank channel types and ranks the
  remaining categories by song count.
- No Streamlit, no formatting and no caching here.
- total_songs() counts chart entries. With a single weekly file that is one
  row per song; with a multi-week range it counts appearances, not unique
  songs.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import numpy as np
import pandas as pd

from config.constants import (
    CHANNEL_TYPE_AVG_VIEWS_COLUMN,
    CHANNEL_TYPE_COLUMN,
    COLLAB_AVG_ENGAGEMENT_COLUMN,
    COLLAB_AVG_VIEWS_COLUMN,
    COLLAB_COLLAB,
    COLLAB_SOLO,
    COLLAB_TYPE_COLUMN,
    CONTINENT_COLUMN,
    BRAZIL_CORE_GENRES,
    CONTINENT_OTHER,
    CONTINENT_THRESHOLD,
    CONTINENTS,
    COUNTRY_COLUMN,
    GENRE_OTHER,
    GENRE_SCENE_COLUMN,
    GENRE_THRESHOLD,
    INSIGHT_BUCKET_COLUMN,
    INSIGHT_COMMENTS_PER_1K,
    INSIGHT_CORE_AVG_VIEWS,
    INSIGHT_CORE_SONGS,
    INSIGHT_CORE_VIEW_SHARE,
    INSIGHT_DOMESTIC,
    INSIGHT_GROUP_BLUE,
    INSIGHT_GROUP_COLUMN,
    INSIGHT_GROUP_OTHER,
    INSIGHT_GROUP_RED,
    INSIGHT_INTERNATIONAL,
    INSIGHT_METRIC_COLUMN,
    INSIGHT_MULTI_ARTIST,
    INSIGHT_REST,
    INSIGHT_SHARE_COLUMN,
    INSIGHT_SOLO,
    INSIGHT_TOP1,
    INSIGHT_TOP2_10,
    INSIGHT_TOP_GENRES,
    INSIGHT_TOP_SCENES,
    INSIGHT_VALID_ENGAGEMENT,
    INSIGHT_VALUE_COLUMN,
    INSIGHT_VIEWS_COLUMN,
    LANGUAGE_COLUMN,
    MARKET_COUNTRIES,
    LANGUAGE_MAP,
    LANGUAGE_OTHER,
    LANGUAGE_THRESHOLD,
    TENURE_BUCKETS,
    TOTAL_SONGS_COLUMN,
    VIDEO_TYPE_AVG_VIEWS_COLUMN,
    VIDEO_TYPE_COLUMN,
    VIDEO_TYPE_LIVE,
    VIDEO_TYPE_LYRIC,
    VIDEO_TYPE_OFFICIAL,
    VIDEO_TYPE_OTHER,
    VIDEO_TYPE_TOTAL_COLUMN,
)
from config import scenes
from config.schema import PRIMARY_TABLE, TABLES


# ============================================================================
# COLUMNS
# ============================================================================
# The extractor normalises physical names to logical names, so calculations
# read the logical keys of the schema mapping, never its physical values.
COL = {name: name for name in TABLES[PRIMARY_TABLE]}

# Derived column owned by this module; it is not part of the database schema.
ENGAGEMENT_COLUMN = "engagement"

# Contract of the continent frame shared with components/charts.py.
CONTINENT_DISTRIBUTION_COLUMNS = [CONTINENT_COLUMN, TOTAL_SONGS_COLUMN]

# Contract of the genre frame shared with components/charts.py. The scene
# column carries the dominant genre_scene of each genre for scene coloring.
GENRE_DISTRIBUTION_COLUMNS = [
    COL["macro_genre"],
    TOTAL_SONGS_COLUMN,
    GENRE_SCENE_COLUMN,
]

# Contract of the language frame shared with components/charts.py.
LANGUAGE_DISTRIBUTION_COLUMNS = [LANGUAGE_COLUMN, TOTAL_SONGS_COLUMN]

# Contract of the genre engagement frame shared with components/charts.py.
GENRE_ENGAGEMENT_COLUMNS = [
    COL["macro_genre"],
    ENGAGEMENT_COLUMN,
    TOTAL_SONGS_COLUMN,
]

# Contract of the engagement ranking frame shared with components/tables.py.
TOP_ENGAGEMENT_COLUMNS = [
    COL["rank"],
    COL["song"],
    COL["artist"],
    ENGAGEMENT_COLUMN,
    COL["views"],
    COL["likes"],
]

# Base contract of the full chart frame shared with components/tables.py.
# Optional columns are appended by full_chart_data() when the archive has them.
FULL_CHART_COLUMNS = [
    COL["rank"],
    COL["song"],
    COL["artist"],
    COL["views"],
]

# Contract of the collaboration frame shared with components/charts.py.
COLLABORATION_COLUMNS = [
    COLLAB_TYPE_COLUMN,
    COLLAB_AVG_VIEWS_COLUMN,
    COLLAB_AVG_ENGAGEMENT_COLUMN,
]

# Contract of the channel type frame shared with components/charts.py.
CHANNEL_TYPE_COLUMNS = [
    CHANNEL_TYPE_COLUMN,
    TOTAL_SONGS_COLUMN,
    CHANNEL_TYPE_AVG_VIEWS_COLUMN,
]

# Contract of the longevity scatter frame shared with components/charts.py.
LONGEVITY_COLUMNS = [
    COL["rank"],
    COL["periods_on_chart"],
    COL["views"],
    COL["song"],
    COL["artist"],
]

# Case-insensitive country lookup built once so _get_continent() stays O(1).
_COUNTRY_TO_CONTINENT = {
    country.casefold(): continent
    for continent, countries in CONTINENTS.items()
    for country in countries
}


# ============================================================================
# KPI METRICS
# ============================================================================
def total_songs(df: pd.DataFrame) -> int:
    """Return the number of chart entries in ``df``."""
    return int(len(df))


def unique_artists(df: pd.DataFrame) -> int:
    """Return the number of unique billing artist strings."""
    return int(df[COL["artist"]].nunique())


def unique_countries(df: pd.DataFrame) -> int:
    """Return the number of unique artist countries."""
    return int(df[COL["artist_country"]].nunique())


def unique_genres(df: pd.DataFrame) -> int:
    """Return the number of unique macro genres."""
    return int(df[COL["macro_genre"]].nunique())


def total_views(df: pd.DataFrame) -> int:
    """Return the sum of weekly views."""
    return int(df[COL["views"]].sum())


def total_likes(df: pd.DataFrame) -> int:
    """Return the sum of likes."""
    return int(df[COL["likes"]].sum())


def total_comments(df: pd.DataFrame) -> int:
    """Return the sum of comments."""
    return int(df[COL["comments"]].sum())


def avg_views(df: pd.DataFrame) -> float:
    """Return the mean weekly views per entry, or 0.0 when empty."""
    if len(df) == 0:
        return 0.0
    return float(df[COL["views"]].mean())


# ============================================================================
# DERIVED METRICS
# ============================================================================
def calculate_engagement(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return a copy of ``df`` with the engagement rate as a new column.

    Engagement is ``likes / views * 100`` rounded to two decimals; entries
    with zero views get 0.0 instead of a division error.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame with the ``views`` and ``likes`` columns.

    Returns
    -------
    pandas.DataFrame
        Copy of ``df`` with the derived ``engagement`` column.
    """
    frame = df.copy()
    views = frame[COL["views"]]
    likes = frame[COL["likes"]]
    frame[ENGAGEMENT_COLUMN] = np.where(
        views > 0,
        (likes / views * 100).round(2),
        0.0,
    )
    return frame


# ============================================================================
# DISTRIBUTION HELPERS
# ============================================================================
def _with_other_tail(
    stats: pd.DataFrame,
    label_column: str,
    threshold: float,
    other_label: str,
    other_count: int = 0,
) -> pd.DataFrame:
    """
    Keep the buckets that cover ``threshold`` and merge the rest.

    ``stats`` must be sorted descending by TOTAL_SONGS_COLUMN and must not
    contain ``other_label``. ``other_count`` is a pre-aggregated bucket that
    always belongs to the tail: it is included in the cumulative denominator
    and added to the merged Other row. The merged Other row, when present, is
    appended last.
    """
    columns = [label_column, TOTAL_SONGS_COLUMN]
    total = int(stats[TOTAL_SONGS_COLUMN].sum()) + int(other_count)
    if total <= 0:
        return stats[columns]

    cumulative = stats[TOTAL_SONGS_COLUMN].cumsum() / total
    cutoff = np.searchsorted(cumulative.to_numpy(), threshold) + 1
    cutoff = min(max(cutoff, 1), len(stats))

    top = stats.iloc[:cutoff].copy()
    tail = int(stats.iloc[cutoff:][TOTAL_SONGS_COLUMN].sum()) + int(other_count)
    if tail:
        top = pd.concat(
            [
                top,
                pd.DataFrame(
                    [{label_column: other_label, TOTAL_SONGS_COLUMN: tail}]
                ),
            ],
            ignore_index=True,
        )
    return top[columns]


def _language_name(code) -> str:
    """
    Return the readable name for an ISO 639-1 language code.

    Matching is case-insensitive and ignores surrounding whitespace. The
    Other sentinel and any unmapped code are returned unchanged, so the chart
    can still translate or display them.
    """
    value = str(code).strip()
    return LANGUAGE_MAP.get(value.upper(), value)


# ============================================================================
# CONTINENT AGGREGATIONS
# ============================================================================
def _get_continent(country: str) -> str:
    """
    Return the continent bucket for ``country``.

    Matching is case-insensitive and ignores surrounding whitespace. Missing,
    non-string or unmapped values fall into CONTINENT_OTHER.
    """
    if not isinstance(country, str):
        return CONTINENT_OTHER
    return _COUNTRY_TO_CONTINENT.get(
        country.strip().casefold(),
        CONTINENT_OTHER,
    )


def continent_distribution(
    df: pd.DataFrame,
    threshold: float = CONTINENT_THRESHOLD,
) -> pd.DataFrame:
    """
    Count chart entries per continent, merging the tail into "other".

    Known continents are sorted descending by song count. The smallest are
    merged into CONTINENT_OTHER once the cumulative share reaches
    ``threshold``; the bucket that crosses the threshold is kept. Unmapped
    countries always belong to the Other tail, which is appended last when it
    has entries.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). May be empty or lack the
        optional artist_country column.
    threshold : float, optional
        Cumulative share kept as individual slices, by default 0.80.

    Returns
    -------
    pandas.DataFrame
        Columns CONTINENT_COLUMN and TOTAL_SONGS_COLUMN. Top buckets are
        sorted descending; the aggregated Other row, when present, is last.
        Empty with the same columns when there is nothing to aggregate.
    """
    if df.empty or COL["artist_country"] not in df.columns:
        return pd.DataFrame(columns=CONTINENT_DISTRIBUTION_COLUMNS)
    frame = df.copy()
    frame[CONTINENT_COLUMN] = frame[COL["artist_country"]].apply(_get_continent)
    other_mask = frame[CONTINENT_COLUMN] == CONTINENT_OTHER
    other_count = int(frame.loc[other_mask, COL["song"]].count())
    stats = (
        frame.loc[~other_mask]
        .groupby(CONTINENT_COLUMN)[COL["song"]]
        .count()
        .reset_index(name=TOTAL_SONGS_COLUMN)
        .sort_values(TOTAL_SONGS_COLUMN, ascending=False, kind="stable")
        .reset_index(drop=True)
    )
    return _with_other_tail(
        stats,
        CONTINENT_COLUMN,
        threshold,
        CONTINENT_OTHER,
        other_count,
    )


# ============================================================================
# GENRE AGGREGATIONS
# ============================================================================
def _dominant_genre_scenes(frame: pd.DataFrame) -> dict:
    """Return the most frequent genre_scene for each macro_genre."""
    if frame.empty or COL["genre_scene"] not in frame.columns:
        return {}
    scenes = (
        frame[COL["genre_scene"]]
        .astype("object")
        .fillna("")
        .astype(str)
        .str.strip()
    )
    counts = (
        frame.assign(_scene=scenes)
        .groupby([COL["macro_genre"], "_scene"])[COL["song"]]
        .count()
        .reset_index(name="_count")
        .sort_values(
            ["_count", "_scene"],
            ascending=[False, True],
            kind="stable",
        )
    )
    dominant = counts.drop_duplicates(COL["macro_genre"])
    return dict(
        zip(dominant[COL["macro_genre"]], dominant["_scene"])
    )


def genre_distribution(
    df: pd.DataFrame,
    threshold: float = GENRE_THRESHOLD,
    *,
    merge_tail: bool = True,
    min_count: int = 0,
) -> pd.DataFrame:
    """
    Count chart entries per macro genre, optionally merging the tail.

    Genres are sorted descending by song count. Genres below ``min_count``
    songs are always merged into GENRE_OTHER, together with missing genres
    and any existing "Other" bucket. When ``merge_tail`` is True, the
    smallest remaining genres are also merged into GENRE_OTHER once the
    cumulative share reaches ``threshold``; the bucket that crosses the
    threshold is kept. When ``merge_tail`` is False every genre at or above
    ``min_count`` stays as its own block. The Other tail is appended last
    when it has entries. Each kept genre carries its dominant genre_scene,
    and the Other row carries an empty scene.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). May be empty or lack the
        optional macro_genre and genre_scene columns.
    threshold : float, optional
        Cumulative share kept as individual blocks when ``merge_tail`` is
        True, by default 0.80.
    merge_tail : bool, optional
        Merge the small-genre tail into GENRE_OTHER when True, or keep all
        genres at or above ``min_count`` when False, by default True.
    min_count : int, optional
        Minimum songs for a genre to keep its own block; genres below it
        are folded into GENRE_OTHER, by default 0 (no minimum).

    Returns
    -------
    pandas.DataFrame
        Columns ``macro_genre``, TOTAL_SONGS_COLUMN and
        GENRE_SCENE_COLUMN. Top genres are sorted descending; the aggregated
        Other row, when present, is last. Empty with the same columns when
        there is nothing to aggregate.
    """
    if df.empty or COL["macro_genre"] not in df.columns:
        return pd.DataFrame(columns=GENRE_DISTRIBUTION_COLUMNS)
    frame = df.copy()
    genres = frame[COL["macro_genre"]].astype("object").fillna(GENRE_OTHER)
    other_mask = (
        genres.astype(str).str.strip().str.casefold() == GENRE_OTHER
    )
    frame[COL["macro_genre"]] = genres
    other_count = int(frame.loc[other_mask, COL["song"]].count())
    valid = frame.loc[~other_mask]
    stats = (
        valid.groupby(COL["macro_genre"])[COL["song"]]
        .count()
        .reset_index(name=TOTAL_SONGS_COLUMN)
        .sort_values(TOTAL_SONGS_COLUMN, ascending=False, kind="stable")
        .reset_index(drop=True)
    )
    dominant = _dominant_genre_scenes(valid)
    if min_count > 0:
        small_mask = stats[TOTAL_SONGS_COLUMN] < min_count
        other_count += int(
            stats.loc[small_mask, TOTAL_SONGS_COLUMN].sum()
        )
        stats = stats.loc[~small_mask].reset_index(drop=True)
    if merge_tail:
        stats = _with_other_tail(
            stats,
            COL["macro_genre"],
            threshold,
            GENRE_OTHER,
            other_count,
        )
    elif other_count:
        stats = pd.concat(
            [
                stats,
                pd.DataFrame(
                    [
                        {
                            COL["macro_genre"]: GENRE_OTHER,
                            TOTAL_SONGS_COLUMN: other_count,
                        }
                    ]
                ),
            ],
            ignore_index=True,
        )

    scene_values = []
    for genre in stats[COL["macro_genre"]]:
        key = str(genre).strip().casefold()
        scene_values.append(
            "" if key == GENRE_OTHER else dominant.get(genre, "")
        )
    stats[GENRE_SCENE_COLUMN] = scene_values
    return stats[GENRE_DISTRIBUTION_COLUMNS]


def language_distribution(
    df: pd.DataFrame,
    threshold: float = LANGUAGE_THRESHOLD,
) -> pd.DataFrame:
    """
    Count chart entries per audio language, merging the tail into Other.

    Missing or blank audio_language values are folded into LANGUAGE_OTHER so
    the chart accounts for every row. Existing Other values are normalized
    into the same tail. Languages are sorted descending by song count and the
    smallest are merged once the cumulative share reaches ``threshold``; the
    bucket that crosses the threshold is kept. ISO codes are then replaced by
    their readable name through LANGUAGE_MAP, keeping unmapped codes as-is.
    The Other row is appended last.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). May be empty or lack the
        optional audio_language column.
    threshold : float, optional
        Cumulative share kept as individual slices, by default 0.80.

    Returns
    -------
    pandas.DataFrame
        Columns language and TOTAL_SONGS_COLUMN. Top languages are sorted
        descending and carry their readable name; the aggregated Other row,
        when present, is last. Empty with the same columns when there is
        nothing to aggregate.
    """
    if df.empty or COL["audio_language"] not in df.columns:
        return pd.DataFrame(columns=LANGUAGE_DISTRIBUTION_COLUMNS)

    frame = df.copy()
    languages = frame[COL["audio_language"]].astype("object").fillna(
        LANGUAGE_OTHER
    )
    languages = languages.where(
        languages.astype(str).str.strip() != "",
        LANGUAGE_OTHER,
    )
    languages = languages.mask(
        languages.astype(str).str.strip().str.casefold() == LANGUAGE_OTHER,
        LANGUAGE_OTHER,
    )
    frame[LANGUAGE_COLUMN] = languages
    other_mask = (
        frame[LANGUAGE_COLUMN].astype(str).str.strip().str.casefold()
        == LANGUAGE_OTHER
    )
    other_count = int(frame.loc[other_mask, COL["song"]].count())
    stats = (
        frame.loc[~other_mask]
        .groupby(LANGUAGE_COLUMN)[COL["song"]]
        .count()
        .reset_index(name=TOTAL_SONGS_COLUMN)
        .sort_values(TOTAL_SONGS_COLUMN, ascending=False, kind="stable")
        .reset_index(drop=True)
    )
    stats = _with_other_tail(
        stats,
        LANGUAGE_COLUMN,
        threshold,
        LANGUAGE_OTHER,
        other_count,
    )
    if stats.empty:
        return stats
    stats = stats.copy()
    stats[LANGUAGE_COLUMN] = stats[LANGUAGE_COLUMN].apply(_language_name)
    return stats


def genre_engagement(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """
    Return the ``n`` genres with the highest mean engagement rate.

    Engagement is likes/views*100, computed on a copy by
    calculate_engagement(). Missing or blank genres are folded into
    GENRE_OTHER so the ranking does not silently drop them. The frame is
    sorted descending by engagement and cut to ``n``.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). May be empty or lack the
        optional macro_genre and likes columns.
    n : int, optional
        Maximum number of genres to return, by default 10. Values less than
        or equal to zero return an empty frame.

    Returns
    -------
    pandas.DataFrame
        Columns macro_genre, engagement and total_songs. Empty with the same
        columns when engagement cannot be computed.
    """
    if (
        df.empty
        or n <= 0
        or COL["macro_genre"] not in df.columns
        or COL["likes"] not in df.columns
    ):
        return pd.DataFrame(columns=GENRE_ENGAGEMENT_COLUMNS)

    frame = calculate_engagement(df)
    genres = frame[COL["macro_genre"]].astype("object").fillna(GENRE_OTHER)
    genres = genres.where(
        genres.astype(str).str.strip() != "",
        GENRE_OTHER,
    )
    genres = genres.mask(
        genres.astype(str).str.strip().str.casefold() == GENRE_OTHER,
        GENRE_OTHER,
    )
    frame[COL["macro_genre"]] = genres
    frame[ENGAGEMENT_COLUMN] = frame[ENGAGEMENT_COLUMN].fillna(0.0)

    stats = (
        frame.groupby(COL["macro_genre"])
        .agg(
            **{
                ENGAGEMENT_COLUMN: (ENGAGEMENT_COLUMN, "mean"),
                TOTAL_SONGS_COLUMN: (COL["song"], "count"),
            }
        )
        .reset_index()
        .sort_values(ENGAGEMENT_COLUMN, ascending=False, kind="stable")
        .head(n)
        .reset_index(drop=True)
    )
    return stats[GENRE_ENGAGEMENT_COLUMNS]


# ============================================================================
# COUNTRY RANKINGS
# ============================================================================
def top_countries(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """
    Return the ``n`` countries with the most chart entries.

    Rows with a missing or blank artist country are ignored because they
    cannot be attributed to a country. Ties keep the country name order
    produced by groupby, matching the stable sort used by the distribution
    helpers.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). May be empty or lack the
        optional artist_country column.
    n : int, optional
        Maximum number of countries to return, by default 10. Values less
        than or equal to zero return an empty frame.

    Returns
    -------
    pandas.DataFrame
        Columns COUNTRY_COLUMN and TOTAL_SONGS_COLUMN, sorted descending by
        song count. Empty with the same columns when there is nothing to
        rank.
    """
    columns = [COUNTRY_COLUMN, TOTAL_SONGS_COLUMN]
    if df.empty or n <= 0 or COL["artist_country"] not in df.columns:
        return pd.DataFrame(columns=columns)

    frame = df.copy()
    countries = frame[COL["artist_country"]]
    countries = countries.where(
        countries.notna()
        & (countries.astype(str).str.strip() != "")
    )
    frame[COUNTRY_COLUMN] = countries
    stats = (
        frame.dropna(subset=[COUNTRY_COLUMN])
        .groupby(COUNTRY_COLUMN)[COL["song"]]
        .count()
        .reset_index(name=TOTAL_SONGS_COLUMN)
        .sort_values(TOTAL_SONGS_COLUMN, ascending=False, kind="stable")
        .head(n)
        .reset_index(drop=True)
    )
    return stats[columns]


# ============================================================================
# CHANNEL TYPE AGGREGATIONS
# ============================================================================
def channel_type_stats(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """
    Return the ``n`` channel types with the most chart entries.

    Missing or blank channel types are ignored because they cannot be
    attributed to a channel category. Ties keep the category order produced
    by groupby.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). May be empty or lack the
        optional channel_type column.
    n : int, optional
        Maximum number of channel types to return, by default 10. Values
        less than or equal to zero return an empty frame.

    Returns
    -------
    pandas.DataFrame
        Columns channel_type, total_songs and avg_views, sorted descending by
        song count. Empty with the same columns when there is nothing to
        aggregate.
    """
    if (
        df.empty
        or n <= 0
        or COL["channel_type"] not in df.columns
    ):
        return pd.DataFrame(columns=CHANNEL_TYPE_COLUMNS)

    frame = df.copy()
    channel_types = frame[COL["channel_type"]]
    channel_types = channel_types.where(
        channel_types.notna()
        & (channel_types.astype(str).str.strip() != "")
    )
    frame[CHANNEL_TYPE_COLUMN] = channel_types
    stats = (
        frame.dropna(subset=[CHANNEL_TYPE_COLUMN])
        .groupby(CHANNEL_TYPE_COLUMN)
        .agg(
            **{
                TOTAL_SONGS_COLUMN: (COL["song"], "count"),
                CHANNEL_TYPE_AVG_VIEWS_COLUMN: (COL["views"], "mean"),
            }
        )
        .reset_index()
        .sort_values(TOTAL_SONGS_COLUMN, ascending=False, kind="stable")
        .head(n)
        .reset_index(drop=True)
    )
    return stats[CHANNEL_TYPE_COLUMNS]


# ============================================================================
# SONG RANKINGS
# ============================================================================
def top_songs(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """
    Return the ``n`` chart entries with the most weekly views.

    The frame always contains rank, song, artist and views. Likes and the
    derived engagement rate are appended only when the optional likes column
    is present; artist_country and macro_genre are appended only when those
    optional columns are present. The renderer uses the available columns to
    build the table, so a lean database still works.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). May be empty or lack the
        optional likes, artist_country and macro_genre columns.
    n : int, optional
        Maximum number of entries to return, by default 10. Values less than
        or equal to zero return an empty frame.

    Returns
    -------
    pandas.DataFrame
        Selected entries sorted descending by views. The index is reset and
        engagement rates are filled with 0.0 when likes is present. Empty with
        the base columns when there is nothing to rank.
    """
    columns = [COL["rank"], COL["song"], COL["artist"], COL["views"]]
    if df.empty or n <= 0:
        return pd.DataFrame(columns=columns)

    has_likes = COL["likes"] in df.columns
    has_country = COL["artist_country"] in df.columns
    has_genre = COL["macro_genre"] in df.columns
    frame = calculate_engagement(df) if has_likes else df.copy()

    if has_likes:
        columns.extend([COL["likes"], ENGAGEMENT_COLUMN])
        frame[ENGAGEMENT_COLUMN] = frame[ENGAGEMENT_COLUMN].fillna(0.0)
    if has_country:
        columns.append(COL["artist_country"])
    if has_genre:
        columns.append(COL["macro_genre"])

    return (
        frame[columns]
        .sort_values(COL["views"], ascending=False, kind="stable")
        .head(n)
        .reset_index(drop=True)
    )


def top_songs_by_engagement(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """
    Return the ``n`` chart entries with the highest engagement rate.

    The frame reuses top_songs() so optional country and genre columns keep
    their existing contract, then re-ranks the full frame by engagement. The
    engagement column is placed immediately after artist so the table exposes
    the ranking metric first.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). May be empty or lack the
        optional likes, artist_country and macro_genre columns.
    n : int, optional
        Maximum number of entries to return, by default 10. Values less than
        or equal to zero return an empty frame.

    Returns
    -------
    pandas.DataFrame
        Columns rank, song, artist, engagement, views and likes, plus optional
        artist_country and macro_genre. Empty with the base columns when
        engagement cannot be computed.
    """
    if df.empty or n <= 0 or COL["likes"] not in df.columns:
        return pd.DataFrame(columns=TOP_ENGAGEMENT_COLUMNS)

    frame = top_songs(df, n=len(df))
    columns = list(TOP_ENGAGEMENT_COLUMNS)
    for optional in (COL["artist_country"], COL["macro_genre"]):
        if optional in frame.columns:
            columns.append(optional)

    return (
        frame.sort_values(
            ENGAGEMENT_COLUMN,
            ascending=False,
            kind="stable",
        )
        .head(n)
        .loc[:, columns]
        .reset_index(drop=True)
    )


def full_chart_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return every chart entry with the columns used by the full data table.

    The frame always contains rank, song, artist, views and video_type. Likes
    and the derived engagement rate are appended only when the optional likes
    column is present; artist_country, macro_genre and periods_on_chart are
    appended only when those optional columns exist. Video format follows the
    same precedence as video_type_stats(): official, lyric, live and finally
    other. Rows are sorted ascending by rank so the table starts at position 1.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). May be empty or lack the
        optional likes, artist_country, macro_genre, periods_on_chart and
        video flag columns.

    Returns
    -------
    pandas.DataFrame
        All entries sorted ascending by rank with the index reset. Empty with
        the base columns when there is nothing to show.
    """
    columns = list(FULL_CHART_COLUMNS)
    if df.empty:
        return pd.DataFrame(columns=columns)

    has_likes = COL["likes"] in df.columns
    has_country = COL["artist_country"] in df.columns
    has_genre = COL["macro_genre"] in df.columns
    has_periods = COL["periods_on_chart"] in df.columns

    frame = calculate_engagement(df) if has_likes else df.copy()

    if has_likes:
        frame[ENGAGEMENT_COLUMN] = frame[ENGAGEMENT_COLUMN].fillna(0.0)
        columns.extend([COL["likes"], ENGAGEMENT_COLUMN])
    if has_country:
        columns.append(COL["artist_country"])
    if has_genre:
        columns.append(COL["macro_genre"])

    conditions = []
    choices = []
    for video_type, logical_column in (
        (VIDEO_TYPE_OFFICIAL, COL["is_official"]),
        (VIDEO_TYPE_LYRIC, COL["is_lyric"]),
        (VIDEO_TYPE_LIVE, COL["is_live"]),
    ):
        if logical_column in frame.columns:
            flag = pd.to_numeric(frame[logical_column], errors="coerce")
            conditions.append(flag.eq(1))
            choices.append(video_type)

    if conditions:
        frame[VIDEO_TYPE_COLUMN] = np.select(
            conditions,
            choices,
            default=VIDEO_TYPE_OTHER,
        )
    else:
        frame[VIDEO_TYPE_COLUMN] = VIDEO_TYPE_OTHER
    columns.append(VIDEO_TYPE_COLUMN)

    if has_periods:
        columns.append(COL["periods_on_chart"])

    return (
        frame[columns]
        .sort_values(COL["rank"], ascending=True, kind="stable")
        .reset_index(drop=True)
    )


# ============================================================================
# VIDEO TYPE AGGREGATIONS
# ============================================================================
def video_type_stats(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate chart entries by video format.

    Classification follows an explicit precedence: official, lyric, live and
    finally other. Missing optional flag columns are treated as false, so a
    partial archive still aggregates. Rows with no matching flag fall into
    VIDEO_TYPE_OTHER.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). May be empty or lack the
        optional is_official, is_lyric and is_live columns.

    Returns
    -------
    pandas.DataFrame
        Columns VIDEO_TYPE_COLUMN, VIDEO_TYPE_TOTAL_COLUMN and
        VIDEO_TYPE_AVG_VIEWS_COLUMN, sorted descending by average views.
        Empty with the same columns when there is nothing to aggregate.
    """
    columns = [
        VIDEO_TYPE_COLUMN,
        VIDEO_TYPE_TOTAL_COLUMN,
        VIDEO_TYPE_AVG_VIEWS_COLUMN,
    ]
    if df.empty:
        return pd.DataFrame(columns=columns)

    frame = df.copy()
    conditions = []
    choices = []
    for video_type, logical_column in (
        (VIDEO_TYPE_OFFICIAL, COL["is_official"]),
        (VIDEO_TYPE_LYRIC, COL["is_lyric"]),
        (VIDEO_TYPE_LIVE, COL["is_live"]),
    ):
        if logical_column in frame.columns:
            flag = pd.to_numeric(frame[logical_column], errors="coerce")
            conditions.append(flag.eq(1))
            choices.append(video_type)

    if conditions:
        frame[VIDEO_TYPE_COLUMN] = np.select(
            conditions,
            choices,
            default=VIDEO_TYPE_OTHER,
        )
    else:
        frame[VIDEO_TYPE_COLUMN] = VIDEO_TYPE_OTHER

    stats = (
        frame.groupby(VIDEO_TYPE_COLUMN)
        .agg(
            **{
                VIDEO_TYPE_TOTAL_COLUMN: (COL["song"], "count"),
                VIDEO_TYPE_AVG_VIEWS_COLUMN: (COL["views"], "mean"),
            }
        )
        .reset_index()
        .sort_values(
            VIDEO_TYPE_AVG_VIEWS_COLUMN,
            ascending=False,
            kind="stable",
        )
        .reset_index(drop=True)
    )
    return stats[columns]


# ============================================================================
# COLLABORATION AGGREGATIONS
# ============================================================================
def collaboration_stats(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compare average views and engagement between solo songs and collaborations.

    Engagement is likes/views*100, computed on a copy by
    calculate_engagement(). Values other than 1 in the optional is_collab
    column, including missing values, are classified as solo. The output is
    ordered solo first so the chart comparison is stable.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). May be empty or lack the
        optional is_collab and likes columns.

    Returns
    -------
    pandas.DataFrame
        Columns type, avg_views and avg_engagement. Empty with the same
        columns when the comparison cannot be computed.
    """
    if (
        df.empty
        or COL["is_collab"] not in df.columns
        or COL["likes"] not in df.columns
    ):
        return pd.DataFrame(columns=COLLABORATION_COLUMNS)

    frame = calculate_engagement(df)
    flags = pd.to_numeric(frame[COL["is_collab"]], errors="coerce").fillna(0)
    frame[COLLAB_TYPE_COLUMN] = np.where(
        flags.eq(1),
        COLLAB_COLLAB,
        COLLAB_SOLO,
    )
    frame[ENGAGEMENT_COLUMN] = frame[ENGAGEMENT_COLUMN].fillna(0.0)

    stats = (
        frame.groupby(COLLAB_TYPE_COLUMN)
        .agg(
            **{
                COLLAB_AVG_VIEWS_COLUMN: (COL["views"], "mean"),
                COLLAB_AVG_ENGAGEMENT_COLUMN: (
                    ENGAGEMENT_COLUMN,
                    "mean",
                ),
            }
        )
        .reindex([COLLAB_SOLO, COLLAB_COLLAB])
        .dropna(subset=[COLLAB_AVG_VIEWS_COLUMN])
        .reset_index()
    )
    return stats[COLLABORATION_COLUMNS]


# ============================================================================
# LONGEVITY
# ============================================================================
def chart_longevity(df: pd.DataFrame) -> pd.DataFrame:
    """
    Prepare the rank/periods/views frame for the longevity scatter.

    Rows without a usable rank, periods_on_chart or views value are dropped
    because they cannot be placed on the scatter or sized reliably. Song and
    artist are kept for the rich hover.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). May be empty or lack the
        optional periods_on_chart column.

    Returns
    -------
    pandas.DataFrame
        Columns rank, periods_on_chart, views, song and artist. Empty with
        the same columns when there is nothing to plot.
    """
    if df.empty or any(
        column not in df.columns for column in LONGEVITY_COLUMNS
    ):
        return pd.DataFrame(columns=LONGEVITY_COLUMNS)

    frame = df[LONGEVITY_COLUMNS].copy()
    for column in (COL["rank"], COL["periods_on_chart"], COL["views"]):
        frame[column] = pd.to_numeric(frame[column], errors="coerce")
    frame = frame.dropna(
        subset=[COL["rank"], COL["periods_on_chart"], COL["views"]]
    )
    frame = frame[frame[COL["rank"]] > 0]
    return frame.reset_index(drop=True)


# ============================================================================
# COUNTRY INSIGHTS (FOURTH TAB, COUNTRY MARKETS ONLY)
# ============================================================================
def _empty_share_frame() -> pd.DataFrame:
    """Return an empty frame with the country-insight share contract."""
    return pd.DataFrame(
        columns=[
            INSIGHT_BUCKET_COLUMN,
            TOTAL_SONGS_COLUMN,
            INSIGHT_VIEWS_COLUMN,
            INSIGHT_SHARE_COLUMN,
        ]
    )


def _share_frame(rows) -> pd.DataFrame:
    """Build the country-insight share frame from row dictionaries."""
    frame = pd.DataFrame(rows)
    if frame.empty:
        return _empty_share_frame()
    columns = [
        INSIGHT_BUCKET_COLUMN,
        TOTAL_SONGS_COLUMN,
        INSIGHT_VIEWS_COLUMN,
        INSIGHT_SHARE_COLUMN,
    ]
    if INSIGHT_GROUP_COLUMN in frame.columns:
        columns.append(INSIGHT_GROUP_COLUMN)
    return frame[columns]


def _share_row(bucket, songs, views, total, group=None):
    """Return one share row; view_share is a 0-100 percentage."""
    row = {
        INSIGHT_BUCKET_COLUMN: bucket,
        TOTAL_SONGS_COLUMN: int(songs),
        INSIGHT_VIEWS_COLUMN: float(views),
        INSIGHT_SHARE_COLUMN: (
            float(views) / float(total) * 100.0 if total else 0.0
        ),
    }
    if group is not None:
        row[INSIGHT_GROUP_COLUMN] = group
    return row


def scene_view_share(df: pd.DataFrame, market: str) -> pd.DataFrame:
    """
    Aggregate songs and views by the market's scene tiers.

    Rows follow scenes.legend_entries(market): red, blue, green and other.
    Each row carries bucket (the scene i18n key), total_songs, views and
    view_share (0-100 of all views). Tiers without songs are omitted.
    """
    entries = scenes.legend_entries(market)
    if df.empty or not entries or COL["views"] not in df.columns:
        return _empty_share_frame()
    frame = df.copy()
    views = pd.to_numeric(frame[COL["views"]], errors="coerce").fillna(0)
    total = float(views.sum())
    if total <= 0:
        return _empty_share_frame()
    if COL["genre_scene"] in frame.columns:
        groups = frame[COL["genre_scene"]].apply(
            lambda value: scenes.group_for_scene(value, market)
        )
    else:
        groups = pd.Series(
            scenes.SCENE_OTHER_GROUP, index=frame.index, dtype=object
        )
    key_by_group = {group: key for group, key in entries}
    rows = []
    for group, _key in entries:
        mask = groups == group
        if not mask.any():
            continue
        rows.append(
            _share_row(
                key_by_group[group],
                int(mask.sum()),
                float(views[mask].sum()),
                total,
            )
        )
    return _share_frame(rows)


def view_concentration(df: pd.DataFrame) -> pd.DataFrame:
    """
    Split total views between the #1 song, ranks 2-10 and the rest.

    Rows are ordered as #1, ranks 2-10 and rest, with bucket values
    INSIGHT_TOP1, INSIGHT_TOP2_10 and INSIGHT_REST. Shares are 0-100.
    """
    if df.empty or any(
        column not in df.columns
        for column in (COL["rank"], COL["views"])
    ):
        return _empty_share_frame()
    frame = df.copy()
    frame[COL["rank"]] = pd.to_numeric(frame[COL["rank"]], errors="coerce")
    frame[COL["views"]] = pd.to_numeric(
        frame[COL["views"]], errors="coerce"
    ).fillna(0)
    frame = frame.dropna(subset=[COL["rank"]]).sort_values(
        COL["rank"], kind="mergesort"
    )
    total = float(frame[COL["views"]].sum())
    if frame.empty or total <= 0:
        return _empty_share_frame()
    segments = (
        (INSIGHT_TOP1, frame.iloc[:1]),
        (INSIGHT_TOP2_10, frame.iloc[1:10]),
        (INSIGHT_REST, frame.iloc[10:]),
    )
    return _share_frame(
        _share_row(
            bucket, len(part), float(part[COL["views"]].sum()), total
        )
        for bucket, part in segments
    )


def tenure_distribution(df: pd.DataFrame) -> pd.DataFrame:
    """
    Group songs and views by weeks on chart using TENURE_BUCKETS.

    Buckets without songs are omitted. Shares are 0-100 of all views and
    rows keep the bucket order declared in TENURE_BUCKETS.
    """
    if df.empty or any(
        column not in df.columns
        for column in (COL["periods_on_chart"], COL["views"])
    ):
        return _empty_share_frame()
    frame = df.copy()
    periods = pd.to_numeric(
        frame[COL["periods_on_chart"]], errors="coerce"
    )
    views = pd.to_numeric(frame[COL["views"]], errors="coerce").fillna(0)
    total = float(views.sum())
    if total <= 0:
        return _empty_share_frame()
    rows = []
    for key, minimum, maximum in TENURE_BUCKETS:
        mask = periods >= minimum
        if maximum is not None:
            mask &= periods <= maximum
        if not mask.any():
            continue
        rows.append(
            _share_row(
                key,
                int(mask.sum()),
                float(views[mask].sum()),
                total,
            )
        )
    return _share_frame(rows)


def engagement_quality(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return valid engagement and comment intensity for a country market.

    Mean engagement (likes/views*100) only uses rows with views > 0 and
    likes <= views, so corrupted rows cannot inflate the average. Comment
    intensity is total comments per 1,000 views. Keys are
    INSIGHT_VALID_ENGAGEMENT and INSIGHT_COMMENTS_PER_1K.
    """
    columns = [INSIGHT_METRIC_COLUMN, INSIGHT_VALUE_COLUMN]
    if df.empty or COL["views"] not in df.columns:
        return pd.DataFrame(columns=columns)
    views = pd.to_numeric(df[COL["views"]], errors="coerce").fillna(0)
    total_views = float(views.sum())
    rows = []
    if COL["likes"] in df.columns and total_views > 0:
        likes = pd.to_numeric(df[COL["likes"]], errors="coerce").fillna(0)
        valid = (views > 0) & (likes <= views)
        mean = (
            float((likes[valid] / views[valid] * 100.0).mean())
            if valid.any()
            else 0.0
        )
        rows.append(
            {INSIGHT_METRIC_COLUMN: INSIGHT_VALID_ENGAGEMENT,
             INSIGHT_VALUE_COLUMN: mean}
        )
    if COL["comments"] in df.columns and total_views > 0:
        comments = pd.to_numeric(
            df[COL["comments"]], errors="coerce"
        ).fillna(0)
        rows.append(
            {INSIGHT_METRIC_COLUMN: INSIGHT_COMMENTS_PER_1K,
             INSIGHT_VALUE_COLUMN: float(comments.sum()) / total_views * 1000}
        )
    return pd.DataFrame(rows, columns=columns)


def artist_collaboration_stats(df: pd.DataFrame) -> pd.DataFrame:
    """
    Split views between solo songs and songs with two or more artists.

    artist_count >= 2 is the multi-artist bucket; every other value,
    including missing, is solo. Rows are INSIGHT_SOLO then
    INSIGHT_MULTI_ARTIST, with shares as 0-100 of all views.
    """
    if df.empty or any(
        column not in df.columns
        for column in (COL["artist_count"], COL["views"])
    ):
        return _empty_share_frame()
    frame = df.copy()
    views = pd.to_numeric(frame[COL["views"]], errors="coerce").fillna(0)
    total = float(views.sum())
    if total <= 0:
        return _empty_share_frame()
    counts = pd.to_numeric(
        frame[COL["artist_count"]], errors="coerce"
    ).fillna(1)
    multi = counts >= 2
    rows = []
    for bucket, mask in (
        (INSIGHT_SOLO, ~multi),
        (INSIGHT_MULTI_ARTIST, multi),
    ):
        if not mask.any():
            continue
        rows.append(
            _share_row(
                bucket,
                int(mask.sum()),
                float(views[mask].sum()),
                total,
            )
        )
    return _share_frame(rows)


def internationalization_share(df: pd.DataFrame, market: str) -> pd.DataFrame:
    """
    Split views between domestic and international artists for ``market``.

    Domestic rows match MARKET_COUNTRIES[market] in artist_country; every
    other value, including missing, counts as international. Rows are
    INSIGHT_DOMESTIC then INSIGHT_INTERNATIONAL, with shares as 0-100.
    """
    home = MARKET_COUNTRIES.get(market)
    if (
        home is None
        or df.empty
        or any(
            column not in df.columns
            for column in (COL["artist_country"], COL["views"])
        )
    ):
        return _empty_share_frame()
    frame = df.copy()
    views = pd.to_numeric(frame[COL["views"]], errors="coerce").fillna(0)
    total = float(views.sum())
    if total <= 0:
        return _empty_share_frame()
    countries = (
        frame[COL["artist_country"]].fillna("").astype(str).str.strip()
    )
    domestic = countries.str.casefold() == home.casefold()
    rows = []
    for bucket, mask in (
        (INSIGHT_DOMESTIC, domestic),
        (INSIGHT_INTERNATIONAL, ~domestic),
    ):
        if not mask.any():
            continue
        rows.append(
            _share_row(
                bucket,
                int(mask.sum()),
                float(views[mask].sum()),
                total,
            )
        )
    return _share_frame(rows)


def _top_bucket_share(
    df: pd.DataFrame,
    column: str,
    top_n: int,
    core_macro_column=None,
) -> pd.DataFrame:
    """
    Aggregate views by ``column`` and keep the top ``top_n`` plus Other.

    Blank or missing values, and an existing GENRE_OTHER value, are folded
    into the Other bucket. Buckets are ranked by views descending; the tail
    and Other are merged into one final GENRE_OTHER row. Shares are 0-100.
    When ``core_macro_column`` is given, each row is grouped as red when its
    macro genre is in BRAZIL_CORE_GENRES and blue otherwise; Other is grey.
    """
    if df.empty or top_n <= 0:
        return _empty_share_frame()
    if any(name not in df.columns for name in (column, COL["views"])):
        return _empty_share_frame()
    frame = df.copy()
    views = pd.to_numeric(frame[COL["views"]], errors="coerce").fillna(0)
    total = float(views.sum())
    if total <= 0:
        return _empty_share_frame()
    values = frame[column].fillna("").astype(str).str.strip()
    other_mask = (values == "") | (
        values.str.casefold() == GENRE_OTHER.casefold()
    )
    labels = values.where(~other_mask, GENRE_OTHER)
    data = {
        INSIGHT_BUCKET_COLUMN: labels,
        TOTAL_SONGS_COLUMN: 1,
        INSIGHT_VIEWS_COLUMN: views,
    }
    use_groups = (
        core_macro_column is not None
        and core_macro_column in frame.columns
    )
    if use_groups:
        macros = (
            frame[core_macro_column].fillna("").astype(str).str.strip()
        )
        data[INSIGHT_GROUP_COLUMN] = np.where(
            macros.isin(BRAZIL_CORE_GENRES),
            INSIGHT_GROUP_RED,
            INSIGHT_GROUP_BLUE,
        )
    aggregations = {
        TOTAL_SONGS_COLUMN: (TOTAL_SONGS_COLUMN, "sum"),
        INSIGHT_VIEWS_COLUMN: (INSIGHT_VIEWS_COLUMN, "sum"),
    }
    if use_groups:
        aggregations[INSIGHT_GROUP_COLUMN] = (
            INSIGHT_GROUP_COLUMN,
            lambda groups: (
                INSIGHT_GROUP_RED
                if (groups == INSIGHT_GROUP_RED).any()
                else INSIGHT_GROUP_BLUE
            ),
        )
    grouped = (
        pd.DataFrame(data)
        .groupby(INSIGHT_BUCKET_COLUMN, sort=False, as_index=False)
        .agg(**aggregations)
    )
    other_rows = grouped[
        grouped[INSIGHT_BUCKET_COLUMN].str.casefold()
        == GENRE_OTHER.casefold()
    ]
    main = grouped[
        grouped[INSIGHT_BUCKET_COLUMN].str.casefold()
        != GENRE_OTHER.casefold()
    ].sort_values(
        [INSIGHT_VIEWS_COLUMN, TOTAL_SONGS_COLUMN],
        ascending=[False, False],
        kind="mergesort",
    )
    head = main.head(int(top_n))
    tail = main.iloc[int(top_n):]
    other_songs = int(other_rows[TOTAL_SONGS_COLUMN].sum())
    other_views = float(other_rows[INSIGHT_VIEWS_COLUMN].sum())
    other_songs += int(tail[TOTAL_SONGS_COLUMN].sum())
    other_views += float(tail[INSIGHT_VIEWS_COLUMN].sum())
    rows = []
    for index in range(len(head)):
        row = head.iloc[index]
        rows.append(
            _share_row(
                row[INSIGHT_BUCKET_COLUMN],
                row[TOTAL_SONGS_COLUMN],
                row[INSIGHT_VIEWS_COLUMN],
                total,
                group=(
                    row[INSIGHT_GROUP_COLUMN] if use_groups else None
                ),
            )
        )
    if other_songs:
        rows.append(
            _share_row(
                GENRE_OTHER,
                other_songs,
                other_views,
                total,
                group=INSIGHT_GROUP_OTHER if use_groups else None,
            )
        )
    return _share_frame(rows)


def granular_genre_share(
    df: pd.DataFrame, top_n: int = INSIGHT_TOP_GENRES
) -> pd.DataFrame:
    """
    Rank detailed ``genre`` values by views and fold the tail into Other.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised weekly frame. Rows missing genre or views are ignored for
        the bucket; missing genre counts as Other.
    top_n : int, optional
        Number of real genres kept before folding the tail.

    Returns
    -------
    pandas.DataFrame
        Standard insight share frame ordered by views descending, Other last,
        plus a group column: red for Brazilian Regional / Funk Brasileiro,
        blue for every other genre and other for the Other bucket.
    """
    return _top_bucket_share(
        df,
        COL["genre"],
        top_n,
        core_macro_column=COL["macro_genre"],
    )


def raw_scene_share(
    df: pd.DataFrame, top_n: int = INSIGHT_TOP_SCENES
) -> pd.DataFrame:
    """
    Rank raw ``genre_scene`` values by views and fold the tail into Other.

    This is the scene-level view; unlike scene_view_share(), it keeps each
    raw scene name (for example Latin, Urban or Global Pop/Rock) instead of
    collapsing them into the market's red/blue/green tier groups.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised weekly frame. Missing or blank scenes count as Other.
    top_n : int, optional
        Number of real scenes kept before folding the tail.

    Returns
    -------
    pandas.DataFrame
        Standard insight share frame ordered by views descending, Other last.
    """
    return _top_bucket_share(df, COL["genre_scene"], top_n)


def brazil_core_stats(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return songs, view share and average views of Brazil's core genres.

    The core is BRAZIL_CORE_GENRES matched against macro_genre. Keys are
    INSIGHT_CORE_SONGS, INSIGHT_CORE_VIEW_SHARE (0-100) and
    INSIGHT_CORE_AVG_VIEWS.
    """
    columns = [INSIGHT_METRIC_COLUMN, INSIGHT_VALUE_COLUMN]
    if df.empty or any(
        column not in df.columns
        for column in (COL["macro_genre"], COL["views"])
    ):
        return pd.DataFrame(columns=columns)
    frame = df.copy()
    views = pd.to_numeric(frame[COL["views"]], errors="coerce").fillna(0)
    total = float(views.sum())
    genres = frame[COL["macro_genre"]].fillna("").astype(str).str.strip()
    mask = genres.isin(BRAZIL_CORE_GENRES)
    if total <= 0 or not mask.any():
        return pd.DataFrame(columns=columns)
    core_views = float(views[mask].sum())
    songs = int(mask.sum())
    rows = [
        {INSIGHT_METRIC_COLUMN: INSIGHT_CORE_SONGS,
         INSIGHT_VALUE_COLUMN: songs},
        {INSIGHT_METRIC_COLUMN: INSIGHT_CORE_VIEW_SHARE,
         INSIGHT_VALUE_COLUMN: core_views / total * 100.0},
        {INSIGHT_METRIC_COLUMN: INSIGHT_CORE_AVG_VIEWS,
         INSIGHT_VALUE_COLUMN: core_views / songs},
    ]
    return pd.DataFrame(rows, columns=columns)


# ============================================================================
# ASSEMBLERS
# ============================================================================
def metrics(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return the KPI metrics for ``df`` as a two-column frame.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). May be empty.

    Returns
    -------
    pandas.DataFrame
        Columns ``metric`` and ``value``. Keys are stable identifiers that
        components/kpis.py maps to translated labels. ``countries`` is
        omitted when the optional artist_country column is absent, so the
        card renders its placeholder instead of failing.
    """
    rows = [
        {"metric": "songs", "value": total_songs(df)},
        {"metric": "artists", "value": unique_artists(df)},
        {"metric": "views", "value": total_views(df)},
    ]
    if COL["artist_country"] in df.columns:
        rows.append({"metric": "countries", "value": unique_countries(df)})
    return pd.DataFrame(rows, columns=["metric", "value"])


def get_summary_metrics(df: pd.DataFrame) -> dict:
    """
    Return the full summary as a dictionary.

    The four KPI keys come from metrics(); optional metrics are omitted when
    their source column is absent. ``engagement`` is the mean of the
    per-entry rates, matching the weekly report definition.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). May be empty.

    Returns
    -------
    dict
        Keys: songs, artists, views, countries, genres, likes, comments,
        avg_views and engagement. Optional keys may be missing.
    """
    summary = {
        row["metric"]: row["value"]
        for row in metrics(df).to_dict("records")
    }
    if COL["macro_genre"] in df.columns:
        summary["genres"] = unique_genres(df)
    if COL["likes"] in df.columns:
        summary["likes"] = total_likes(df)
        engagement = calculate_engagement(df)
        summary["engagement"] = (
            float(engagement[ENGAGEMENT_COLUMN].mean())
            if len(engagement) else 0.0
        )
    if COL["comments"] in df.columns:
        summary["comments"] = total_comments(df)
    summary["avg_views"] = avg_views(df)
    return summary
