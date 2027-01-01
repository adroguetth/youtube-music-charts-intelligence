"""
Charts
============================================================================
Renders the dashboard charts and their empty state. Series are calculated
elsewhere; this module only maps a frame to a Plotly figure using the design
tokens and translated labels.

Features
--------
- render_placeholder(): informational block for missing series.
- render_line_chart(): weekly trend line from columns week/views.
- render_bar_chart(): ranking bars from caller-supplied x/y columns.
- render_channel_type_chart(): channel-type distribution with solid brand red.
- render_video_type_chart(): average views by video format.
- render_share_bar_chart(): horizontal bars for country-insight view shares.
- render_artist_count_chart(): solo / 2 artists / 3+ artists bars in red shades.
- render_artist_origin_chart(): 100% stacked bar for home / Latin / other scenes.
- render_tenure_area_chart(): stepped area for tenure on chart.
- render_concentration_donut(): Top 10 concentration donut.
- render_internationalization_donut(): domestic vs international donut.
- render_genre_share_treemap(): detailed genre share treemap with red/blue/grey groups and a colour legend below.
- render_genre_engagement_chart(): genre bars with a mean benchmark line.
- render_collaboration_chart(): two-panel solo vs collaboration comparison.
- render_longevity_scatter(): rank vs weeks bubble scatter sized by views.
- render_continent_donut(): continent donut with a brand-derived palette.
- render_genre_treemap(): genre treemap with red shades for Global and
  scene-group colors plus a legend for country markets.
- render_language_treemap(): language treemap with red shades and a neutral Other.
- render_language_donut(): audio language donut kept for standalone use.
- _is_empty(): shared None/empty guard.
- Plotly is imported lazily, so the placeholder path works without Plotly.

Dependencies
------------
- Internal: config.constants, config.design, config.i18n, config.scenes.
- External: streamlit; plotly only when a non-empty frame is rendered.
- Downstream: pages/*.

Requirements
------------
- streamlit.
- plotly (only for non-empty frames).

Notes
-----
- calculations.weekly_trend() and top_artists() do not exist yet. Pages
  pass None today and get the placeholder; when those functions are defined,
  the page passes their frame and this module does not change.
- The top songs table is fed by calculations.top_songs() and rendered by
  components/tables.py; this module does not draw it.
- The channel type chart is fed by calculations.channel_type_stats(); channel
  values keep their source spelling and only the card copy is translated.
- The video type chart is fed by calculations.video_type_stats(); the frame
  carries logical type keys and this module resolves their i18n labels.
- The genre engagement chart is fed by calculations.genre_engagement(); its
  benchmark line is the mean of the displayed genres.
- The collaboration chart is fed by calculations.collaboration_stats(); its
  two panels keep views and engagement on independent scales.
- The longevity scatter is fed by calculations.chart_longevity(); rank uses a
  logarithmic axis and bubble size encodes views.
- The language donut is fed by calculations.language_distribution(); the
  calculation resolves ISO codes to readable names and only Other is
  translated. Slices use the brand-red palette and Other stays neutral.
- render_language_treemap() consumes the same frame; app.py uses it in the
  Deep Dive tab. The donut stays available for standalone use.
- The continent donut is already fed by calculations.continent_distribution().
- The genre treemap is fed by calculations.genre_distribution(); Global
  keeps discrete brand-red shades ranked by total_songs. Country markets
  colour each genre block by its scene tier (red, blue, green or neutral
  other) and show a legend; Other always stays neutral, and the block text
  shows the label plus the song count.
- Empty or None is the normal state today, not an error.
- height, legend, margins and palette come from design.CHARTS. Axis labels
  come from i18n. Cards supply the visible chart titles.
- The optional title parameter is kept for standalone use; when omitted,
  the chart does not draw a title so the card header is the only one.
- Bar charts keep the frame order. Ranking frames must arrive sorted
  descending by the value column; charts.py never sorts.
- No calculations, no CSS and no caching in this module.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import html

import streamlit as st

from config import design, i18n, scenes
from config.constants import (
    CHANNEL_TYPE_AVG_VIEWS_COLUMN,
    CHANNEL_TYPE_COLUMN,
    COLLAB_AVG_ENGAGEMENT_COLUMN,
    COLLAB_AVG_VIEWS_COLUMN,
    COLLAB_COLLAB,
    COLLAB_SOLO,
    COLLAB_TYPE_COLUMN,
    CONTINENT_COLUMN,
    GENRE_COLUMN,
    GENRE_OTHER,
    GENRE_SCENE_COLUMN,
    INSIGHT_DOMESTIC,
    INSIGHT_GROUP_BLUE,
    INSIGHT_GROUP_COLUMN,
    INSIGHT_GROUP_GREEN,
    INSIGHT_GROUP_OTHER,
    INSIGHT_GROUP_RED,
    INDIA_MARKET,
    INDIAN_LANGUAGES,
    INSIGHT_SHARE_COLUMN,
    LANGUAGE_COLUMN,
    LANGUAGE_OTHER,
    TOTAL_SONGS_COLUMN,
    VIDEO_TYPE_AVG_VIEWS_COLUMN,
    VIDEO_TYPE_COLUMN,
    VIDEO_TYPE_LIVE,
    VIDEO_TYPE_LYRIC,
    VIDEO_TYPE_OFFICIAL,
    VIDEO_TYPE_OTHER,
    VIDEO_TYPE_TOTAL_COLUMN,
)
from utils.calculations import COL, ENGAGEMENT_COLUMN


# ============================================================================
# PUBLIC API
# ============================================================================
def render_placeholder(message):
    """
    Render a neutral placeholder block for a chart without data.

    Parameters
    ----------
    message : str
        Text to display, normally i18n.t("coming_soon").

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    st.info(message)


def render_line_chart(df, title=None):
    """
    Render a line chart from a weekly series.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.weekly_trend(df): columns "week" and
        "views". When None or empty, renders a placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return
    px = _plotly()
    fig = px.line(
        df,
        x="week",
        y="views",
        title=title,
        labels={
            "week": i18n.t("chart_axis_week"),
            "views": i18n.t("chart_axis_views"),
        },
    )
    _render_figure(fig)


def render_bar_chart(df, x, y, title=None):
    """
    Render a horizontal bar chart from a ranking frame.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.top_countries(df), or any ranking frame.
        Rows are rendered in their current order, so the calculation must
        sort descending by ``y``. When None or empty, renders a placeholder.
    x : str
        Column for the category axis (for example "country" or "artist").
    y : str
        Column for the value axis (for example "total_songs" or "views").
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return
    px = _plotly()
    fig = px.bar(
        df,
        x=y,
        y=x,
        orientation="h",
        text=y,
        title=title,
        color_discrete_sequence=[design.COLORS["primary"]],
    )
    fig.update_traces(
        textposition="outside",
        textfont=dict(color=design.COLORS["text"]),
        marker=dict(
            line=dict(color=design.COLORS["surface"], width=0),
            cornerradius=design.CHARTS["bar_corner_radius"],
        ),
        hovertemplate=(
            f"<b>%{{y}}</b><br>"
            f"{i18n.t('chart_hover_songs')}: %{{x}}"
            "<extra></extra>"
        ),
    )
    fig.update_layout(
        yaxis=dict(autorange="reversed"),
        xaxis_title=None,
        yaxis_title=None,
        margin=_chart_margin(design.CHARTS["bar_margin"], title),
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
    )
    fig.update_xaxes(showgrid=False, showticklabels=False)
    _render_figure(fig, showlegend=False)


