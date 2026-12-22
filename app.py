# E-ledger explainer - web version (Streamlit)
# Run with:  streamlit run app.py   (or double-click run_app.bat)
# It opens in the browser at http://localhost:8501
#
# What it does, in plain English:
#   The two pages are ready-made HTML files in this folder:
#     explainer.html - the interactive T-account picture with the three versions
#     notes.html     - the text on what the explainer adds to the standard
#   This app simply shows each file in its own tab.

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

# Step 1: use the full width of the browser window
st.set_page_config(page_title="E-ledger explainer", layout="wide")

# Step 2: find the folder this script is in, so the HTML files are found
# both on your computer and on Streamlit Cloud
HERE = Path(__file__).parent


def show_page(file_name, height):
    """Read one HTML file and show it inside the app.

    height is how many pixels tall the page area is. The page scrolls
    inside that area if it is longer.
    """
    html = (HERE / file_name).read_text(encoding="utf-8")
    components.html(html, height=height, scrolling=True)


# Step 3: one tab per page
tab1, tab2 = st.tabs(["Explainer", "What it adds to the standard"])

with tab1:
    show_page("explainer.html", height=3200)

with tab2:
    show_page("notes.html", height=2600)
