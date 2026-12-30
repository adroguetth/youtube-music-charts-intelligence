"""
Tables
============================================================================
Renders the dashboard data tables with Streamlit's native column
configuration. Frames are calculated elsewhere; this module only maps them
to st.dataframe using the design tokens and translated labels.

Features
--------
- render_top_songs_table(): Top-N songs with formatted numbers and an
  engagement progress bar.
- render_top_engagement_table(): Top-N songs ranked by engagement with a
  fixed 0-100 progress scale.
- render_full_table(): every chart entry in a fixed-height, sortable table
  with translated video formats.
- _is_empty(): shared None/empty guard.
- _column_config(): native st.column_config mapping for the available columns.
- _full_column_config(): column mapping for the full data table.
- _progress_max(): avoids a zero-width progress bar when all rates are 0.
- No HTML, no calculations and no caching.

Dependencies
------------
- Internal: config.constants, config.design, config.i18n,
  utils.calculations.
- External: streamlit.
- Downstream: app.py, pages/*.

Requirements
------------
- streamlit>=1.30 (st.dataframe with column_config).

Notes
-----
- The frame uses the logical schema names returned by
  calculations.top_songs(); optional columns (likes, engagement,
  artist_country and macro_genre) are rendered only when present.
- render_full_table() receives calculations.full_chart_data(), whose
  video_type values are logical keys; the renderer translates them before
  drawing and keeps the frame's sortable columns intact.
- Column widths, number formats and the progress range come from
  design.TABLES. Labels come from i18n.
- The engagement ranking table passes design.TABLES["engagement_max"] so its
  progress bar keeps a stable 0-100 scale; the views ranking table keeps the
  dynamic per-frame maximum.
- The full table shows engagement as a formatted NumberColumn, not a
  ProgressColumn, to keep the ten-column table compact.
- ProgressColumn color and row_height are omitted on purpose: both keep the
  default brand-style bar and compatibility with Streamlit 1.30.
- Numeric columns are right-aligned by Streamlit's default dataframe style;
  the alignment parameter is not passed because Streamlit 1.30 does not
  expose it on NumberColumn or TextColumn.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import streamlit as st

from config import constants, design, i18n
from utils.calculations import COL, ENGAGEMENT_COLUMN


# ============================================================================
# PUBLIC API
# ============================================================================
def render_top_songs_table(df):
    """
    Render the Top songs table with native Streamlit column configuration.

    Parameters
    ----------
    df : pandas.DataFrame
        Frame returned by calculations.top_songs(). May be empty or lack the
        optional likes, engagement and artist_country columns.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        st.info(i18n.t("coming_soon"))
        return

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config=_column_config(df),
    )


def render_top_engagement_table(df):
    """
    Render the Top songs by engagement with native column configuration.

    Parameters
    ----------
    df : pandas.DataFrame
        Frame returned by calculations.top_songs_by_engagement(). May be
        empty or lack the optional artist_country and macro_genre columns.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        st.info(i18n.t("coming_soon"))
        return

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config=_column_config(
            df,
            progress_max=design.TABLES["engagement_max"],
        ),
    )


def render_full_table(df):
    """
    Render every chart entry in a fixed-height, sortable table.

    Streamlit sorts by any header natively. Video formats are logical keys in
    the frame, so this renderer translates them before drawing the table.
    The fixed height keeps the page compact and gives the table an internal
    scroll.

    Parameters
    ----------
    df : pandas.DataFrame
        Frame returned by calculations.full_chart_data(). May be empty or
        lack the optional likes, engagement, country, genre and weeks
        columns.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        st.info(i18n.t("coming_soon"))
        return

    frame = df.copy()
    if constants.VIDEO_TYPE_COLUMN in frame.columns:
        frame[constants.VIDEO_TYPE_COLUMN] = frame[
            constants.VIDEO_TYPE_COLUMN
        ].map(_video_type_label)

    st.dataframe(
        frame,
        use_container_width=True,
        hide_index=True,
        height=design.TABLES["full_height"],
        column_config=_full_column_config(frame),
    )


# ============================================================================
# HELPERS
# ============================================================================
def _is_empty(df):
    """Return True when ``df`` is None or has no rows."""
    return df is None or df.empty