def render_channel_type_chart(df, title=None):
    """
    Render channel type distribution as horizontal bars in solid brand red.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.channel_type_stats(): columns channel_type,
        total_songs and avg_views. When None or empty, renders a placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return

    px = _plotly()
    frame = df.copy()
    fig = px.bar(
        frame,
        x=TOTAL_SONGS_COLUMN,
        y=CHANNEL_TYPE_COLUMN,
        orientation="h",
        text=TOTAL_SONGS_COLUMN,
        custom_data=frame[[CHANNEL_TYPE_AVG_VIEWS_COLUMN]],
        title=title,
        color_discrete_sequence=[design.COLORS["primary"]],
    )
    fig.update_traces(
        marker=dict(
            color=design.COLORS["primary"],
            line=dict(color=design.COLORS["surface"], width=0),
            cornerradius=design.CHARTS["bar_corner_radius"],
        ),
        textposition="outside",
        textfont=dict(color=design.COLORS["text"]),
        hovertemplate=(
            f"<b>%{{y}}</b><br>"
            f"{i18n.t('chart_hover_songs')}: %{{x}}<br>"
            f"{i18n.t('chart_hover_avg_views')}: %{{customdata[0]:,.0f}}"
            "<extra></extra>"
        ),
    )
    fig.update_layout(
        yaxis=dict(autorange="reversed"),
        xaxis_title=None,
        yaxis_title=None,
        margin=_chart_margin(design.CHARTS["bar_margin"], title),
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
    )
    fig.update_xaxes(showgrid=False, showticklabels=False)
    _render_figure(fig, showlegend=False)


def render_video_type_chart(df, title=None):
    """
    Render average views by video format as a vertical bar chart.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.video_type_stats(): columns
        VIDEO_TYPE_COLUMN, VIDEO_TYPE_TOTAL_COLUMN and
        VIDEO_TYPE_AVG_VIEWS_COLUMN. When None or empty, renders a
        placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return

    px = _plotly()
    frame = df.copy()
    frame["label"] = frame[VIDEO_TYPE_COLUMN].apply(_video_type_label)
    fig = px.bar(
        frame,
        x="label",
        y=VIDEO_TYPE_AVG_VIEWS_COLUMN,
        text=VIDEO_TYPE_TOTAL_COLUMN,
        title=title,
        color_discrete_sequence=[design.COLORS["primary"]],
    )
    fig.update_traces(
        textposition="outside",
        textfont=dict(color=design.COLORS["text"]),
        marker=dict(
            line=dict(color=design.COLORS["surface"], width=0),
            cornerradius=design.CHARTS["bar_corner_radius"],
        ),
        hovertemplate=(
            f"<b>%{{x}}</b><br>"
            f"{i18n.t('chart_hover_avg_views')}: %{{y:,.0f}}<br>"
            f"{i18n.t('chart_hover_videos')}: %{{text}}"
            "<extra></extra>"
        ),
    )
    fig.update_layout(
        xaxis_title=None,
        yaxis_title=None,
        margin=_chart_margin(design.CHARTS["bar_margin"], title),
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
    )
    fig.update_yaxes(showgrid=False, showticklabels=False)
    _render_figure(fig, showlegend=False)


def render_share_bar_chart(df, title=None, height=None):
    """
    Render horizontal bars for a country-insight share frame.

    The frame carries bucket (an i18n key), total_songs, views and
    view_share (0-100). Buckets keep the frame order, which callers already
    sorted. Bars use the brand primary color and show a localized percentage.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.scene_view_share(). When None or empty,
        renders a placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.
    height : int, optional
        Plot height in pixels. Defaults to the shared chart height; pass a
        taller token when the row partner is taller (e.g. a treemap).

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return

    px = _plotly()
    frame = df.copy()
    frame["label"] = frame["bucket"].apply(_insight_label)
    frame["share_label"] = frame["view_share"].apply(
        lambda value: i18n.format_percent(float(value) / 100.0)
    )
    axis_max = max(float(frame["view_share"].max()), 1.0)
    fig = px.bar(
        frame,
        x="view_share",
        y="label",
        orientation="h",
        text="share_label",
        title=title,
        color_discrete_sequence=[design.COLORS["primary"]],
    )
    fig.update_traces(
        textposition="outside",
        cliponaxis=False,
        marker=dict(
            cornerradius=design.CHARTS["bar_corner_radius"],
            line=dict(color=design.COLORS["surface"], width=0),
        ),
        hovertemplate=(
            f"<b>%{{y}}</b><br>"
            f"{i18n.t('chart_axis_share')}: %{{text}}<br>"
            f"{i18n.t('chart_hover_songs')}: %{{customdata}}"
            "<extra></extra>"
        ),
        customdata=frame[["total_songs"]].to_numpy(),
    )
    fig.update_xaxes(
        title_text=i18n.t("chart_axis_share"),
        range=[0, axis_max * (1 + design.CHARTS["engagement_axis_headroom"])],
        showgrid=True,
        gridcolor=design.COLORS["grid"],
        ticksuffix="%",
    )
    fig.update_yaxes(
        title_text=None,
        showgrid=False,
        autorange="reversed",
    )
    fig.update_layout(
        margin=_chart_margin(design.CHARTS["bar_margin"], title),
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
    )
    _render_figure(fig, showlegend=False, height=height)


def render_artist_count_chart(df, title=None):
    """
    Render the solo / 2 artists / 3+ artists split as horizontal bars.

    The frame carries bucket (an i18n key), total_songs, views and
    view_share (0-100). Buckets keep the frame order and each bar gets a
    red shade from lightest (solo) to strongest (3+ artists), matching the
    ordinal progression of the collaboration tiers.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.artist_collaboration_stats(). When None or
        empty, renders a placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return

    px = _plotly()
    frame = df.copy()
    frame["label"] = frame["bucket"].apply(_insight_label)
    frame["share_label"] = frame["view_share"].apply(
        lambda value: i18n.format_percent(float(value) / 100.0)
    )
    axis_max = max(float(frame["view_share"].max()), 1.0)
    colors = list(reversed(_red_palette(len(frame))))
    fig = px.bar(
        frame,
        x="view_share",
        y="label",
        orientation="h",
        text="share_label",
        title=title,
    )
    fig.update_traces(
        marker=dict(
            color=colors,
            cornerradius=design.CHARTS["bar_corner_radius"],
            line=dict(color=design.COLORS["surface"], width=0),
        ),
        textposition="outside",
        cliponaxis=False,
        hovertemplate=(
            f"<b>%{{y}}</b><br>"
            f"{i18n.t('chart_axis_share')}: %{{text}}<br>"
            f"{i18n.t('chart_hover_songs')}: %{{customdata}}"
            "<extra></extra>"
        ),
        customdata=frame[[TOTAL_SONGS_COLUMN]].to_numpy(),
    )
    fig.update_xaxes(
        title_text=i18n.t("chart_axis_share"),
        range=[0, axis_max * (1 + design.CHARTS["engagement_axis_headroom"])],
        showgrid=True,
        gridcolor=design.COLORS["grid"],
        ticksuffix="%",
    )
    fig.update_yaxes(
        title_text=None,
        showgrid=False,
        autorange="reversed",
    )
    fig.update_layout(
        margin=_chart_margin(design.CHARTS["bar_margin"], title),
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
    )
    _render_figure(fig, showlegend=False)


