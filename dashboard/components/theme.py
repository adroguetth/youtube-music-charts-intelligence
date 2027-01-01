"""
Theme
============================================================================
Injects the CSS custom properties declared in config/design.py plus the
base page rules and the card, KPI and chart rules built from those tokens.
Navigation, pages and the remaining component styles are added later.

Features
--------
- inject_theme(): one <style> block with tokens, base, card, KPI, table and
  chart rules.
- _base_css(): background, typography, container width and headings.
- _card_css(): bordered card, title, subtitle and equal-height column rules.
- _kpi_css(): label and value styles used by components/kpis.py.
- _table_css(): full-width dataframe rule for tables inside inactive tabs.
- _chart_css(): treemap root-frame and scene legend rules that Plotly
  cannot express natively.
- Token names and values come from design.py; none are written here.
- No media queries yet.

Dependencies
------------
- Internal: config.design.
- External: streamlit.
- Downstream: app.py.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import streamlit as st

from config import design


# ============================================================================
# PUBLIC API
# ============================================================================
def inject_theme() -> None:
    """
    Inject the CSS custom properties and the base page rules.

    Renders a single <style> block with :root { --token: value; ... }
    followed by the base, card, KPI, table and chart rules. Called once by
    app.py on every rerun.
    """
    tokens = "\n".join(
        f"  {name}: {value};"
        for name, value in design.CSS_TOKENS.items()
    )
    css = (
        f":root {{\n{tokens}\n}}\n\n"
        f"{_base_css()}\n\n"
        f"{_card_css()}\n\n"
        f"{_kpi_css()}\n\n"
        f"{_table_css()}\n\n"
        f"{_chart_css()}"
    )
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


# ============================================================================
# BASE RULES
# ============================================================================
def _base_css() -> str:
    """
    Return the base page rules built from the design tokens.

    The top padding clears Streamlit's 3.75rem header, which overlays the
    container. design.py has no spacing token, so the values are literal.
    """
    return """
body {
    background: var(--color-bg);
    color: var(--color-text);
    font-family: var(--font-family);
    font-size: var(--font-size-base);
}
.stApp {
    background: var(--color-bg);
}
.block-container {
    max-width: var(--layout-max-width);
    padding-top: 4.5rem;
}
h1, h2, h3 {
    color: var(--color-text);
}
""".strip()


# ============================================================================
# CARD RULES
# ============================================================================
def _card_css() -> str:
    """
    Return the shared card rules used by charts and KPI cards.

    Streamlit draws the bordered container; these rules align its surface,
    border and radius with the design tokens. Padding stays native so the
    container keeps its default spacing. Title and subtitle sizes are local
    because design.py has no card tokens yet.

    In Streamlit 1.68 a column wraps its card in an stLayoutWrapper with
    flex-grow: 0, so the shorter card in a row does not reach the row height.
    The rules below let that wrapper grow and make the card fill it, which
    keeps every card in a row at the same height.
    """
    return """
[data-testid="stVerticalBlock"][data-test-wrap="false"] {
    background: var(--color-surface);
    border: 1px solid var(--color-line);
    border-radius: 8px;
}
[data-testid="stColumn"] > [data-testid="stVerticalBlock"] > [data-testid="stLayoutWrapper"] {
    flex-grow: 1;
}
[data-testid="stColumn"] [data-testid="stVerticalBlock"][data-test-wrap="false"] {
    height: 100%;
}
.card-header {
    margin: 0 0 1rem 0;
}
.card-title {
    margin: 0;
    padding: 0;
    color: var(--color-text);
    font-size: 1.1rem;
    font-weight: 600;
    line-height: 1.3;
}
.card-subtitle {
    margin: 0.2rem 0 0 0;
    padding: 0;
    color: var(--color-text-muted);
    font-size: 0.85rem;
    line-height: 1.4;
}
""".strip()


# ============================================================================
# KPI RULES
# ============================================================================
def _kpi_css() -> str:
    """
    Return the KPI label and value rules used by components/kpis.py.

    Colors come from tokens. The card surface, border and padding come from
    the shared bordered container; the value size is clamped so long totals
    stay on one line at narrower widths.
    """
    return """
.kpi-label {
    color: var(--color-text-muted);
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 0.04em;
    margin-bottom: 8px;
    text-transform: uppercase;
}
.kpi-value {
    color: var(--color-text);
    font-size: clamp(1rem, 2.2vw, 1.875rem);
    font-weight: 700;
    line-height: 1.2;
    white-space: nowrap;
}
""".strip()


# ============================================================================
# TABLE RULES
# ============================================================================
def _table_css() -> str:
    """
    Return table rules that Streamlit's resizable dataframe cannot express.

    Streamlit measures a dataframe when its tab mounts. Tabs that are not
    active have no width, so the resizable wrapper keeps a 52px inline width
    after the tab becomes visible. Forcing the wrapper to fill its container
    makes every table full width, including the ones inside later tabs.
    """
    return """
[data-testid="stDataFrame"] {
    width: 100% !important;
}
[data-testid="stDataFrame"] > [data-testid="stDataFrameResizable"] {
    width: 100% !important;
    max-width: 100% !important;
    min-width: 0 !important;
}
""".strip()


# ============================================================================
# CHART RULES
# ============================================================================
def _chart_css() -> str:
    """
    Return chart rules that Plotly cannot express natively.

    The treemap draws its root as the first slice with a dark fill that
    ``root.color`` cannot override while a color scale is active. Hiding that
    slice removes the dark frame; the leaf tiles keep the native rounded
    corners enabled by ``marker.pad`` in design.CHARTS. The scene legend
    rules style the HTML legend rendered below market treemaps.
    """
    return """
.js-plotly-plot .treemaplayer .trace > .slice:first-child {
    display: none;
}
.scene-legend {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem 0.85rem;
    margin: -1rem 0 0 0;
    font-size: 0.78rem;
    color: var(--color-text-muted);
}
.insight-legend {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem 0.85rem;
    margin: 0.15rem 0 0 0;
    font-size: 0.78rem;
    color: var(--color-text-muted);
}
.scene-legend-item {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
}
.scene-legend-swatch {
    width: 0.65rem;
    height: 0.65rem;
    border-radius: 2px;
    flex: none;
}
""".strip()
