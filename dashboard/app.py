"""
App Entry Point
============================================================================
Minimal bootstrap: configure the page, inject the theme, load the latest
weekly data and render the product header with the YouTube mark. Pages,
navigation and selectors are added later; this file only proves the data
pipeline works end to end.

Features
--------
- Page configuration and theme injection.
- Product header with an inline YouTube mark, a bold wordmark and a
  shared-style suffix, composed from i18n and design tokens.
- Sidebar language selector that switches the whole UI in real time.
- Sidebar market selector (Global plus the eight country charts) that loads
  the matching table from the weekly database.
- One end-to-end load through utils.data_loader for the default range.
- Card-based layout: KPIs and charts live in bordered cards with a title
  and subtitle.
- Tabs: Summary (KPIs, distributions, countries, video type and the
  full-width top songs table), Deep Dive (engagement, longevity, channel
  type, language, collaboration and the full-width engagement table),
  Country Insights (country markets only: views by scene, Top 10
  concentration, detailed genres, raw scenes, tenure, solo vs multi-artist,
  domestic vs international, engagement quality and, for Brazil only, the
  Brazilian core block) and
  Full Data (every chart entry in a sortable, fixed-height table). Global
  keeps the original three tabs.
- KPI cards fed by utils.calculations and analysis cards fed by the
  calculation helpers.
- Continent donut fed by calculations.continent_distribution().
- Genre treemap fed by calculations.genre_distribution(), with scene-based
  colors and legend for country markets.
- Top countries bar chart fed by calculations.top_countries().
- Top songs table fed by calculations.top_songs().
- Video type chart fed by calculations.video_type_stats().
- Genre engagement chart fed by calculations.genre_engagement().
- Engagement ranking table fed by calculations.top_songs_by_engagement().
- Collaboration chart fed by calculations.collaboration_stats().
- Longevity scatter fed by calculations.chart_longevity().
- Channel type chart fed by calculations.channel_type_stats().
- Audio language treemap fed by calculations.language_distribution().
- Full chart table fed by calculations.full_chart_data().
- A user-facing error instead of a traceback when the load fails.

Dependencies
------------
- Internal: config.constants, config.design, config.i18n,
  components.cards, components.charts, components.kpis, components.tables,
  components.theme, utils.calculations, utils.data_loader.
- External: streamlit.

Requirements
------------
- streamlit.
- requests and pandas (transitively, through utils.data_loader).

Notes
-----
- Temporary bootstrap. It has no navigation or pages yet; the only sidebar
  controls are the language and market selectors. KPIs and charts render
  with the data already loaded and are grouped into Summary, Deep Dive and
  Full Data tabs.
- calculations.metrics() fills the four KPI keys. When an optional column
  is absent, its card shows the placeholder instead of failing.
- The broad exception handler is deliberate at this stage: the goal is to
  keep the first run alive and show load_error. It is replaced by
  ExtractorError handling when the page layer is wired.
- The header uses a small inline HTML/CSS block because st.title cannot
  combine an icon with multi-style text. The mark is an inline SVG coloured
  with design tokens; text still comes from i18n.
- No user-visible text is written here; labels come from i18n.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import streamlit as st

from components.cards import render_card
from components.charts import (
    render_artist_count_chart,
    render_artist_origin_chart,
    render_bar_chart,
    render_channel_type_chart,
    render_collaboration_chart,
    render_concentration_donut,
    render_continent_donut,
    render_genre_engagement_chart,
    render_genre_share_treemap,
    render_genre_treemap,
    render_internationalization_donut,
    render_language_treemap,
    render_longevity_scatter,
    render_share_bar_chart,
    render_tenure_area_chart,
    render_video_type_chart,
)
from components.kpis import (
    CORE_KPIS,
    ENGAGEMENT_QUALITY_KPIS,
    render_kpis,
    render_metric_kpis,
)
from components.tables import (
    render_full_table,
    render_top_engagement_table,
    render_top_songs_table,
)
from components.theme import inject_theme
from config import constants, design, i18n, scenes
from utils import calculations, data_loader


# ============================================================================
# HEADER
# ============================================================================
def _render_header() -> None:
    """
    Render the YouTube mark, the bold wordmark and the shared suffix.

    st.title cannot combine an icon with multi-style text, so the header is
    a flex container with an inline SVG mark. The title text comes from
    i18n; the mark and text colours come from design.
    """
    youtube = i18n.t("app_title_yt")
    charts = i18n.t("app_title_charts")
    intelligence = i18n.t("app_title_intel")

    text_color = design.COLORS["text"]
    muted_color = design.COLORS["text_muted"]
    brand_color = design.COLORS["primary"]
    mark_color = design.COLORS["surface"]
    font_family = design.TYPOGRAPHY["family"]

    html = f"""
    <div
        role="heading"
        aria-level="1"
        style="display: flex; align-items: center; gap: 0.5rem;
               margin-bottom: 0; font-family: {font_family};
               font-size: 2.5rem; font-weight: 700; line-height: 1.2;"
    >
        <svg width="45" height="32" viewBox="0 0 28 20" aria-hidden="true"
             focusable="false" style="flex: none;">
            <rect width="28" height="20" rx="5" fill="{brand_color}"></rect>
            <path d="M11 5.5 20 10l-9 4.5z" fill="{mark_color}"></path>
        </svg>
        <span style="color: {text_color};">{youtube}</span>
        <span style="color: {muted_color}; font-weight: 400;">
            {charts} {intelligence}
        </span>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)