def render_tenure_area_chart(df, title=None):
    """
    Render tenure on chart as a stepped area chart.

    The frame carries bucket (an i18n key), total_songs, views and
    view_share (0-100). Buckets keep their ordered tenure sequence on the
    x axis, the view share draws a stepped line filled to zero, and each
    point shows its localized percentage.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.tenure_distribution(). When None or empty,
        renders a placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return

    import plotly.colors as pc
    import plotly.graph_objects as go

    frame = df.copy()
    frame["label"] = frame["bucket"].apply(_insight_label)
    frame["share_label"] = frame[INSIGHT_SHARE_COLUMN].apply(
        lambda value: i18n.format_percent(float(value) / 100.0)
    )
    values = [float(value) for value in frame[INSIGHT_SHARE_COLUMN]]
    axis_max = max(max(values, default=0.0), 1.0)
    red, green, blue = pc.hex_to_rgb(design.COLORS["primary"])
    area_fill = (
        f"rgba({red},{green},{blue},"
        f"{design.CHARTS['tenure_area_opacity']})"
    )
    fig = go.Figure(
        go.Scatter(
            x=frame["label"].tolist(),
            y=values,
            mode="lines+markers+text",
            text=frame["share_label"].tolist(),
            textposition="top center",
            textfont=dict(
                family=design.TYPOGRAPHY["family"],
                color=design.COLORS["text"],
            ),
            line=dict(
                color=design.COLORS["primary"],
                width=design.CHARTS["tenure_line_width"],
                shape=design.CHARTS["tenure_step_shape"],
            ),
            marker=dict(
                size=design.CHARTS["tenure_marker_size"],
                color=design.COLORS["primary"],
                line=dict(
                    color=design.COLORS["surface"],
                    width=design.CHARTS["tenure_marker_line_width"],
                ),
            ),
            fill="tozeroy",
            fillcolor=area_fill,
            cliponaxis=False,
            customdata=frame[[TOTAL_SONGS_COLUMN]].to_numpy(),
            hovertemplate=(
                f"<b>%{{x}}</b><br>"
                f"{i18n.t('chart_axis_share')}: %{{text}}<br>"
                f"{i18n.t('chart_hover_songs')}: %{{customdata[0]}}"
                "<extra></extra>"
            ),
        )
    )
    fig.update_xaxes(
        title_text=None,
        type="category",
        showgrid=False,
    )
    fig.update_yaxes(
        title_text=i18n.t("chart_axis_share"),
        range=[
            0,
            axis_max * (1 + design.CHARTS["engagement_axis_headroom"]),
        ],
        showgrid=True,
        gridcolor=design.COLORS["grid"],
        ticksuffix="%",
    )
    fig.update_layout(
        margin=_chart_margin(design.CHARTS["bar_margin"], title),
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
        showlegend=False,
    )
    _render_figure(fig, showlegend=False)


def render_concentration_donut(df, title=None):
    """
    Render the Top 10 concentration share as a donut.

    The frame carries bucket (an i18n key), total_songs, views and
    view_share (0-100). Slices keep the frame order (#1 song, ranks 2-3,
    ranks 4-10, ranks 11-25, rest) instead of sorting by size, use the brand red palette
    from lightest to darkest so the #1 slice is the palest and the rest is
    the strongest red, and show label plus percentage inside, matching the
    continent and language donuts.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.view_concentration(). When None or empty,
        renders a placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return

    px = _plotly()
    frame = df.copy()
    frame["label"] = frame["bucket"].apply(_insight_label)
    fig = px.pie(
        frame,
        names="label",
        values=INSIGHT_SHARE_COLUMN,
        title=title,
        hole=design.CHARTS["donut_hole"],
        color_discrete_sequence=list(reversed(_red_palette(len(frame)))),
    )
    fig.update_traces(
        sort=False,
        direction="clockwise",
        textposition=design.CHARTS["donut_text_position"],
        textinfo=design.CHARTS["donut_text_info"],
        marker=dict(
            line=dict(
                color=design.COLORS["surface"],
                width=design.CHARTS["donut_border_width"],
            )
        ),
        hovertemplate=(
            f"<b>%{{label}}</b><br>"
            f"{i18n.t('chart_axis_share')}: %{{percent}}"
            "<extra></extra>"
        ),
    )
    fig.update_layout(
        margin=_chart_margin(design.CHARTS["donut_margin"], title),
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
    )
    if title:
        fig.update_layout(
            title=dict(
                text=f"<b>{title}</b>",
                font=dict(size=design.CHARTS["title_size"]),
            )
        )
    _render_figure(fig, showlegend=False)


