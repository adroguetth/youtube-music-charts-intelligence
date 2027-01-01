"""
Cards
============================================================================
Reusable card shell for dashboard analyses. It renders a bordered container
with a title and an optional subtitle; the caller supplies the card content
(chart, table or placeholder).

Features
--------
- render_card(): bordered Streamlit container with title and subtitle.
- _header_html(): escaped title/subtitle markup.
- Styling comes from the .card-* classes injected by components/theme.py.
- No calculations, chart code, i18n lookups or page layout.

Dependencies
------------
- Internal: none.
- External: streamlit.
- Downstream: app.py, pages/*.

Requirements
------------
- streamlit>=1.30 (st.container(border=True)).

Notes
-----
- The function returns the container so callers can use:
      with render_card(title, subtitle):
          render_chart(...)
- Title and subtitle are plain text and are escaped before insertion.
- Visible text is passed by the caller; this module never hardcodes it.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

import html

import streamlit as st


# ============================================================================
# PUBLIC API
# ============================================================================
def render_card(title, subtitle=None):
    """
    Render a bordered card with a title and an optional subtitle.

    Parameters
    ----------
    title : str
        Card title, normally resolved with i18n.t() by the caller.
    subtitle : str, optional
        Supporting line displayed below the title.

    Returns
    -------
    streamlit.delta_generator.DeltaGenerator
        The card container, so the caller can render its content inside it.
    """
    container = st.container(border=True)
    with container:
        st.markdown(
            _header_html(title, subtitle),
            unsafe_allow_html=True,
        )
    return container


# ============================================================================
# HELPERS
# ============================================================================
def _header_html(title, subtitle=None):
    """Return the escaped title/subtitle markup for one card."""
    parts = [
        '<div class="card-header">',
        f'  <h3 class="card-title">{html.escape(str(title))}</h3>',
    ]
    if subtitle:
        parts.append(
            f'  <p class="card-subtitle">{html.escape(str(subtitle))}</p>'
        )
    parts.append("</div>")
    return "\n".join(parts)