def _column_config(df, progress_max=None):
    """Return the native column configuration for the available columns."""
    tables = design.TABLES
    config = {
        COL["rank"]: st.column_config.NumberColumn(
            i18n.t("column_rank"),
            width=tables["rank_width"],
            format=tables["number_format"],
        ),
        COL["song"]: st.column_config.TextColumn(
            i18n.t("column_song"),
            width=tables["song_width"],
        ),
        COL["artist"]: st.column_config.TextColumn(
            i18n.t("column_artist"),
            width=tables["artist_width"],
        ),
        COL["views"]: st.column_config.NumberColumn(
            i18n.t("column_views"),
            width=tables["views_width"],
            format=tables["number_format"],
        ),
    }
    if COL["likes"] in df.columns:
        config[COL["likes"]] = st.column_config.NumberColumn(
            i18n.t("column_likes"),
            width=tables["likes_width"],
            format=tables["number_format"],
        )
    if ENGAGEMENT_COLUMN in df.columns:
        config[ENGAGEMENT_COLUMN] = st.column_config.ProgressColumn(
            i18n.t("column_engagement"),
            width=tables["engagement_width"],
            format=tables["percent_format"],
            min_value=tables["progress_min"],
            max_value=(
                _progress_max(df) if progress_max is None else progress_max
            ),
        )
    if COL["artist_country"] in df.columns:
        config[COL["artist_country"]] = st.column_config.TextColumn(
            i18n.t("column_country"),
            width=tables["country_width"],
        )
    if COL["macro_genre"] in df.columns:
        config[COL["macro_genre"]] = st.column_config.TextColumn(
            i18n.t("column_genre"),
            width=tables["genre_width"],
        )
    return config


def _full_column_config(df):
    """Return the native column configuration for the full data table."""
    tables = design.TABLES
    config = {
        COL["rank"]: st.column_config.NumberColumn(
            i18n.t("column_rank"),
            width=tables["rank_width"],
            format=tables["number_format"],
        ),
        COL["song"]: st.column_config.TextColumn(
            i18n.t("column_song"),
            width=tables["full_song_width"],
        ),
        COL["artist"]: st.column_config.TextColumn(
            i18n.t("column_artist"),
            width=tables["artist_width"],
        ),
        COL["views"]: st.column_config.NumberColumn(
            i18n.t("column_views"),
            width=tables["views_width"],
            format=tables["number_format"],
        ),
    }
    if COL["likes"] in df.columns:
        config[COL["likes"]] = st.column_config.NumberColumn(
            i18n.t("column_likes"),
            width=tables["likes_width"],
            format=tables["number_format"],
        )
    if ENGAGEMENT_COLUMN in df.columns:
        config[ENGAGEMENT_COLUMN] = st.column_config.NumberColumn(
            i18n.t("column_engagement"),
            width=tables["full_engagement_width"],
            format=tables["percent_format"],
        )
    if COL["artist_country"] in df.columns:
        config[COL["artist_country"]] = st.column_config.TextColumn(
            i18n.t("column_country"),
            width=tables["country_width"],
        )
    if COL["macro_genre"] in df.columns:
        config[COL["macro_genre"]] = st.column_config.TextColumn(
            i18n.t("column_genre"),
            width=tables["genre_width"],
        )
    if constants.VIDEO_TYPE_COLUMN in df.columns:
        config[constants.VIDEO_TYPE_COLUMN] = st.column_config.TextColumn(
            i18n.t("column_video_type"),
            width=tables["video_type_width"],
        )
    if COL["periods_on_chart"] in df.columns:
        config[COL["periods_on_chart"]] = st.column_config.NumberColumn(
            i18n.t("column_weeks"),
            width=tables["weeks_width"],
            format=tables["number_format"],
        )
    return config


def _video_type_label(value):
    """Return the translated label for a logical video type key."""
    return {
        constants.VIDEO_TYPE_OFFICIAL: i18n.t("video_type_official"),
        constants.VIDEO_TYPE_LYRIC: i18n.t("video_type_lyric"),
        constants.VIDEO_TYPE_LIVE: i18n.t("video_type_live"),
        constants.VIDEO_TYPE_OTHER: i18n.t("video_type_other"),
    }.get(value, value)


def _progress_max(df):
    """Return the progress bar maximum, never below the configured floor."""
    values = df[ENGAGEMENT_COLUMN].dropna()
    if values.empty:
        return design.TABLES["progress_floor"]
    return max(float(values.max()), design.TABLES["progress_floor"])