def render_internationalization_donut(df, title=None):
    """
    Render the domestic vs international split as a two-colour donut.

    The frame carries bucket (an i18n key), total_songs, views and
    view_share (0-100). Domestic uses the brand red and international the
    brand blue, matching the home vs external semantic of the scene groups.
    Slices keep the frame order (domestic then international) and show the
    localized label and percentage inside.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.internationalization_share(). When None or
        empty, renders a placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return

    px = _plotly()
    frame = df.copy()
    frame["label"] = frame["bucket"].apply(_insight_label)
    colors = [
        design.COLORS["primary"]
        if str(bucket) == INSIGHT_DOMESTIC
        else design.COLORS["secondary"]
        for bucket in frame["bucket"]
    ]
    fig = px.pie(
        frame,
        names="label",
        values=INSIGHT_SHARE_COLUMN,
        title=title,
        hole=design.CHARTS["donut_hole"],
    )
    fig.update_traces(
        sort=False,
        direction="clockwise",
        marker=dict(
            colors=colors,
            line=dict(
                color=design.COLORS["surface"],
                width=design.CHARTS["donut_border_width"],
            ),
        ),
        textposition=design.CHARTS["donut_text_position"],
        textinfo=design.CHARTS["donut_text_info"],
        customdata=frame[[TOTAL_SONGS_COLUMN]].to_numpy(),
        hovertemplate=(
            f"<b>%{{label}}</b><br>"
            f"{i18n.t('chart_axis_share')}: %{{percent}}<br>"
            f"{i18n.t('chart_hover_songs')}: %{{customdata[0]}}"
            "<extra></extra>"
        ),
    )
    fig.update_layout(
        margin=_chart_margin(design.CHARTS["donut_margin"], title),
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
    )
    if title:
        fig.update_layout(
            title=dict(
                text=f"<b>{title}</b>",
                font=dict(size=design.CHARTS["title_size"]),
            )
        )
    _render_figure(fig, showlegend=False)


def render_artist_origin_chart(df, title=None):
    """
    Render artist origin as a 100% stacked horizontal bar.

    The frame carries bucket (an i18n key), total_songs, views, view_share
    (0-100) and group (red, blue, green or other). Segments keep the frame
    order, each segment shows its percentage inside and a colour legend
    built from the frame groups sits below the bar.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.artist_origin_share(). When None or empty,
        renders a placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df) or INSIGHT_GROUP_COLUMN not in df.columns:
        render_placeholder(i18n.t("coming_soon"))
        return

    import plotly.graph_objects as go

    frame = df.copy()
    frame["label"] = frame["bucket"].apply(_insight_label)
    frame["share_label"] = frame[INSIGHT_SHARE_COLUMN].apply(
        lambda value: i18n.format_percent(float(value) / 100.0)
    )
    palette = design.CHARTS["treemap_scene_colors"]
    fig = go.Figure()
    for index in range(len(frame)):
        row = frame.iloc[index]
        group = row[INSIGHT_GROUP_COLUMN]
        fig.add_trace(
            go.Bar(
                x=[float(row[INSIGHT_SHARE_COLUMN])],
                y=["origin"],
                orientation="h",
                width=design.CHARTS["artist_origin_bar_width"],
                text=[row["share_label"]],
                textposition="inside",
                insidetextanchor="middle",
                textfont=dict(
                    family=design.TYPOGRAPHY["family"],
                    color=design.COLORS["surface"],
                ),
                marker_color=palette.get(group, palette["other"]),
                customdata=[[row["label"], int(row[TOTAL_SONGS_COLUMN])]],
                hovertemplate=(
                    "<b>%{customdata[0]}</b><br>"
                    f"{i18n.t('chart_axis_share')}: %{{text}}<br>"
                    f"{i18n.t('chart_hover_songs')}: %{{customdata[1]}}"
                    "<extra></extra>"
                ),
                showlegend=False,
            )
        )
    fig.update_layout(
        barmode="stack",
        bargap=0,
        margin=_chart_margin(
            design.CHARTS["donut_margin"], title
        ),
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
    )
    fig.update_xaxes(
        range=[0, 100],
        ticksuffix="%",
        showgrid=False,
        zeroline=False,
    )
    fig.update_yaxes(visible=False)
    _render_figure(
        fig,
        showlegend=False,
        height=design.CHARTS["artist_origin_height"],
    )
    entries = []
    seen = set()
    for index in range(len(frame)):
        key = frame.iloc[index]["bucket"]
        group = frame.iloc[index][INSIGHT_GROUP_COLUMN]
        if key in seen:
            continue
        seen.add(key)
        entries.append((key, group))
    items = "".join(
        '<span class="scene-legend-item">'
        '<span class="scene-legend-swatch" '
        f'style="background:{palette[group]}"></span>'
        f"{html.escape(i18n.t(key))}</span>"
        for key, group in entries
    )
    st.markdown(
        f'<div class="insight-legend">{items}</div>',
        unsafe_allow_html=True,
    )


