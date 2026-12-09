"""HopeHub - Donation & Child Welfare Platform
Minor Project-1 | B.Tech CSE, LNCT Indore | Aman Pandey & Avni Pal

Python (Streamlit) loads the photos and serves the app.
The screens and buttons are in hopehub.html (HTML / CSS / JavaScript).

Run:  streamlit run app.py
"""
import base64
import json
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="HopeHub", page_icon="💜", layout="wide")

BASE_DIR = Path(__file__).resolve().parent
PHOTOS = ["hero-girl", "need-bags", "need-meals", "need-uniforms"]


@st.cache_data
def build_page():
    """Read hopehub.html and put the photos from the assets folder inside it."""
    # 'assets' or 'Assets' - both work
    folder = next((p for p in BASE_DIR.iterdir()
                   if p.is_dir() and p.name.lower() == "assets"), None)
    images = {}
    if folder:
        for name in PHOTOS:
            photo = folder / f"{name}.jpg"
            if photo.exists():
                data = base64.b64encode(photo.read_bytes()).decode()
                images[name] = "data:image/jpeg;base64," + data
    html = (BASE_DIR / "hopehub.html").read_text(encoding="utf-8")
    return html.replace("/*IMAGES*/{}", json.dumps(images))


# Hide Streamlit's own header and let the app fill the whole screen
st.markdown(
    """
<style>
  header, footer, [data-testid="stToolbar"] {display:none !important;}
  .stApp iframe {position:fixed; top:0; left:0; width:100vw !important;
                 height:100vh !important; height:100dvh !important;
                 border:0; z-index:999999;}
</style>
""",
    unsafe_allow_html=True,
)

st.iframe(build_page(), height=800)
