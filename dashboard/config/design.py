"""
Design System
============================================================================
Single source of truth for the dashboard visual identity: page config,
semantic colors, typography, layout, chart defaults, CSS tokens and
navigation icons.

Data only: no logic, no imports, no side effects.

Features
--------
- Page configuration (title, icon, layout, sidebar state).
- Semantic color palette (brand, status, surfaces, text, lines).
- Typography (family, base size, monospace).
- Layout metrics (max width, KPI/chart columns, breakpoints).
- Chart defaults (height, legend, series palette, donut, treemap and bar styling).
- Table defaults (column widths, number formats, progress range).
- CSS custom properties derived from the sections above.
- Navigation icons for the four pages.
- Hex-to-rgba helper for translucent CSS fills.

Dependencies
------------
- Internal: none.
- External: none.
- Downstream: components/theme.py, components/kpis.py,
  components/charts.py, components/tables.py, app.py, pages/*.

Requirements
------------
- None.

Notes
-----
- PAGE["page_title"] is the browser tab label and stays in English (the
  product name). st.set_page_config runs once and cannot be overridden
  later; the visible page heading is rendered by app.py from i18n.
- Colors are semantic, not data-specific. Multi-series charts read
  CHARTS["palette"]; they never read COLORS directly.
- CSS_TOKENS derive from COLORS, TYPOGRAPHY and LAYOUT. They are not
  retyped, so a token value changes in exactly one place.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

# ============================================================================
# PAGE
# ============================================================================
PAGE = {
    "page_title": "YouTube Music Charts Intelligence",
    "page_icon": "🎵",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
}

# ============================================================================
# COLORS
# ============================================================================
# Semantic keys only: primary is emphasis, not "the title color".
COLORS = {
    # Brand
    "primary": "#FF0000",
    "secondary": "#065FD4",
    # Status
    "good": "#0A7F3F",
    "warn": "#B26A00",
    "bad": "#CC0000",
    "neutral": "#6B7280",
    # Surfaces
    "background": "#F9F9F9",
    "surface": "#FFFFFF",
    "surface_alt": "#F2F2F2",
    # Text
    "text": "#0F0F0F",
    "text_muted": "#606060",
    "text_faint": "#8A8A8A",
    # Lines
    "line": "#E5E5E5",
    "grid": "#EDEDED",
}

# ============================================================================
# TYPOGRAPHY
# ============================================================================
TYPOGRAPHY = {
    "family": "Roboto, system-ui, -apple-system, sans-serif",
    "base_size": "14px",
    "mono": "Roboto Mono, ui-monospace, monospace",
}

# ============================================================================
# LAYOUT
# ============================================================================
LAYOUT = {
    "max_width": "1240px",
    "meta_separator": "·",
    "kpi_columns": 4,
    "chart_columns": 2,
    "table_columns": [1, 1.5],
    "breakpoints": {
        "desktop": "1200px",
        "tablet": "980px",
        "mobile": "480px",
    },
}

# ============================================================================
# CHARTS
# ============================================================================
# Ordered series colors for multi-series charts. Derived from COLORS so a
# brand change propagates; add a dedicated token only if charts ever need a
# color that the UI does not use. title_size is shared by the distribution
# charts; red_* styles the donut palette, donut_* its shape, treemap_* the
# treemap shape and color scale, engagement_* the genre engagement benchmark,
# and scatter_* the longevity bubble chart.
CHARTS = {
    "height": 320,
    "show_legend": True,
    "palette": [
        COLORS["primary"],
        COLORS["secondary"],
        COLORS["good"],
        COLORS["warn"],
        COLORS["neutral"],
        COLORS["text_faint"],
    ],
    "red_min_tint": 0.20,
    "title_size": 16,
    "compact_margin_top": 10,
    "donut_hole": 0.65,
    "donut_border_width": 2.5,
    "donut_text_position": "inside",
    "donut_text_info": "percent+label",
    "donut_margin": {"t": 50, "b": 20, "l": 20, "r": 20},
    "language_text_info": "text",
    "language_label_min_share": 0.04,
    "treemap_height": 400,
    "treemap_border_width": 2,
    "treemap_corner_radius": 6,
    "treemap_pad": {"t": 6, "b": 6, "l": 6, "r": 6},
    "treemap_pathbar_visible": False,
    "treemap_dark_tint": 0.65,
    "treemap_light_tint": 0.70,
    "treemap_text_info": "label+value",
    "treemap_text_template": "<b>%{label}</b><br>%{value}",
    "treemap_text_size": 13,
    "treemap_text_color": COLORS["surface"],
    "treemap_scene_colors": {
        "red": COLORS["primary"],
        "blue": COLORS["secondary"],
        "green": COLORS["good"],
        "other": COLORS["neutral"],
    },
    "treemap_margin": {"t": 50, "b": 10, "l": 10, "r": 10},
    "insight_treemap_text_template": "<b>%{label}</b><br>%{customdata[0]}",
    "bar_margin": {"t": 50, "b": 20, "l": 20, "r": 20},
    "bar_corner_radius": 8,
    "tenure_line_width": 2,
    "tenure_marker_size": 8,
    "tenure_marker_line_width": 2,
    "tenure_area_opacity": 0.18,
    "tenure_step_shape": "hv",
    "artist_origin_height": 150,
    "artist_origin_bar_width": 0.5,
    "engagement_line_width": 2,
    "engagement_line_dash": "dash",
    "engagement_annotation_position": "bottom right",
    "engagement_annotation_yshift": -20,
    "engagement_decimals": 1,
    "engagement_axis_headroom": 0.15,
    "engagement_axis_floor": 1.0,
    "collaboration_margin": {"t": 60, "b": 20, "l": 20, "r": 20},
    "longevity_height": 370,
    "longevity_log_y": True,
    "longevity_rank_ticks": [1, 2, 5, 10, 20, 50, 100],
    "scatter_border_width": 1.5,
    "scatter_opacity": 0.85,
    "scatter_max_size": 36,
    "views_hover_format": ":,.0f",
}

# ============================================================================
# TABLES
# ============================================================================
# Native st.dataframe configuration. Widths use Streamlit's named sizes;
# number_format and percent_format follow st.column_config syntax. The
# progress floor avoids a zero-width ProgressColumn when every rate is 0.
TABLES = {
    "rank_width": "small",
    "song_width": "medium",
    "artist_width": "medium",
    "views_width": "small",
    "likes_width": "small",
    "engagement_width": "medium",
    "country_width": "small",
    "genre_width": "medium",
    "number_format": "%d",
    "percent_format": "%.2f%%",
    "progress_min": 0.0,
    "progress_floor": 1.0,
    "engagement_max": 100.0,
    "full_height": 600,
    "full_song_width": "medium",
    "full_engagement_width": "small",
    "video_type_width": "small",
    "weeks_width": "small",
}

# ============================================================================
# CSS TOKENS
# ============================================================================
# Emitted by theme.py as ":root { --token: value; }". Values are derived,
# never literal, so they follow the sections above automatically.
CSS_TOKENS = {
    "--color-primary": COLORS["primary"],
    "--color-secondary": COLORS["secondary"],
    "--color-good": COLORS["good"],
    "--color-warn": COLORS["warn"],
    "--color-bad": COLORS["bad"],
    "--color-neutral": COLORS["neutral"],
    "--color-bg": COLORS["background"],
    "--color-surface": COLORS["surface"],
    "--color-surface-alt": COLORS["surface_alt"],
    "--color-text": COLORS["text"],
    "--color-text-muted": COLORS["text_muted"],
    "--color-text-faint": COLORS["text_faint"],
    "--color-line": COLORS["line"],
    "--color-grid": COLORS["grid"],
    "--font-family": TYPOGRAPHY["family"],
    "--font-size-base": TYPOGRAPHY["base_size"],
    "--font-mono": TYPOGRAPHY["mono"],
    "--layout-max-width": LAYOUT["max_width"],
}

# ============================================================================
# ICONS
# ============================================================================
# Navigation icons consumed by st.Page(icon=...). The app-level icon lives
# in PAGE["page_icon"].
ICONS = {
    "summary": "📊",
    "songs": "🎵",
    "artists": "🎤",
    "countries": "🌍",
}


# ============================================================================
# HELPERS
# ============================================================================
def _hex_to_rgba_string(hex_color: str, alpha: float = 0.12) -> str:
    """
    Convert a hex color to a CSS rgba() string.

    Pure format conversion: used by theme.py for translucent backgrounds
    (badges, hover states, soft fills).

    Parameters
    ----------
    hex_color : str
        Color in ``#RGB`` or ``#RRGGBB`` form.
    alpha : float, optional
        Opacity between 0 and 1, by default 0.12.

    Returns
    -------
    str
        ``"rgba(r,g,b,a)"``; neutral grey on invalid input, never raises.
    """
    value = str(hex_color).lstrip("#")
    if len(value) == 3:
        value = "".join(char * 2 for char in value)
    try:
        red, green, blue = (int(value[index:index + 2], 16) for index in (0, 2, 4))
    except (ValueError, IndexError):
        red, green, blue = 107, 114, 128
    return f"rgba({red},{green},{blue},{alpha})"