def render_genre_share_treemap(df, title=None, legend_keys=None):
    """
    Render the Top genres share as a treemap colored by genre group.

    The frame carries bucket, total_songs, views, view_share (0-100) and
    group: red for the market's core genres, blue for global genres,
    Multi-genre and other Latin scene genres, green for other world scenes
    and grey for the Other bucket. Block area is the view share and each
    block shows its label plus localized percentage.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.granular_genre_share(). When None, empty or
        missing the group column, renders a placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.
    legend_keys : tuple of str, optional
        Four i18n keys for the red, blue, green and grey legend entries.
        Defaults to the local/generic Top genres legend.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df) or INSIGHT_GROUP_COLUMN not in df.columns:
        render_placeholder(i18n.t("coming_soon"))
        return

    px = _plotly()
    frame = df.copy()
    frame["label"] = frame["bucket"].apply(_insight_label)
    frame["share_label"] = frame[INSIGHT_SHARE_COLUMN].apply(
        lambda value: i18n.format_percent(float(value) / 100.0)
    )
    frame["views_label"] = frame["views"].apply(i18n.format_compact)
    palette = design.CHARTS["treemap_scene_colors"]
    color_map = {
        INSIGHT_GROUP_RED: palette["red"],
        INSIGHT_GROUP_BLUE: palette["blue"],
        INSIGHT_GROUP_GREEN: palette["green"],
        INSIGHT_GROUP_OTHER: palette["other"],
    }
    fig = px.treemap(
        frame,
        path=["label"],
        values=INSIGHT_SHARE_COLUMN,
        color=INSIGHT_GROUP_COLUMN,
        color_discrete_map=color_map,
        custom_data=[
            "share_label",
            TOTAL_SONGS_COLUMN,
            "views_label",
        ],
        title=title,
    )
    fig.update_traces(
        marker=dict(
            cornerradius=design.CHARTS["treemap_corner_radius"],
            pad=design.CHARTS["treemap_pad"],
            line=dict(
                color=design.COLORS["surface"],
                width=design.CHARTS["treemap_border_width"],
            ),
        ),
        textinfo=design.CHARTS["treemap_text_info"],
        texttemplate=design.CHARTS["insight_treemap_text_template"],
        textfont=dict(
            size=design.CHARTS["treemap_text_size"],
            color=design.CHARTS["treemap_text_color"],
            family=design.TYPOGRAPHY["family"],
        ),
        pathbar=dict(visible=design.CHARTS["treemap_pathbar_visible"]),
        root=dict(color=design.COLORS["surface"]),
        hovertemplate=(
            f"<b>%{{label}}</b><br>"
            f"{i18n.t('chart_axis_share')}: %{{customdata[0]}}<br>"
            f"{i18n.t('chart_hover_songs')}: %{{customdata[1]}}<br>"
            f"{i18n.t('chart_axis_views')}: %{{customdata[2]}}"
            "<extra></extra>"
        ),
    )
    fig.update_layout(
        margin=_chart_margin(design.CHARTS["treemap_margin"], title),
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
    )
    _render_figure(
        fig,
        showlegend=False,
        height=design.CHARTS["treemap_height"],
    )
    _render_genre_color_legend(legend_keys)


def _render_genre_color_legend(legend_keys=None):
    """Render the red/blue/green/grey legend below the Top genres treemap."""
    palette = design.CHARTS["treemap_scene_colors"]
    keys = legend_keys or (
        "genre_legend_red",
        "genre_legend_blue",
        "genre_legend_green",
        "genre_legend_grey",
    )
    entries = tuple(zip(("red", "blue", "green", "other"), keys))
    items = "".join(
        '<span class="scene-legend-item">'
        '<span class="scene-legend-swatch" '
        f'style="background:{palette[group]}"></span>'
        f"{html.escape(i18n.t(key))}</span>"
        for group, key in entries
    )
    st.markdown(
        f'<div class="insight-legend">{items}</div>',
        unsafe_allow_html=True,
    )


def render_genre_engagement_chart(df, title=None):
    """
    Render genre engagement as horizontal bars with a mean benchmark line.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.genre_engagement(): columns GENRE_COLUMN,
        ENGAGEMENT_COLUMN and TOTAL_SONGS_COLUMN. When None or empty, renders
        a placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return

    px = _plotly()
    frame = df.copy()
    frame[ENGAGEMENT_COLUMN] = frame[ENGAGEMENT_COLUMN].fillna(0.0)
    frame["label"] = frame[GENRE_COLUMN].apply(_genre_label)
    frame["engagement_label"] = frame[ENGAGEMENT_COLUMN].apply(
        _format_engagement
    )
    average = frame[ENGAGEMENT_COLUMN].mean()
    axis_max = max(
        float(frame[ENGAGEMENT_COLUMN].max()),
        design.CHARTS["engagement_axis_floor"],
    )
    fig = px.bar(
        frame,
        x=ENGAGEMENT_COLUMN,
        y="label",
        orientation="h",
        text="engagement_label",
        custom_data=frame[[TOTAL_SONGS_COLUMN]],
        title=title,
        color_discrete_sequence=[design.COLORS["primary"]],
    )
    fig.update_traces(
        textposition="outside",
        textfont=dict(color=design.COLORS["text"]),
        marker=dict(
            line=dict(color=design.COLORS["surface"], width=0),
            cornerradius=design.CHARTS["bar_corner_radius"],
        ),
        hovertemplate=(
            f"<b>%{{y}}</b><br>"
            f"{i18n.t('column_engagement')}: %{{text}}<br>"
            f"{i18n.t('chart_hover_songs')}: %{{customdata[0]}}"
            "<extra></extra>"
        ),
    )
    fig.add_vline(
        x=average,
        line_width=design.CHARTS["engagement_line_width"],
        line_dash=design.CHARTS["engagement_line_dash"],
        line_color=design.COLORS["warn"],
        annotation_text=(
            f"{i18n.t('chart_avg_label')}: {_format_engagement(average)}"
        ),
        annotation_position=design.CHARTS["engagement_annotation_position"],
        annotation_yshift=design.CHARTS["engagement_annotation_yshift"],
        annotation_bgcolor=design.COLORS["surface"],
        annotation_font_color=design.COLORS["text"],
    )
    fig.update_layout(
        yaxis=dict(autorange="reversed"),
        xaxis_title=None,
        yaxis_title=None,
        margin=_chart_margin(design.CHARTS["bar_margin"], title),
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
    )
    fig.update_xaxes(
        showgrid=False,
        showticklabels=False,
        range=[
            0,
            axis_max * (1 + design.CHARTS["engagement_axis_headroom"]),
        ],
    )
    _render_figure(fig, showlegend=False)


def render_collaboration_chart(df, title=None):
    """
    Render solo vs collaboration average views and engagement in two panels.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.collaboration_stats(): columns
        COLLAB_TYPE_COLUMN, COLLAB_AVG_VIEWS_COLUMN and
        COLLAB_AVG_ENGAGEMENT_COLUMN. When None or empty, renders a
        placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return

    from plotly.subplots import make_subplots
    import plotly.graph_objects as go

    frame = df.copy()
    frame["label"] = frame[COLLAB_TYPE_COLUMN].apply(_collaboration_label)
    frame["views_label"] = frame[COLLAB_AVG_VIEWS_COLUMN].apply(
        i18n.format_compact
    )
    frame["engagement_label"] = frame[COLLAB_AVG_ENGAGEMENT_COLUMN].apply(
        _format_engagement
    )

    fig = make_subplots(
        rows=1,
        cols=2,
        subplot_titles=(
            i18n.t("chart_avg_views"),
            i18n.t("chart_avg_engagement"),
        ),
    )
    fig.add_trace(
        go.Bar(
            x=frame["label"],
            y=frame[COLLAB_AVG_VIEWS_COLUMN],
            text=frame["views_label"],
            textposition="outside",
            textfont=dict(color=design.COLORS["text"]),
            marker=dict(
                color=design.COLORS["primary"],
                cornerradius=design.CHARTS["bar_corner_radius"],
                line=dict(color=design.COLORS["surface"], width=0),
            ),
            hovertemplate=(
                f"<b>%{{x}}</b><br>"
                f"{i18n.t('chart_avg_views')}: %{{text}}"
                "<extra></extra>"
            ),
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Bar(
            x=frame["label"],
            y=frame[COLLAB_AVG_ENGAGEMENT_COLUMN],
            text=frame["engagement_label"],
            textposition="outside",
            textfont=dict(color=design.COLORS["text"]),
            marker=dict(
                color=design.COLORS["secondary"],
                cornerradius=design.CHARTS["bar_corner_radius"],
                line=dict(color=design.COLORS["surface"], width=0),
            ),
            hovertemplate=(
                f"<b>%{{x}}</b><br>"
                f"{i18n.t('chart_avg_engagement')}: %{{text}}"
                "<extra></extra>"
            ),
        ),
        row=1,
        col=2,
    )
    fig.update_layout(
        title_text=title,
        showlegend=False,
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
        margin=design.CHARTS["collaboration_margin"],
    )
    fig.update_yaxes(showgrid=False, showticklabels=False)
    fig.update_xaxes(showgrid=False)
    _render_figure(fig, showlegend=False)


def render_longevity_scatter(df, title=None):
    """
    Render rank vs weeks on chart as a bubble scatter sized by views.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.chart_longevity(): columns rank,
        periods_on_chart, views, song and artist. When None or empty, renders
        a placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return

    px = _plotly()
    fig = px.scatter(
        df,
        x=COL["periods_on_chart"],
        y=COL["rank"],
        size=COL["views"],
        color=COL["periods_on_chart"],
        size_max=design.CHARTS["scatter_max_size"],
        color_continuous_scale=_longevity_colorscale(),
        hover_name=COL["song"],
        hover_data={
            COL["artist"]: True,
            COL["views"]: design.CHARTS["views_hover_format"],
            COL["periods_on_chart"]: True,
            COL["rank"]: True,
        },
        labels={
            COL["periods_on_chart"]: i18n.t("chart_axis_periods"),
            COL["rank"]: i18n.t("chart_axis_rank"),
            COL["views"]: i18n.t("chart_axis_views"),
            COL["song"]: i18n.t("column_song"),
            COL["artist"]: i18n.t("chart_axis_artist"),
        },
        log_y=design.CHARTS["longevity_log_y"],
        title=title,
    )
    fig.update_traces(
        marker=dict(
            line=dict(
                width=design.CHARTS["scatter_border_width"],
                color=design.COLORS["surface"],
            ),
            opacity=design.CHARTS["scatter_opacity"],
        )
    )
    fig.update_yaxes(
        autorange="reversed",
        title_text=i18n.t("chart_axis_rank"),
        showgrid=True,
        gridcolor=design.COLORS["grid"],
        tickmode="array",
        tickvals=design.CHARTS["longevity_rank_ticks"],
        ticktext=[
            str(value) for value in design.CHARTS["longevity_rank_ticks"]
        ],
    )
    fig.update_xaxes(
        title_text=i18n.t("chart_axis_periods"),
        showgrid=False,
    )
    fig.update_layout(
        coloraxis_showscale=False,
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
        margin=_chart_margin(design.CHARTS["bar_margin"], title),
    )
    _render_figure(
        fig,
        showlegend=False,
        height=design.CHARTS["longevity_height"],
    )


