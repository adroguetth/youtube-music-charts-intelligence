"""
Internationalization
============================================================================
Single source of truth for every user-visible string. Keys are English
identifiers; values are locale-specific copy. Pages and components call
``t()`` and never write literal text.

Features
--------
- English (default) and Spanish translation tables.
- ``t(key, **kwargs)`` lookup with interpolation and safe fallback.
- Active-language resolution from st.session_state for live switching.
- Optional strict mode to fail fast on missing keys during development.
- Formatting helpers for numbers, compact numbers, percentages and dates.

Dependencies
------------
- Internal: config.constants.DEFAULT_LANGUAGE, config.constants.STATE_LANGUAGE.
- External: streamlit (session state), stdlib (datetime, warnings).
- Downstream: app.py, pages/*, components/*.

Requirements
------------
- streamlit.

Notes
-----
- Lookup order: explicit ``lang``, st.session_state[STATE_LANGUAGE],
  DEFAULT_LANGUAGE, then the key itself. Missing keys emit a warning unless
  STRICT_MODE is True.
- Values may contain ``{placeholders}``; pass them as keyword arguments to
  ``t()`` instead of building f-strings in pages.
- Proper nouns (artists, songs, countries as data) are not translated;
  they come from the database as-is.
- Formatting helpers follow the active language: English uses 1,234.56 and
  Spanish uses 1.234,56. format_compact() is locale-neutral and returns the
  same text in every language.
- Importing Streamlit here is deliberate: the active language is per-session
  UI state, not a static config value.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import warnings
from datetime import date, datetime

import streamlit as st

from config.constants import DEFAULT_LANGUAGE, STATE_LANGUAGE


# ============================================================================
# SETTINGS
# ============================================================================
# True in development to raise on missing keys; False in production to keep
# the app running and warn instead.
STRICT_MODE = False

EMPTY_VALUE = "—"


# ============================================================================
# TRANSLATIONS
# ============================================================================
TRANSLATIONS = {
    "en": {
        # App and navigation
        "app_title_yt": "YouTube Music",
        "app_title_charts": "Charts",
        "app_title_intel": "Intelligence",
        "nav_summary": "Summary",
        "nav_songs": "Songs",
        "nav_artists": "Artists",
        "nav_countries": "Countries",
        "tab_summary": "Summary",
        "tab_analysis": "Deep Dive",
        "tab_country": "Country Insights",
        "tab_full": "Full Data",

        # Sidebar
        "sidebar_filters": "Filters",
        "sidebar_range": "Range",
        "sidebar_country": "Market",
        "sidebar_week": "Week",
        "sidebar_language": "Language",
        "lang_en": "English",
        "lang_es": "Español",
        "range_7d": "7 days",
        "range_30d": "30 days",
        "range_90d": "90 days",
        "range_unavailable": "Coming soon",

        # Countries
        "country_global": "Global",
        "country_us": "United States",
        "country_kr": "South Korea",
        "country_in": "India",
        "country_mx": "Mexico",
        "country_br": "Brazil",
        "country_co": "Colombia",
        "country_gb": "United Kingdom",
        "country_jp": "Japan",
        "country_tr": "Turkey",

        # Continents
        "continent_north_america": "North America",
        "continent_south_america": "South America",
        "continent_europe": "Europe",
        "continent_asia": "Asia",
        "continent_africa": "Africa",
        "continent_oceania": "Oceania",
        "continent_middle_east": "Middle East",
        "continent_other": "Other",

        # Genres
        "genre_other": "Other",
        "scene_global": "Global scenes",
        "scene_latin": "Latin",
        "scene_european": "European Pop",
        "scene_africa_asia": "African & Asian scenes",
        "scene_latin_scenes": "Latin scenes",
        "scene_south_asian": "South Asian Pop",
        "scene_east_asian": "East Asian Pop",
        "scene_other_regional": "Other regional scenes",
        "language_other": "Other",

        # Pages
        "summary_title": "Weekly Summary",
        "summary_subtitle": "Weekly analysis of global trends",
        "summary_caption": "Global data",
        "songs_title": "Songs",
        "songs_caption": "Top {count} songs of the week",
        "artists_title": "Artists",
        "artists_caption": "Artists with the highest presence on the chart",
        "countries_title": "Countries",
        "countries_caption": "Global data only for now.",

        # KPIs
        "kpi_songs": "Songs",
        "kpi_artists": "Artists",
        "kpi_views": "Views",
        "kpi_countries": "Countries",
        "kpi_likes": "Likes",
        "kpi_comments": "Comments",
        "kpi_genres": "Genres",
        "kpi_engagement": "Engagement",
        "insight_top1": "#1 song",
        "insight_top2_3": "Ranks 2–3",
        "insight_top4_10": "Ranks 4–10",
        "insight_top11_25": "Ranks 11–25",
        "insight_rest": "Rest of chart",
        "insight_tenure_1_4": "1–4 weeks",
        "insight_tenure_5_12": "5–12 weeks",
        "insight_tenure_13_52": "13–52 weeks",
        "insight_tenure_53_plus": "53+ weeks",
        "insight_domestic": "Domestic",
        "insight_international": "International",
        "insight_origin_colombian": "Colombian",
        "insight_origin_mexican": "Mexican",
        "insight_origin_united_states": "United States",
        "insight_origin_united_kingdom": "United Kingdom",
        "insight_origin_latin": "Latin scenes",
        "insight_origin_africa_asia": "African & Asian scenes",
        "insight_origin_india": "India",
        "insight_origin_south_asia": "South Asian scenes",
        "insight_origin_other": "Other scenes",
        "insight_solo": "Solo",
        "insight_two_artists": "2 artists",
        "insight_multi_artist": "3+ artists",
        "insight_valid_engagement": "Valid engagement",
        "insight_comments_per_1k": "Comments / 1K views",
        "insight_core_songs": "Core songs",
        "insight_core_view_share": "Core view share",
        "insight_core_avg_views": "Avg views per core song",
        "chart_axis_share": "Share of views",

        # Charts
        "chart_views_trend": "Views per week",
        "chart_top_artists": "Top artists",
        "chart_top_songs": "Top songs",
        "chart_genre_dist": "Genre distribution",
        "chart_country_dist": "Country distribution",
        "chart_top_countries": "Top countries",
        "chart_continent_dist": "Song Distribution by Continent",
        "chart_views_trend_subtitle": "Weekly evolution of total views",
        "chart_top_artists_subtitle": "Artists with the highest presence on the chart",
        "chart_top_countries_subtitle": "Countries with the most chart entries",
        "chart_continent_dist_subtitle": "Geographic distribution of songs",
        "chart_genre_dist_subtitle": "Volume by macro-genre",
        "chart_language_dist": "Audio language",
        "chart_language_dist_subtitle": "Song distribution by audio language",
        "chart_genre_engagement": "Engagement by genre",
        "chart_genre_engagement_subtitle": "Average engagement rate (likes/views) by genre",
        "chart_avg_label": "Avg",
        "chart_collaboration": "Solo vs collaboration",
        "chart_collaboration_subtitle": "Performance comparison: solo songs vs collaborations",
        "chart_avg_views": "Average views",
        "chart_avg_engagement": "Average engagement",
        "collab_solo": "Solo",
        "collab_collab": "Collaboration",
        "chart_channel_type": "Channel type",
        "chart_channel_type_subtitle": "Distribution of songs by YouTube channel type",
        "chart_video_type": "Video type",
        "chart_video_type_subtitle": "Average views by video format",
        "chart_hover_songs": "Songs",
        "chart_hover_percentage": "Percentage",
        "chart_hover_videos": "Videos",
        "chart_hover_avg_views": "Average views",
        "video_type_official": "Official",
        "video_type_lyric": "Lyric",
        "video_type_live": "Live",
        "video_type_other": "Other",
        "chart_axis_week": "Week",
        "chart_axis_views": "Views",
        "chart_axis_artist": "Artist",
        "chart_axis_song": "Song",
        "chart_axis_count": "Count",
        "chart_longevity": "Chart longevity",
        "chart_longevity_subtitle": "Relationship between weeks on chart and current rank (size = views)",
        "chart_axis_rank": "Rank",
        "chart_axis_periods": "Weeks on chart",
        "chart_scene_views": "Views by scene",
        "chart_scene_views_subtitle": "Share of weekly views by musical scene",
        "chart_concentration": "Top 10 concentration",
        "chart_concentration_subtitle": "Share of views held by the #1 song, ranks 2–3, ranks 4–10, ranks 11–25 and the rest",
        "chart_tenure": "Tenure on chart",
        "chart_tenure_subtitle": "Songs and view share by weeks on chart",
        "chart_engagement_quality": "Engagement quality",
        "chart_engagement_quality_subtitle": "Valid likes-per-view rate (likes <= views) and comments per 1,000 views",
        "chart_artist_count": "Solo vs multi-artist",
        "chart_artist_count_subtitle": "Share of views by number of credited artists",
        "chart_artist_origin": "Artist origin",
        "chart_artist_origin_subtitle": "Share of views by artist origin",
        "chart_internationalization": "Domestic vs international",
        "chart_internationalization_subtitle": "Share of views by artist origin",
        "brazil_core_title": "Brazilian core",
        "brazil_core_subtitle": "Brazilian Regional and Funk Brasileiro performance",
        "colombia_core_title": "Colombian core",
        "colombia_core_subtitle": "Regional music (Vallenato + Cumbia) and tropical music (Reggaetón + Tropical/Salsa/Merengue/Bolero)",
        "mexico_core_title": "Mexican core",
        "mexico_core_subtitle": "Regional Mexican music (Regional Mexicano, Norteño, Sierreño, Corridos, Banda)",
        "india_core_title": "Indian core",
        "india_core_subtitle": "Indian Pop music (Bollywood, Punjabi/Bhangra, Bhojpuri, Haryanvi, film soundtracks)",
        "chart_india_subgenres": "Indian core subgenres",
        "chart_india_subgenres_subtitle": "Share of Indian core views by genre (top 8 + Other)",
        "india_language_glossary_title": "Indian language dictionary",
        "india_language_glossary_subtitle": "Key to the Indian languages shown in Audio language",
        "india_lang_hindi": "**Hindi** — Indo-Aryan language and official language of India; spoken across northern and central India.",
        "india_lang_tamil": "**Tamil** — Dravidian language spoken in Tamil Nadu and Sri Lanka.",
        "india_lang_telugu": "**Telugu** — Dravidian language spoken in Andhra Pradesh and Telangana.",
        "india_lang_punjabi": "**Punjabi** — Indo-Aryan language spoken in Punjab (India and Pakistan).",
        "india_lang_bihari": "**Bihari** — group of Indo-Aryan languages from Bihar and eastern India (Bhojpuri, Maithili, Magahi); in this chart it usually reflects Bhojpuri.",
        "chart_core_subgenres": "Regional Mexican subgenres",
        "chart_core_subgenres_subtitle": "Share of core views by Regional Mexican subgenre (top 8 + Other)",
        "chart_core_origin": "Regional Mexican origin",
        "chart_core_origin_subtitle": "Share of Regional Mexican core views by artist origin",
        "global_core_title": "Global core",
        "global_core_subtitle": "Global music scenes (Pop, Hip-Hop, Rock, Country, R&B, Jazz/Blues, Electronic, Classical) and Multi-genre",
        "chart_us_latin_genres": "Latin scene in the US",
        "chart_us_latin_genres_subtitle": "Share of Latin scene views by genre (top 8 + Other)",
        "chart_us_latin_origin": "Latin scene origin",
        "chart_us_latin_origin_subtitle": "Share of Latin scene views by artist origin",
        "chart_uk_other_scenes": "Other scenes in the UK",
        "chart_uk_other_scenes_subtitle": "Share of views of other (non-global) scenes by genre (top 8 + Other)",
        "chart_top_genres": "Top genres",
        "chart_top_genres_subtitle": "Share of views (top 8 + Other)",
        "genre_legend_red": "Red: local genres",
        "genre_legend_blue": "Blue: Global genres + other Latin genres",
        "genre_legend_global": "Red: Global genres",
        "genre_legend_latin": "Blue: Latin genres",
        "genre_legend_africa_asia": "Blue: African & Asian scenes",
        "genre_legend_green": "Green: Other world scenes",
        "genre_legend_grey": "Grey: Other",
        "language_legend_india": "Red: Indian languages",
        "language_legend_other": "Blue: Other languages",
        "language_legend_grey": "Grey: Other",
        "chart_top_scenes": "Top scenes",
        "chart_top_scenes_subtitle": "Share of weekly views by raw musical scene (top 6 + Other)",

        # Tables
        "table_songs_title": "Top 10 songs",
        "table_songs_subtitle": "Most-viewed songs of the week",
        "table_top_engagement": "Top 10 by engagement",
        "table_top_engagement_subtitle": "Songs with the highest likes-per-view rate",
        "table_full_title": "Complete chart",
        "table_full_subtitle": "All songs in the chart. Click a header to sort.",
        "column_rank": "Pos.",
        "column_song": "Song",
        "column_artist": "Artist",
        "column_views": "Views",
        "column_likes": "Likes",
        "column_country": "Country",
        "column_genre": "Genre",
        "column_engagement": "Engagement %",
        "column_video_type": "Video Type",
        "column_weeks": "Weeks",

        # States and footer
        "loading": "Loading data...",
        "no_data": "No data available.",
        "load_error": "Could not load data: {error}",
        "coming_soon": "Under construction",
        "footer_source": "Source: YouTube Music Charts",
        "footer_updated": "Updated: {date}",
    },
    "es": {
        # App and navigation
        "app_title_yt": "YouTube Music",
        "app_title_charts": "Charts",
        "app_title_intel": "Intelligence",
        "nav_summary": "Resumen",
        "nav_songs": "Canciones",
        "nav_artists": "Artistas",
        "nav_countries": "Países",
        "tab_summary": "Resumen",
        "tab_analysis": "Análisis",
        "tab_country": "Análisis del País",
        "tab_full": "Datos Completos",

        # Sidebar
        "sidebar_filters": "Filtros",
        "sidebar_range": "Rango",
        "sidebar_country": "Mercado",
        "sidebar_week": "Semana",
        "sidebar_language": "Idioma",
        "lang_en": "English",
        "lang_es": "Español",
        "range_7d": "7 días",
        "range_30d": "30 días",
        "range_90d": "90 días",
        "range_unavailable": "Próximamente",

        # Countries
        "country_global": "Global",
        "country_us": "Estados Unidos",
        "country_kr": "Corea del Sur",
        "country_in": "India",
        "country_mx": "México",
        "country_br": "Brasil",
        "country_co": "Colombia",
        "country_gb": "Reino Unido",
        "country_jp": "Japón",
        "country_tr": "Turquía",

        # Continents
        "continent_north_america": "Norteamérica",
        "continent_south_america": "Sudamérica",
        "continent_europe": "Europa",
        "continent_asia": "Asia",
        "continent_africa": "África",
        "continent_oceania": "Oceanía",
        "continent_middle_east": "Medio Oriente",
        "continent_other": "Otros",

        # Genres
        "genre_other": "Otros",
        "scene_global": "Escenas globales",
        "scene_latin": "Latin",
        "scene_european": "Pop europeo",
        "scene_africa_asia": "Escenas africanas y asiáticas",
        "scene_latin_scenes": "Escenas latinas",
        "scene_south_asian": "Pop del sur de Asia",
        "scene_east_asian": "Pop de Asia oriental",
        "scene_other_regional": "Otras escenas regionales",
        "language_other": "Otros",

        # Pages
        "summary_title": "Resumen semanal",
        "summary_subtitle": "Análisis semanal de tendencias globales",
        "summary_caption": "Datos globales",
        "songs_title": "Canciones",
        "songs_caption": "Top {count} canciones de la semana",
        "artists_title": "Artistas",
        "artists_caption": "Artistas con más presencia en el chart",
        "countries_title": "Países",
        "countries_caption": "Solo datos globales por ahora.",

        # KPIs
        "kpi_songs": "Canciones",
        "kpi_artists": "Artistas",
        "kpi_views": "Reproducciones",
        "kpi_countries": "Países",
        "kpi_likes": "Likes",
        "kpi_comments": "Comentarios",
        "kpi_genres": "Géneros",
        "kpi_engagement": "Engagement",
        "insight_top1": "Canción #1",
        "insight_top2_3": "Posiciones 2–3",
        "insight_top4_10": "Posiciones 4–10",
        "insight_top11_25": "Posiciones 11–25",
        "insight_rest": "Resto del chart",
        "insight_tenure_1_4": "1–4 semanas",
        "insight_tenure_5_12": "5–12 semanas",
        "insight_tenure_13_52": "13–52 semanas",
        "insight_tenure_53_plus": "53+ semanas",
        "insight_domestic": "Nacionales",
        "insight_international": "Internacionales",
        "insight_origin_colombian": "Colombianos",
        "insight_origin_mexican": "Mexicanos",
        "insight_origin_united_states": "Estados Unidos",
        "insight_origin_united_kingdom": "Reino Unido",
        "insight_origin_latin": "Escenas latinas",
        "insight_origin_africa_asia": "Escenas africanas y asiáticas",
        "insight_origin_india": "India",
        "insight_origin_south_asia": "Escenas del sur de Asia",
        "insight_origin_other": "Otras escenas",
        "insight_solo": "Solistas",
        "insight_two_artists": "2 artistas",
        "insight_multi_artist": "3+ artistas",
        "insight_valid_engagement": "Engagement válido",
        "insight_comments_per_1k": "Comentarios / 1K vistas",
        "insight_core_songs": "Canciones del núcleo",
        "insight_core_view_share": "Porcentaje de vistas del núcleo",
        "insight_core_avg_views": "Vistas promedio por canción del núcleo",
        "chart_axis_share": "Porcentaje de vistas",

        # Charts
        "chart_views_trend": "Reproducciones por semana",
        "chart_top_artists": "Top artistas",
        "chart_top_songs": "Top canciones",
        "chart_genre_dist": "Distribución por género",
        "chart_country_dist": "Distribución por país",
        "chart_top_countries": "Top países",
        "chart_continent_dist": "Distribución de canciones por continente",
        "chart_views_trend_subtitle": "Evolución semanal de las reproducciones totales",
        "chart_top_artists_subtitle": "Artistas con más presencia en el chart",
        "chart_top_countries_subtitle": "Países con más canciones en el chart",
        "chart_continent_dist_subtitle": "Distribución geográfica de las canciones",
        "chart_genre_dist_subtitle": "Volumen por macro-género",
        "chart_language_dist": "Idioma del audio",
        "chart_language_dist_subtitle": "Distribución de canciones según el idioma del audio",
        "chart_genre_engagement": "Engagement por género",
        "chart_genre_engagement_subtitle": "Tasa de engagement promedio (likes/vistas) por género",
        "chart_avg_label": "Prom.",
        "chart_collaboration": "Solo vs colaboración",
        "chart_collaboration_subtitle": "Comparativa de rendimiento: canciones en solitario vs colaboraciones",
        "chart_avg_views": "Vistas promedio",
        "chart_avg_engagement": "Engagement promedio",
        "collab_solo": "Solo",
        "collab_collab": "Colaboración",
        "chart_channel_type": "Tipo de canal",
        "chart_channel_type_subtitle": "Distribución de canciones por tipo de canal de YouTube",
        "chart_video_type": "Tipo de video",
        "chart_video_type_subtitle": "Promedio de vistas por formato de video",
        "chart_hover_songs": "Canciones",
        "chart_hover_percentage": "Porcentaje",
        "chart_hover_videos": "Videos",
        "chart_hover_avg_views": "Promedio de vistas",
        "video_type_official": "Oficial",
        "video_type_lyric": "Lyric",
        "video_type_live": "En vivo",
        "video_type_other": "Otro",
        "chart_axis_week": "Semana",
        "chart_axis_views": "Reproducciones",
        "chart_axis_artist": "Artista",
        "chart_axis_song": "Canción",
        "chart_axis_count": "Cantidad",
        "chart_longevity": "Permanencia en el chart",
        "chart_longevity_subtitle": "Relación entre semanas en el chart y posición actual (tamaño = vistas)",
        "chart_axis_rank": "Posición",
        "chart_axis_periods": "Semanas en el chart",
        "chart_scene_views": "Vistas por escena",
        "chart_scene_views_subtitle": "Porcentaje de vistas semanales por escena musical",
        "chart_concentration": "Concentración del Top 10",
        "chart_concentration_subtitle": "Porcentaje de vistas de la canción #1, posiciones 2–3, posiciones 4–10, posiciones 11–25 y el resto",
        "chart_tenure": "Permanencia en el chart",
        "chart_tenure_subtitle": "Canciones y porcentaje de vistas por semanas en el chart",
        "chart_engagement_quality": "Calidad del engagement",
        "chart_engagement_quality_subtitle": "Tasa válida de likes por vista (likes <= vistas) y comentarios por cada 1.000 vistas",
        "chart_artist_count": "Solista vs multiartista",
        "chart_artist_count_subtitle": "Porcentaje de vistas según cantidad de artistas acreditados",
        "chart_artist_origin": "Origen de los artistas",
        "chart_artist_origin_subtitle": "Porcentaje de vistas según el origen de los artistas",
        "chart_internationalization": "Nacional vs internacional",
        "chart_internationalization_subtitle": "Porcentaje de vistas según origen del artista",
        "brazil_core_title": "Núcleo brasileño",
        "brazil_core_subtitle": "Rendimiento de Brazilian Regional y Funk Brasileiro",
        "colombia_core_title": "Núcleo colombiano",
        "colombia_core_subtitle": "Música regional (Vallenato + Cumbia) y música tropical (Reggaetón + Tropical/Salsa/Merengue/Bolero)",
        "mexico_core_title": "Núcleo mexicano",
        "mexico_core_subtitle": "Música regional mexicana (Regional Mexicano, Norteño, Sierreño, Corridos, Banda)",
        "india_core_title": "Núcleo indio",
        "india_core_subtitle": "Música Indian Pop (Bollywood, Punjabi/Bhangra, Bhojpuri, Haryanvi, bandas sonoras)",
        "chart_india_subgenres": "Subgéneros del núcleo indio",
        "chart_india_subgenres_subtitle": "Porcentaje de vistas del núcleo indio por género (top 8 + Otros)",
        "india_language_glossary_title": "Diccionario de lenguas indias",
        "india_language_glossary_subtitle": "Clave de las lenguas indias que aparecen en Idioma del audio",
        "india_lang_hindi": "**Hindi** — lengua indoaria e idioma oficial de India; se habla en el norte y centro del país.",
        "india_lang_tamil": "**Tamil** — lengua dravídica hablada en Tamil Nadu y Sri Lanka.",
        "india_lang_telugu": "**Télugu** — lengua dravídica hablada en Andhra Pradesh y Telangana.",
        "india_lang_punjabi": "**Punyabí** — lengua indoaria hablada en el Punyab (India y Pakistán).",
        "india_lang_bihari": "**Biharí** — conjunto de lenguas indoarias de Bihar y el este de India (bhojpuri, maithili, magahi); en este chart suele corresponder al bhojpuri.",
        "chart_core_subgenres": "Subgéneros regionales mexicanos",
        "chart_core_subgenres_subtitle": "Porcentaje de vistas del núcleo por subgénero regional mexicano (top 8 + Otros)",
        "chart_core_origin": "Origen del regional mexicano",
        "chart_core_origin_subtitle": "Porcentaje de vistas del núcleo regional mexicano según el origen de los artistas",
        "global_core_title": "Núcleo global",
        "global_core_subtitle": "Escenas globales (Pop, Hip-Hop, Rock, Country, R&B, Jazz/Blues, Electrónica, Classical) y Multi-genre",
        "chart_us_latin_genres": "Escena latina en EE. UU.",
        "chart_us_latin_genres_subtitle": "Porcentaje de vistas de la escena latina por género (top 8 + Otros)",
        "chart_us_latin_origin": "Origen de la escena latina",
        "chart_us_latin_origin_subtitle": "Porcentaje de vistas de la escena latina según el origen de los artistas",
        "chart_uk_other_scenes": "Otras escenas en Reino Unido",
        "chart_uk_other_scenes_subtitle": "Porcentaje de vistas de las otras escenas (no globales) por género (top 8 + Otros)",
        "chart_top_genres": "Géneros principales",
        "chart_top_genres_subtitle": "Porcentaje de vistas (top 8 + Otros)",
        "genre_legend_red": "Rojo: géneros locales",
        "genre_legend_blue": "Azul: géneros globales + otros géneros latinos",
        "genre_legend_global": "Rojo: géneros globales",
        "genre_legend_latin": "Azul: géneros latinos",
        "genre_legend_africa_asia": "Azul: escenas africanas y asiáticas",
        "genre_legend_green": "Verde: otras escenas mundiales",
        "genre_legend_grey": "Gris: Otros",
        "language_legend_india": "Rojo: lenguas de la India",
        "language_legend_other": "Azul: otras lenguas",
        "language_legend_grey": "Gris: Otros",
        "chart_top_scenes": "Escenas principales",
        "chart_top_scenes_subtitle": "Porcentaje de vistas semanales por escena musical (top 6 + Otros)",

        # Tables
        "table_songs_title": "Top 10 canciones",
        "table_songs_subtitle": "Canciones más vistas de la semana",
        "table_top_engagement": "Top 10 por engagement",
        "table_top_engagement_subtitle": "Canciones con mayor tasa de likes por vista",
        "table_full_title": "Chart completo",
        "table_full_subtitle": "Todas las canciones del chart. Haz clic en un encabezado para ordenar.",
        "column_rank": "Pos.",
        "column_song": "Canción",
        "column_artist": "Artista",
        "column_views": "Reproducciones",
        "column_likes": "Likes",
        "column_country": "País",
        "column_genre": "Género",
        "column_engagement": "Engagement %",
        "column_video_type": "Tipo de Video",
        "column_weeks": "Semanas",

        # States and footer
        "loading": "Cargando datos…",
        "no_data": "No hay datos disponibles.",
        "load_error": "No se pudieron cargar los datos: {error}",
        "coming_soon": "En construcción",
        "footer_source": "Fuente: YouTube Music Charts",
        "footer_updated": "Actualizado: {date}",
    }
}


# ============================================================================
# LOOKUP
# ============================================================================
def _active_language(lang=None):
    """
    Return the language for a lookup.

    Explicit ``lang`` wins; otherwise the sidebar selector's value from
    st.session_state is used, falling back to DEFAULT_LANGUAGE.
    """
    if lang is not None:
        return lang
    return st.session_state.get(STATE_LANGUAGE, DEFAULT_LANGUAGE)


def t(key, *, lang=None, **kwargs):
    """
    Return the translated text for ``key`` in the active language.

    The language resolves in this order: the explicit ``lang`` argument,
    st.session_state[STATE_LANGUAGE] set by the sidebar selector, then
    DEFAULT_LANGUAGE. Missing keys fall back to DEFAULT_LANGUAGE and finally
    to the key itself.

    Parameters
    ----------
    key : str
        English identifier, e.g. ``"summary_title"``.
    lang : str, optional
        Locale code; defaults to the session language, then DEFAULT_LANGUAGE.
    **kwargs
        Values interpolated into ``{placeholders}`` in the template.

    Returns
    -------
    str
        Translated, interpolated text.

    Raises
    ------
    KeyError
        Only when STRICT_MODE is True and the key does not exist.
    """
    language = _active_language(lang)
    template = TRANSLATIONS.get(language, {}).get(key)
    if template is None and language != DEFAULT_LANGUAGE:
        template = TRANSLATIONS.get(DEFAULT_LANGUAGE, {}).get(key)
    if template is None:
        message = f"Missing i18n key: {key!r} (lang={language!r})"
        if STRICT_MODE:
            raise KeyError(message)
        warnings.warn(message, stacklevel=2)
        return key
    return template.format(**kwargs) if kwargs else template


# ============================================================================
# FORMATTING
# ============================================================================
MONTHS_ES = (
    "ene", "feb", "mar", "abr", "may", "jun",
    "jul", "ago", "sep", "oct", "nov", "dic",
)

MONTHS_ES_LONG = (
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
)

MONTHS_EN = (
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
)

MONTHS_EN_LONG = (
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
)

# Swaps English separators (1,234.56) for Spanish ones (1.234,56) in a
# single pass, without a temporary placeholder character.
_NUMBER_TRANSLATION = str.maketrans({",": ".", ".": ","})


def _localize_number(text, lang=None):
    """Return ``text`` with Spanish separators when the active locale is Spanish."""
    if _active_language(lang) == "es":
        return text.translate(_NUMBER_TRANSLATION)
    return text


def _to_float(value):
    """Return a finite float, or None for null/invalid/NaN input."""
    if value is None:
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return None if number != number else number


def _to_date(value):
    """Return a date from date/datetime/ISO string, or None if unparseable."""
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value[:10])
        except ValueError:
            return None
    return None


def format_number(value, decimals=0, lang=None):
    """
    Format a number with separators for the active language.

    English uses 1,234.56; Spanish uses 1.234,56. When ``lang`` is omitted,
    the language stored in session state is used.

    Parameters
    ----------
    value : int, float or numeric str
        Value to format.
    decimals : int, optional
        Decimal places, by default 0.
    lang : str, optional
        Locale code; defaults to the session language, then DEFAULT_LANGUAGE.

    Returns
    -------
    str
        Formatted number, or EMPTY_VALUE for null/invalid input.
    """
    number = _to_float(value)
    if number is None:
        return EMPTY_VALUE
    text = f"{number:,.{decimals}f}"
    return _localize_number(text, lang)


def format_compact(value):
    """
    Format large numbers compactly for KPI cards (1.2B, 1.5M, 10K).

    Matches the notebook's format_number logic. The suffix and decimal
    point are locale-neutral, so the output is the same in every language.

    Parameters
    ----------
    value : int, float or numeric str
        Value to format.

    Returns
    -------
    str
        Compact number with a B/M/K suffix, or EMPTY_VALUE for null,
        invalid or NaN input.
    """
    number = _to_float(value)
    if number is None:
        return EMPTY_VALUE

    if number >= 1_000_000_000:
        return f"{number / 1_000_000_000:.1f}B"
    if number >= 1_000_000:
        return f"{number / 1_000_000:.1f}M"
    if number >= 1_000:
        return f"{number / 1_000:.1f}K"
    return f"{number:,.0f}"


def format_percent(value, decimals=1, lang=None):
    """
    Format a ratio as a percentage for the active language.

    English uses 41.7%; Spanish uses 41,7 %. When ``lang`` is omitted, the
    language stored in session state is used.

    Parameters
    ----------
    value : float
        Ratio between 0 and 1.
    decimals : int, optional
        Decimal places, by default 1.
    lang : str, optional
        Locale code; defaults to the session language, then DEFAULT_LANGUAGE.

    Returns
    -------
    str
        Formatted percentage, or EMPTY_VALUE for null/invalid input.
    """
    number = _to_float(value)
    if number is None:
        return EMPTY_VALUE
    text = _localize_number(f"{number * 100:,.{decimals}f}", lang)
    suffix = " %" if _active_language(lang) == "es" else "%"
    return f"{text}{suffix}"


def format_date(value, pattern="%d %b %Y", lang=None):
    """
    Format a date with month names for the active language.

    English uses "01 Dec 2026"; Spanish uses "01 dic 2026". When ``lang`` is
    omitted, the language stored in session state is used. Supports %d, %m,
    %Y, %b (short month) and %B (long month); other strftime tokens are left
    untouched.

    Parameters
    ----------
    value : date, datetime or ISO string
        Date to format.
    pattern : str, optional
        Output pattern, by default "%d %b %Y".
    lang : str, optional
        Locale code; defaults to the session language, then DEFAULT_LANGUAGE.

    Returns
    -------
    str
        Formatted date, the original string when unparseable, or
        EMPTY_VALUE for null input.
    """
    parsed = _to_date(value)
    if parsed is None:
        return EMPTY_VALUE if value is None else str(value)
    if _active_language(lang) == "es":
        months, months_long = MONTHS_ES, MONTHS_ES_LONG
    else:
        months, months_long = MONTHS_EN, MONTHS_EN_LONG
    replacements = {
        "%d": f"{parsed.day:02d}",
        "%m": f"{parsed.month:02d}",
        "%Y": str(parsed.year),
        "%b": months[parsed.month - 1],
        "%B": months_long[parsed.month - 1],
    }
    for token, text in replacements.items():
        pattern = pattern.replace(token, text)
    return pattern