# ============================================================================
# SIDEBAR
# ============================================================================
def _render_language_selector() -> None:
    """
    Render the language selector in the sidebar.

    The choice is stored in st.session_state[STATE_LANGUAGE]. Changing it
    triggers a rerun so every label resolves to the new language.
    """
    options = ("en", "es")
    labels = {
        "en": i18n.t("lang_en", lang="en"),
        "es": i18n.t("lang_es", lang="es"),
    }
    current = st.session_state.get(
        constants.STATE_LANGUAGE, constants.DEFAULT_LANGUAGE
    )
    selected = st.sidebar.selectbox(
        i18n.t("sidebar_language"),
        options=options,
        format_func=lambda code: labels[code],
        index=options.index(current),
    )
    if selected != current:
        st.session_state[constants.STATE_LANGUAGE] = selected
        st.rerun()


def _render_country_selector() -> None:
    """
    Render the market selector in the sidebar.

    The choice is stored in st.session_state[STATE_COUNTRY]. Changing it
    triggers a rerun so data_loader loads the table mapped to that market.
    """
    options = tuple(constants.ACTIVE_COUNTRIES)
    labels = {
        code: i18n.t(f"country_{code}")
        for code in options
    }
    current = st.session_state.get(
        constants.STATE_COUNTRY, constants.DEFAULT_COUNTRY
    )
    if current not in options:
        current = constants.DEFAULT_COUNTRY
    selected = st.sidebar.selectbox(
        i18n.t("sidebar_country"),
        options=options,
        format_func=lambda code: labels[code],
        index=options.index(current),
    )
    if selected != st.session_state.get(constants.STATE_COUNTRY):
        st.session_state[constants.STATE_COUNTRY] = selected
        st.rerun()


def _render_chart_meta(week: str, country: str) -> None:
    """Render the chart week and market caption below the header."""
    if country not in constants.ACTIVE_COUNTRIES:
        country = constants.DEFAULT_COUNTRY
    separator = design.LAYOUT["meta_separator"]
    week_value = week or i18n.EMPTY_VALUE
    market = i18n.t(f"country_{country}")
    st.caption(
        f"**{i18n.t('sidebar_week')}:** {week_value} "
        f"{separator} **{i18n.t('sidebar_country')}:** {market}"
    )