def render_continent_donut(df, title=None):
    """
    Render the continent distribution as a donut chart.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.continent_distribution(): columns
        CONTINENT_COLUMN and TOTAL_SONGS_COLUMN. Top buckets are sorted
        descending and the aggregated Other slice, when present, is last.
        When None or empty, renders a placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return

    px = _plotly()
    frame = df.copy()
    frame["label"] = frame[CONTINENT_COLUMN].apply(_continent_label)
    fig = px.pie(
        frame,
        names="label",
        values=TOTAL_SONGS_COLUMN,
        title=title,
        hole=design.CHARTS["donut_hole"],
        color_discrete_sequence=_red_palette(len(frame)),
    )
    fig.update_traces(
        textposition=design.CHARTS["donut_text_position"],
        textinfo=design.CHARTS["donut_text_info"],
        marker=dict(
            line=dict(
                color=design.COLORS["surface"],
                width=design.CHARTS["donut_border_width"],
            )
        ),
        hovertemplate=(
            f"<b>%{{label}}</b><br>"
            f"{i18n.t('chart_hover_songs')}: %{{value}}<br>"
            f"{i18n.t('chart_hover_percentage')}: %{{percent}}"
            "<extra></extra>"
        ),
    )
    fig.update_layout(
        margin=_chart_margin(design.CHARTS["donut_margin"], title),
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
    )
    if title:
        fig.update_layout(
            title=dict(
                text=f"<b>{title}</b>",
                font=dict(size=design.CHARTS["title_size"]),
            )
        )
    _render_figure(fig, showlegend=False)


def render_genre_treemap(df, title=None, market=None):
    """
    Render the genre distribution as a treemap.

    For Global (or an unknown market), real genres use discrete brand-red
    shades ranked by total_songs. For a country market with scene tiers,
    each block uses the flat solid color of its scene group (red, blue,
    green or neutral other) with no gradient, and a legend below the
    treemap explains the groups; the Other block stays neutral grey in both
    modes. Each block shows its translated label and the song count, so the
    ranking is readable without hovering.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.genre_distribution(): columns GENRE_COLUMN,
        TOTAL_SONGS_COLUMN and GENRE_SCENE_COLUMN. Genres are sorted
        descending and the aggregated Other block, when present, is last.
        When None or empty, renders a placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.
    market : str, optional
        Selected market key. Country markets with scene tiers enable the
        scene-group colors and legend; Global keeps the red shades.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return

    frame = df.copy()
    frame["label"] = frame[GENRE_COLUMN].apply(_genre_label)
    if scenes.has_market_scenes(market):
        scene_values = (
            frame[GENRE_SCENE_COLUMN].tolist()
            if GENRE_SCENE_COLUMN in frame.columns
            else [""] * len(frame)
        )
        frame["scene_group"] = [
            scenes.group_for_scene(value, market)
            for value in scene_values
        ]
        color_map = _scene_color_map(frame)
    else:
        color_map = _treemap_color_map(
            frame, GENRE_COLUMN, GENRE_OTHER
        )
    _render_treemap(frame, color_map, title)
    if scenes.has_market_scenes(market):
        _render_scene_legend(market)


