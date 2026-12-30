"""
KPI Cards
============================================================================
Renders the KPI row from the metrics frame produced by calculations.metrics().
The component only lays out labels and formatted values; it does not compute,
format or choose colors.

Features
--------
- render_kpis(): KPI cards in st.columns.
- Placeholder "—" when metrics is None, empty or lacks a metric key.
- Key-based lookup, so metric order never changes which card gets a value.
- Native bordered containers use the KPI classes defined in components/theme.py.

Dependencies
------------
- Internal: config.design, config.i18n.
- External: streamlit.
- Downstream: pages/1_summary.py.

Requirements
------------
- streamlit.

Notes
-----
- metrics is the output of calculations.metrics(df). When a metric key is
  missing (for example, an optional column), that card shows
  i18n.EMPTY_VALUE.
- Lookup is by the "metric" column, not by row position. A frame ordered
  views, artists, songs, countries still places each value on its own card.
- Labels come from i18n.t(), numbers from i18n.format_compact() and colors
  from design.COLORS. No literals for any of them here.
- KPIS and design.LAYOUT["kpi_columns"] must stay in sync. If there are
  more KPIs than columns, render_kpis() emits a warning and drops the
  extra cards instead of silently losing them.
- The df argument is kept for signature stability; metrics carries the
  values and pages do not need to compute them again.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import warnings

import streamlit as st

from config import constants, design, i18n


# ============================================================================
# KPI DEFINITIONS
# ============================================================================
# Metric keys must match the "metric" values returned by calculations.metrics().
KPIS = [
    {"key": "songs", "label_key": "kpi_songs", "color_key": "primary"},
    {"key": "artists", "label_key": "kpi_artists", "color_key": "secondary"},
    {"key": "views", "label_key": "kpi_views", "color_key": "good"},
    {"key": "countries", "label_key": "kpi_countries", "color_key": "neutral"},
]

# Fourth-tab KPI groups. Definitions stay here so labels, formats and colors
# never leak into app.py; keys match calculations.engagement_quality() and
# calculations.brazil_core_stats().
ENGAGEMENT_QUALITY_KPIS = [
    {
        "key": constants.INSIGHT_VALID_ENGAGEMENT,
        "label_key": "insight_valid_engagement",
        "color_key": "primary",
        "format": "percent",
    },
    {
        "key": constants.INSIGHT_COMMENTS_PER_1K,
        "label_key": "insight_comments_per_1k",
        "color_key": "secondary",
        "format": "decimal",
    },
]

BRAZIL_CORE_KPIS = [
    {
        "key": constants.INSIGHT_CORE_SONGS,
        "label_key": "insight_core_songs",
        "color_key": "primary",
        "format": "compact",
    },
    {
        "key": constants.INSIGHT_CORE_VIEW_SHARE,
        "label_key": "insight_core_view_share",
        "color_key": "secondary",
        "format": "percent",
    },
    {
        "key": constants.INSIGHT_CORE_AVG_VIEWS,
        "label_key": "insight_core_avg_views",
        "color_key": "good",
        "format": "compact",
    },
]


# ============================================================================
# PUBLIC API
# ============================================================================
def render_kpis(df, metrics=None):
    """
    Render the KPI row.

    Parameters
    ----------
    df : pandas.DataFrame
        Normalised frame from data_loader.load(). Unused today; kept for
        signature stability.
    metrics : pandas.DataFrame or None
        Output of calculations.metrics(df). When None, empty or missing a
        metric key, that card renders i18n.EMPTY_VALUE.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if len(KPIS) > design.LAYOUT["kpi_columns"]:
        warnings.warn(
            f"KPIS has {len(KPIS)} entries but kpi_columns is "
            f"{design.LAYOUT['kpi_columns']}; extra KPIs will not render.",
            stacklevel=2,
        )
    columns = st.columns(design.LAYOUT["kpi_columns"])
    for index, column in enumerate(columns):
        if index >= len(KPIS):
            break
        label = _label_for(index)
        value = _value_for(index, metrics)
        color = _color_for(index)
        with column:
            with st.container(border=True):
                st.markdown(
                    _card_html(label, value, color),
                    unsafe_allow_html=True,
                )


def render_metric_kpis(metrics, definitions):
    """
    Render a KPI row from an arbitrary metrics frame and definition list.

    Parameters
    ----------
    metrics : pandas.DataFrame or None
        Two-column frame (metric, value), for example the output of
        calculations.engagement_quality() or calculations.brazil_core_stats().
    definitions : list of dict
        Each dict carries key (metric name), label_key (i18n key),
        color_key (design.COLORS key) and format (compact, percent or
        decimal). Percent values are stored as 0-100 numbers.

    Returns
    -------
    None
        Renders directly into the Streamlit layout.
    """
    if not definitions:
        return
    columns = st.columns(len(definitions))
    for column, definition in zip(columns, definitions):
        value = _definition_value(metrics, definition)
        with column:
            with st.container(border=True):
                st.markdown(
                    _card_html(
                        i18n.t(definition["label_key"]),
                        value,
                        design.COLORS[definition["color_key"]],
                    ),
                    unsafe_allow_html=True,
                )


# ============================================================================
# CARD HELPERS
# ============================================================================
def _definition_value(metrics, definition):
    """Return the formatted value for one metric definition."""
    if metrics is None or metrics.empty:
        return i18n.EMPTY_VALUE
    if "metric" not in metrics.columns or "value" not in metrics.columns:
        return i18n.EMPTY_VALUE
    matches = metrics.loc[metrics["metric"] == definition["key"], "value"]
    if matches.empty:
        return i18n.EMPTY_VALUE
    value = matches.iloc[0]
    kind = definition.get("format", "compact")
    if kind == "percent":
        return i18n.format_percent(float(value) / 100.0, decimals=1)
    if kind == "decimal":
        return i18n.format_number(float(value), decimals=2)
    return i18n.format_compact(value)


def _card_html(label, value, color):
    """Return the label/value HTML for one KPI card with breathing room."""
    return (
        '<div style="display: flex; flex-direction: column; '
        'padding: 0.5rem 0 0.75rem 0;">\n'
        f'  <div class="kpi-label" style="margin: 0; padding: 0; '
        f'line-height: 1.2; font-size: 0.75rem;">{label}</div>\n'
        f'  <div class="kpi-value" style="color: {color}; margin: 0; '
        f'padding: 0; line-height: 1.1; margin-top: 4px; '
        f'font-size: 2rem;">{value}</div>\n'
        '</div>'
    )


def _label_for(index):
    """Return the translated label for the KPI at ``index``."""
    if index >= len(KPIS):
        return ""
    return i18n.t(KPIS[index]["label_key"])


def _value_for(index, metrics):
    """
    Return the formatted value for the KPI at ``index``.

    Lookup is by metric key, not by row position: the metrics frame is a
    set of metrics, not a layout. Missing or empty metrics render the
    placeholder.
    """
    if index >= len(KPIS):
        return i18n.EMPTY_VALUE
    if metrics is None or metrics.empty:
        return i18n.EMPTY_VALUE
    if "metric" not in metrics.columns or "value" not in metrics.columns:
        return i18n.EMPTY_VALUE
    matches = metrics.loc[metrics["metric"] == KPIS[index]["key"], "value"]
    if matches.empty:
        return i18n.EMPTY_VALUE
    return i18n.format_compact(matches.iloc[0])


def _color_for(index):
    """Return the CSS color for the KPI at ``index``."""
    if index >= len(KPIS):
        return design.COLORS["neutral"]
    return design.COLORS[KPIS[index]["color_key"]]