# ============================================================================
# COUNTRY INSIGHTS (FOURTH TAB)
# ============================================================================
def _render_country_insights(df, country) -> None:
    """
    Render the country-only fourth tab: universal insights plus core block.

    Every country market gets top detailed genres and top raw scenes, then
    views by scene, Top 10 concentration, tenure, solo vs multi-artist,
    domestic vs international and engagement quality. Markets listed in
    constants.CORE_LABEL_KEYS (Brazil, Colombia, Mexico, India, US, GB)
    additionally show their core block above Top genres; markets in
    constants.MARKET_ORIGIN_LABEL_KEYS also show their artist origin chart,
    Mexico adds its Regional Mexican subgenre and origin breakdown, India
    adds its core subgenre breakdown, US adds Latin scene cards, GB adds the
    other-scenes breakdown, and markets in LANGUAGE_INSIGHT_MARKETS end with
    the Audio language treemap. Global never calls this function because the
    tab is hidden there.
    """
    core_prefix = constants.CORE_LABEL_KEYS.get(country)
    if core_prefix:
        with render_card(
            i18n.t(f"{core_prefix}_title"),
            i18n.t(f"{core_prefix}_subtitle"),
        ):
            render_metric_kpis(
                calculations.core_stats(
                    df,
                    constants.MARKET_CORE_GENRES.get(country, ()),
                    global_core=(
                        country in constants.GLOBAL_CORE_MARKETS
                    ),
                ),
                CORE_KPIS,
            )
        st.markdown("<br>", unsafe_allow_html=True)

    if country in constants.MARKET_ORIGIN_LABEL_KEYS:
        with render_card(
            i18n.t("chart_artist_origin"),
            i18n.t("chart_artist_origin_subtitle"),
        ):
            render_artist_origin_chart(
                calculations.artist_origin_share(df, country)
            )
        st.markdown("<br>", unsafe_allow_html=True)

    mix_columns = st.columns(design.LAYOUT["chart_columns"])
    with mix_columns[0]:
        with render_card(
            i18n.t("chart_top_genres"),
            i18n.t("chart_top_genres_subtitle"),
        ):
            render_genre_share_treemap(
                calculations.granular_genre_share(
                    df,
                    core_genres=constants.MARKET_CORE_GENRES.get(
                        country, ()
                    ),
                    global_core=(
                        country in constants.GLOBAL_CORE_MARKETS
                    ),
                    secondary_scenes=scenes.MARKET_SECONDARY_SCENES.get(
                        country
                    ),
                ),
                legend_keys=constants.MARKET_GENRE_LEGEND_KEYS.get(
                    country, constants.GENRE_LEGEND_KEYS_DEFAULT
                ),
            )
    with mix_columns[1]:
        with render_card(
            i18n.t("chart_top_scenes"),
            i18n.t("chart_top_scenes_subtitle"),
        ):
            render_share_bar_chart(
                calculations.raw_scene_share(df),
                height=design.CHARTS["treemap_height"],
            )

    st.markdown("<br>", unsafe_allow_html=True)

    if country == constants.MEXICO_MARKET:
        with render_card(
            i18n.t("chart_core_subgenres"),
            i18n.t("chart_core_subgenres_subtitle"),
        ):
            render_share_bar_chart(
                calculations.core_genre_share(
                    df, constants.MARKET_CORE_GENRES[country]
                )
            )
        st.markdown("<br>", unsafe_allow_html=True)
        with render_card(
            i18n.t("chart_core_origin"),
            i18n.t("chart_core_origin_subtitle"),
        ):
            render_artist_origin_chart(
                calculations.core_artist_origin_share(
                    df, constants.MARKET_CORE_GENRES[country], country
                )
            )
        st.markdown("<br>", unsafe_allow_html=True)

    if country == constants.INDIA_MARKET:
        with render_card(
            i18n.t("chart_india_subgenres"),
            i18n.t("chart_india_subgenres_subtitle"),
        ):
            render_share_bar_chart(
                calculations.core_genre_share(
                    df, constants.MARKET_CORE_GENRES[country]
                )
            )
        st.markdown("<br>", unsafe_allow_html=True)

    if country == constants.US_MARKET:
        with render_card(
            i18n.t("chart_us_latin_genres"),
            i18n.t("chart_us_latin_genres_subtitle"),
        ):
            render_share_bar_chart(
                calculations.scene_genre_share(
                    df, scenes.LATIN_SCENE
                )
            )
        st.markdown("<br>", unsafe_allow_html=True)
        with render_card(
            i18n.t("chart_us_latin_origin"),
            i18n.t("chart_us_latin_origin_subtitle"),
        ):
            render_artist_origin_chart(
                calculations.scene_artist_origin_share(
                    df, scenes.LATIN_SCENE, country
                )
            )
        st.markdown("<br>", unsafe_allow_html=True)

    if country == constants.GB_MARKET:
        with render_card(
            i18n.t("chart_uk_other_scenes"),
            i18n.t("chart_uk_other_scenes_subtitle"),
        ):
            render_share_bar_chart(
                calculations.scene_genre_share(
                    df, scenes.OTHER_SCENES
                )
            )
        st.markdown("<br>", unsafe_allow_html=True)

    first_columns = st.columns(design.LAYOUT["chart_columns"])
    with first_columns[0]:
        with render_card(
            i18n.t("chart_scene_views"),
            i18n.t("chart_scene_views_subtitle"),
        ):
            render_share_bar_chart(
                calculations.scene_view_share(df, country)
            )
    with first_columns[1]:
        with render_card(
            i18n.t("chart_concentration"),
            i18n.t("chart_concentration_subtitle"),
        ):
            render_concentration_donut(calculations.view_concentration(df))

    st.markdown("<br>", unsafe_allow_html=True)

    second_columns = st.columns(design.LAYOUT["chart_columns"])
    with second_columns[0]:
        with render_card(
            i18n.t("chart_tenure"),
            i18n.t("chart_tenure_subtitle"),
        ):
            render_tenure_area_chart(
                calculations.tenure_distribution(df)
            )
    with second_columns[1]:
        with render_card(
            i18n.t("chart_artist_count"),
            i18n.t("chart_artist_count_subtitle"),
        ):
            render_artist_count_chart(
                calculations.artist_collaboration_stats(df)
            )

    st.markdown("<br>", unsafe_allow_html=True)

    third_columns = st.columns(design.LAYOUT["chart_columns"])
    with third_columns[0]:
        with render_card(
            i18n.t("chart_internationalization"),
            i18n.t("chart_internationalization_subtitle"),
        ):
            render_internationalization_donut(
                calculations.internationalization_share(df, country)
            )
    with third_columns[1]:
        with render_card(
            i18n.t("chart_engagement_quality"),
            i18n.t("chart_engagement_quality_subtitle"),
        ):
            render_metric_kpis(
                calculations.engagement_quality(df),
                ENGAGEMENT_QUALITY_KPIS,
            )

    if country in constants.LANGUAGE_INSIGHT_MARKETS:
        st.markdown("<br>", unsafe_allow_html=True)
        with render_card(
            i18n.t("chart_language_dist"),
            i18n.t("chart_language_dist_subtitle"),
        ):
            render_language_treemap(
                calculations.language_distribution(df),
                key="country_insights_language",
                market=country,
            )

    if country == constants.INDIA_MARKET:
        st.markdown("<br>", unsafe_allow_html=True)
        with render_card(
            i18n.t("india_language_glossary_title"),
            i18n.t("india_language_glossary_subtitle"),
        ):
            lines = "\n".join(
                f"- {i18n.t(key)}"
                for key in constants.INDIAN_LANGUAGE_GLOSSARY_KEYS
            )
            st.markdown(lines)