def render_language_treemap(df, title=None, key=None, market=None):
    """
    Render the audio language distribution as a treemap.

    Outside India, real languages use discrete brand-red shades ranked by
    total_songs, while the aggregated Other block stays neutral grey. For
    the India market the chart uses solid colors without a gradient: red for
    Indian languages, blue for every other language (for example English)
    and grey for Other, with a matching color legend below. The calculation
    already resolved ISO codes to readable names; only Other is translated
    here.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.language_distribution(): columns
        LANGUAGE_COLUMN and TOTAL_SONGS_COLUMN. When None or empty, renders a
        placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.
    key : str, optional
        Unique Streamlit widget key, needed when the same chart also renders
        on another tab.
    market : str, optional
        Selected market key; India enables the solid red/blue/grey grouping.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return

    frame = df.copy()
    frame["label"] = frame[LANGUAGE_COLUMN].apply(_language_label)
    if market == INDIA_MARKET:
        palette = design.CHARTS["treemap_scene_colors"]
        color_map = {}
        for value, label in zip(frame[LANGUAGE_COLUMN], frame["label"]):
            name = str(value).strip()
            if name.casefold() == LANGUAGE_OTHER:
                color_map[label] = palette["other"]
            elif name in INDIAN_LANGUAGES:
                color_map[label] = palette["red"]
            else:
                color_map[label] = palette["blue"]
    else:
        color_map = _treemap_color_map(
            frame, LANGUAGE_COLUMN, LANGUAGE_OTHER
        )
    _render_treemap(frame, color_map, title, key=key)
    if market == INDIA_MARKET:
        _render_language_color_legend()


def _render_language_color_legend():
    """Render the red/blue/grey legend for the India Audio language chart."""
    palette = design.CHARTS["treemap_scene_colors"]
    entries = (
        ("red", "language_legend_india"),
        ("blue", "language_legend_other"),
        ("other", "language_legend_grey"),
    )
    items = "".join(
        '<span class="scene-legend-item">'
        '<span class="scene-legend-swatch" '
        f'style="background:{palette[group]}"></span>'
        f"{html.escape(i18n.t(key))}</span>"
        for group, key in entries
    )
    st.markdown(
        f'<div class="insight-legend">{items}</div>',
        unsafe_allow_html=True,
    )


def render_language_donut(df, title=None):
    """
    Render the audio language distribution as a donut chart.

    Slices use the brand-red palette, except the aggregated Other bucket,
    which stays neutral so it does not compete with the languages. The
    calculation already resolved ISO codes to readable names; only Other is
    translated here.

    Parameters
    ----------
    df : pandas.DataFrame or None
        Output of calculations.language_distribution(): columns
        LANGUAGE_COLUMN and TOTAL_SONGS_COLUMN. When None or empty, renders a
        placeholder.
    title : str, optional
        Standalone chart title. When omitted, the card supplies it.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if _is_empty(df):
        render_placeholder(i18n.t("coming_soon"))
        return

    px = _plotly()
    frame = df.copy()
    frame["label"] = frame[LANGUAGE_COLUMN].apply(_language_label)
    colors = _language_colors(frame)
    frame["text"] = _language_text(frame)
    fig = px.pie(
        frame,
        names="label",
        values=TOTAL_SONGS_COLUMN,
        title=title,
        hole=design.CHARTS["donut_hole"],
        color_discrete_sequence=colors,
    )
    fig.update_traces(
        text=frame["text"],
        textposition=design.CHARTS["donut_text_position"],
        textinfo=design.CHARTS["language_text_info"],
        marker=dict(
            colors=colors,
            line=dict(
                color=design.COLORS["surface"],
                width=design.CHARTS["donut_border_width"],
            ),
        ),
        hovertemplate=(
            f"<b>%{{label}}</b><br>"
            f"{i18n.t('chart_hover_songs')}: %{{value}}<br>"
            f"{i18n.t('chart_hover_percentage')}: %{{percent}}"
            "<extra></extra>"
        ),
    )
    fig.update_layout(
        margin=_chart_margin(design.CHARTS["donut_margin"], title),
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
    )
    _render_figure(fig, showlegend=False)


# ============================================================================
# HELPERS
# ============================================================================
def _is_empty(df):
    """Return True when ``df`` is None or has no rows."""
    return df is None or df.empty


def _chart_margin(base_margin, title):
    """Return the chart margin, tightening the top when there is no title."""
    margin = dict(base_margin)
    if not title:
        margin["t"] = design.CHARTS["compact_margin_top"]
    return margin


def _plotly():
    """Import plotly.express lazily so placeholders need no Plotly."""
    import plotly.express as px

    return px


def _bar_labels(x, y):
    """Return translated axis labels for a bar chart."""
    # "artist" and "song" are the stable logical names produced by
    # extractor.py. schema.TABLES maps these logical names to the physical
    # .db columns, not the other way around.
    labels = {y: i18n.t("chart_axis_views")}
    if x == "artist":
        labels[x] = i18n.t("chart_axis_artist")
    elif x == "song":
        labels[x] = i18n.t("column_song")
    return labels


def _insight_label(bucket):
    """Return the visible label for a country-insight bucket."""
    key = str(bucket)
    if key.strip().casefold() == GENRE_OTHER:
        return i18n.t("genre_other")
    if key.startswith(("insight_", "scene_")):
        return i18n.t(key)
    return key


def _continent_label(continent):
    """Return the translated label for a continent bucket."""
    key = str(continent).strip().lower().replace(" ", "_")
    return i18n.t(f"continent_{key}")


def _genre_label(genre):
    """Return the translated label for a genre bucket."""
    if str(genre).strip().casefold() == GENRE_OTHER:
        return i18n.t("genre_other")
    return str(genre)


def _language_label(language):
    """Return the translated label for an audio language bucket."""
    if str(language).strip().casefold() == LANGUAGE_OTHER:
        return i18n.t("language_other")
    return str(language)


_VIDEO_TYPE_LABEL_KEYS = {
    VIDEO_TYPE_OFFICIAL: "video_type_official",
    VIDEO_TYPE_LYRIC: "video_type_lyric",
    VIDEO_TYPE_LIVE: "video_type_live",
    VIDEO_TYPE_OTHER: "video_type_other",
}


def _video_type_label(video_type):
    """Return the translated label for a video type key."""
    key = str(video_type).strip().casefold()
    i18n_key = _VIDEO_TYPE_LABEL_KEYS.get(key)
    return i18n.t(i18n_key) if i18n_key else str(video_type)


_COLLAB_LABEL_KEYS = {
    COLLAB_SOLO: "collab_solo",
    COLLAB_COLLAB: "collab_collab",
}


def _collaboration_label(collab_type):
    """Return the translated label for a collaboration type key."""
    key = str(collab_type).strip().casefold()
    i18n_key = _COLLAB_LABEL_KEYS.get(key)
    return i18n.t(i18n_key) if i18n_key else str(collab_type)


def _format_engagement(value):
    """Return a localized percentage label for an engagement percentage."""
    return i18n.format_percent(
        value / 100.0,
        decimals=design.CHARTS["engagement_decimals"],
    )


def _treemap_colors(values):
    """Return brand-red tints ranked by descending value."""
    palette = _treemap_palette(len(values))
    ranks = (
        values.fillna(0)
        .rank(method="first", ascending=False)
        .astype(int)
        - 1
    )
    return [palette[rank] for rank in ranks]


def _treemap_color_map(frame, bucket_column, other_key):
    """Return a label-to-color map with a neutral color for Other."""
    is_other = (
        frame[bucket_column].astype(str).str.strip().str.casefold()
        == other_key
    )
    reds = _treemap_colors(frame.loc[~is_other, TOTAL_SONGS_COLUMN])
    color_map = {}
    red_index = 0
    for label, other in zip(frame["label"], is_other):
        if other:
            color_map[label] = design.COLORS["neutral"]
        else:
            color_map[label] = reds[red_index]
            red_index += 1
    return color_map


def _scene_color_map(frame):
    """Return a label-to-color map with one flat color per scene tier."""
    palette = design.CHARTS["treemap_scene_colors"]
    other = palette[scenes.SCENE_OTHER_GROUP]
    return {
        label: palette.get(group, other)
        for label, group in zip(frame["label"], frame["scene_group"])
    }


def _render_scene_legend(market):
    """Render the colour legend for the market scene tiers."""
    entries = scenes.legend_entries(market)
    if not entries:
        return
    palette = design.CHARTS["treemap_scene_colors"]
    items = "".join(
        '<span class="scene-legend-item">'
        '<span class="scene-legend-swatch" '
        f'style="background:{palette[group]}"></span>'
        f"{html.escape(i18n.t(key))}</span>"
        for group, key in entries
    )
    st.markdown(
        f'<div class="scene-legend">{items}</div>',
        unsafe_allow_html=True,
    )


def _render_treemap(frame, color_map, title, key=None):
    """Draw a treemap from a frame with label and total_songs columns."""
    px = _plotly()
    fig = px.treemap(
        frame,
        path=["label"],
        values=TOTAL_SONGS_COLUMN,
        color="label",
        color_discrete_map=color_map,
        title=title,
    )
    fig.update_traces(
        marker=dict(
            cornerradius=design.CHARTS["treemap_corner_radius"],
            pad=design.CHARTS["treemap_pad"],
            line=dict(
                color=design.COLORS["surface"],
                width=design.CHARTS["treemap_border_width"],
            ),
        ),
        textinfo=design.CHARTS["treemap_text_info"],
        texttemplate=design.CHARTS["treemap_text_template"],
        textfont=dict(
            size=design.CHARTS["treemap_text_size"],
            color=design.CHARTS["treemap_text_color"],
            family=design.TYPOGRAPHY["family"],
        ),
        pathbar=dict(visible=design.CHARTS["treemap_pathbar_visible"]),
        root=dict(color=design.COLORS["surface"]),
        hovertemplate=(
            f"<b>%{{label}}</b><br>"
            f"{i18n.t('chart_hover_songs')}: %{{value}}"
            "<extra></extra>"
        ),
    )
    fig.update_layout(
        margin=_chart_margin(design.CHARTS["treemap_margin"], title),
        paper_bgcolor=design.COLORS["surface"],
        plot_bgcolor=design.COLORS["surface"],
        font=dict(
            family=design.TYPOGRAPHY["family"],
            color=design.COLORS["text"],
        ),
    )
    if title:
        fig.update_layout(
            title=dict(
                text=f"<b>{title}</b>",
                font=dict(size=design.CHARTS["title_size"]),
            )
        )
    _render_figure(
        fig,
        showlegend=False,
        height=design.CHARTS["treemap_height"],
        key=key,
    )


def _treemap_palette(count):
    """Return ``count`` deep-red tints, darkest first."""
    import plotly.colors as pc

    base = pc.hex_to_rgb(design.COLORS["primary"])
    dark_base = pc.hex_to_rgb(design.COLORS["text"])
    dark = _rgb_string(
        pc.find_intermediate_color(
            dark_base,
            base,
            design.CHARTS["treemap_dark_tint"],
            colortype="tuple",
        )
    )
    scale = [[0.0, dark], [1.0, design.COLORS["primary"]]]
    points = [1.0] if count <= 1 else [
        index / (count - 1) for index in range(count)
    ]
    return pc.sample_colorscale(scale, points)


def _treemap_colorscale():
    """Return a continuous brand-red scale for the treemap blocks."""
    import plotly.colors as pc

    surface = pc.hex_to_rgb(design.COLORS["surface"])
    base = pc.hex_to_rgb(design.COLORS["primary"])
    dark_base = pc.hex_to_rgb(design.COLORS["text"])
    light = _rgb_string(
        pc.find_intermediate_color(
            surface,
            base,
            design.CHARTS["treemap_light_tint"],
            colortype="tuple",
        )
    )
    dark = _rgb_string(
        pc.find_intermediate_color(
            dark_base,
            base,
            design.CHARTS["treemap_dark_tint"],
            colortype="tuple",
        )
    )
    return pc.make_colorscale([light, design.COLORS["primary"], dark])


def _red_palette(count):
    """Return ``count`` brand-red tints, darkest first."""
    import plotly.colors as pc

    base = pc.hex_to_rgb(design.COLORS["primary"])
    surface = pc.hex_to_rgb(design.COLORS["surface"])
    light = _rgb_string(
        pc.find_intermediate_color(
            surface,
            base,
            design.CHARTS["red_min_tint"],
            colortype="tuple",
        )
    )
    scale = [[0.0, light], [1.0, design.COLORS["primary"]]]
    points = [1.0] if count <= 1 else [
        index / (count - 1) for index in range(count)
    ]
    return pc.sample_colorscale(scale, points)[::-1]


def _rgb_string(rgb):
    """Return a Plotly rgb() string from an (r, g, b) tuple."""
    red, green, blue = (int(round(channel)) for channel in rgb)
    return f"rgb({red},{green},{blue})"


def _longevity_colorscale():
    """Return a brand-red continuous scale for the longevity scatter."""
    colors = _red_palette(2)
    return [[0.0, colors[1]], [1.0, colors[0]]]


def _language_text(frame):
    """Return inside labels, hiding slices below the minimum share."""
    total = frame[TOTAL_SONGS_COLUMN].sum()
    if not total:
        return [""] * len(frame)
    minimum = design.CHARTS["language_label_min_share"]
    labels = []
    for label, value in zip(frame["label"], frame[TOTAL_SONGS_COLUMN]):
        share = value / total
        if share < minimum:
            labels.append("")
        else:
            labels.append(
                f"{label}<br>{i18n.format_percent(share, decimals=0)}"
            )
    return labels


def _language_colors(frame):
    """Return brand-red colors for languages and a neutral Other slice."""
    is_other = (
        frame[LANGUAGE_COLUMN].astype(str).str.strip().str.casefold()
        == LANGUAGE_OTHER
    )
    main_count = int((~is_other).sum())
    reds = _red_palette(main_count) if main_count else []
    colors = []
    red_index = 0
    for other in is_other:
        if other:
            colors.append(design.COLORS["neutral"])
        else:
            colors.append(reds[red_index])
            red_index += 1
    return colors


def _render_figure(fig, *, showlegend=None, height=None, key=None):
    """Apply the design tokens and send the figure to Streamlit."""
    fig.update_layout(
        height=design.CHARTS["height"] if height is None else height,
        showlegend=(
            design.CHARTS["show_legend"]
            if showlegend is None
            else showlegend
        ),
        colorway=design.CHARTS["palette"],
    )
    if key is None:
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.plotly_chart(fig, use_container_width=True, key=key)