# ============================================================================
# ENTRY POINT
# ============================================================================
def main():
    """Configure the page, render the sidebar and show a smoke test."""
    st.set_page_config(**design.PAGE)
    inject_theme()
    data_loader.ensure_session_state()

    with st.sidebar:
        st.markdown(f"### {i18n.t('sidebar_filters')}")
        _render_language_selector()
        _render_country_selector()

    _render_header()

    try:
        country = st.session_state.get(
            constants.STATE_COUNTRY, constants.DEFAULT_COUNTRY
        )
        week = data_loader.latest_week(constants.DEFAULT_RANGE)
        _render_chart_meta(week, country)
        df = data_loader.load(constants.DEFAULT_RANGE, country)
    except Exception as error:
        st.error(i18n.t("load_error", error=str(error)))
        return

    is_country_market = country in constants.MARKET_COUNTRIES
    tab_keys = ["tab_summary", "tab_analysis"]
    if is_country_market:
        tab_keys.append("tab_country")
    tab_keys.append("tab_full")
    tabs = st.tabs([i18n.t(key) for key in tab_keys])
    summary_tab, analysis_tab, full_tab = tabs[0], tabs[1], tabs[-1]
    country_tab = tabs[2] if is_country_market else None

    with summary_tab:
        render_kpis(df, calculations.metrics(df))

        st.markdown("<br>", unsafe_allow_html=True)

        distribution_columns = st.columns(design.LAYOUT["chart_columns"])
        with distribution_columns[0]:
            with render_card(
                i18n.t("chart_continent_dist"),
                i18n.t("chart_continent_dist_subtitle"),
            ):
                render_continent_donut(
                    calculations.continent_distribution(df)
                )
        with distribution_columns[1]:
            with render_card(
                i18n.t("chart_genre_dist"),
                i18n.t("chart_genre_dist_subtitle"),
            ):
                render_genre_treemap(
                    calculations.genre_distribution(
                        df,
                        merge_tail=False,
                        min_count=constants.GENRE_MIN_SONGS,
                    ),
                    market=country,
                )

        st.markdown("<br>", unsafe_allow_html=True)

        ranking_columns = st.columns(design.LAYOUT["chart_columns"])
        with ranking_columns[0]:
            with render_card(
                i18n.t("chart_top_countries"),
                i18n.t("chart_top_countries_subtitle"),
            ):
                render_bar_chart(
                    calculations.top_countries(df),
                    x=constants.COUNTRY_COLUMN,
                    y=constants.TOTAL_SONGS_COLUMN,
                )
        with ranking_columns[1]:
            with render_card(
                i18n.t("chart_video_type"),
                i18n.t("chart_video_type_subtitle"),
            ):
                render_video_type_chart(calculations.video_type_stats(df))

        st.markdown("<br>", unsafe_allow_html=True)

        with render_card(
            i18n.t("table_songs_title"),
            i18n.t("table_songs_subtitle"),
        ):
            render_top_songs_table(calculations.top_songs(df))

    with analysis_tab:
        engagement_columns = st.columns(design.LAYOUT["chart_columns"])
        with engagement_columns[0]:
            with render_card(
                i18n.t("chart_genre_engagement"),
                i18n.t("chart_genre_engagement_subtitle"),
            ):
                render_genre_engagement_chart(
                    calculations.genre_engagement(df)
                )
        with engagement_columns[1]:
            with render_card(
                i18n.t("chart_channel_type"),
                i18n.t("chart_channel_type_subtitle"),
            ):
                render_channel_type_chart(calculations.channel_type_stats(df))

        st.markdown("<br>", unsafe_allow_html=True)

        with render_card(
            i18n.t("chart_longevity"),
            i18n.t("chart_longevity_subtitle"),
        ):
            render_longevity_scatter(calculations.chart_longevity(df))

        st.markdown("<br>", unsafe_allow_html=True)

        collaboration_columns = st.columns(design.LAYOUT["chart_columns"])
        with collaboration_columns[0]:
            with render_card(
                i18n.t("chart_collaboration"),
                i18n.t("chart_collaboration_subtitle"),
            ):
                render_collaboration_chart(
                    calculations.collaboration_stats(df)
                )
        with collaboration_columns[1]:
            with render_card(
                i18n.t("chart_language_dist"),
                i18n.t("chart_language_dist_subtitle"),
            ):
                render_language_treemap(
                    calculations.language_distribution(df),
                    market=country,
                )

        st.markdown("<br>", unsafe_allow_html=True)

        with render_card(
            i18n.t("table_top_engagement"),
            i18n.t("table_top_engagement_subtitle"),
        ):
            render_top_engagement_table(
                calculations.top_songs_by_engagement(df)
            )

    if country_tab is not None:
        with country_tab:
            _render_country_insights(df, country)

    with full_tab:
        with render_card(
            i18n.t("table_full_title"),
            i18n.t("table_full_subtitle"),
        ):
            render_full_table(calculations.full_chart_data(df))


if __name__ == "__main__":
    main()
