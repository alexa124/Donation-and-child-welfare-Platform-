"""HopeHub - Donation & Child Welfare Platform (Streamlit version)
Minor Project-1 | B.Tech CSE, LNCT Indore | Aman Pandey & Avni Pal

Run locally:  streamlit run app.py
Deploy free:  push this folder to GitHub -> share.streamlit.io -> deploy (main file: app.py)
"""
import base64
import copy
import os
import re

import streamlit as st

st.set_page_config(
    page_title="HopeHub - Donation & Child Welfare Platform",
    page_icon="💜",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------- theme / css
st.markdown(
    """
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header[data-testid="stHeader"] {visibility: visible; background: transparent;}
    [data-testid="stAppDeployButton"] {display: none !important;}
    [data-testid="manageAppButton"] {display: none !important;}
    div[data-testid="stToolbar"] {display: none !important;}
    /* Subtle purple/pink glow behind the glass cards, so the
       transparency has something to show through. */
    .stApp {background: radial-gradient(1000px 520px at 12% -5%, rgba(168,85,247,0.22), transparent 60%), radial-gradient(820px 460px at 96% 108%, rgba(236,72,153,0.15), transparent 60%), #17102B !important;}
    /* Hamburger menu button (top-left): native sidebar toggle, shown as 3 lines */
    [data-testid="collapsedControl"] {display: flex !important; visibility: visible !important; color: #A78BFA !important;}
    [data-testid="collapsedControl"] svg {display: none;}
    [data-testid="collapsedControl"]::before {content: "☰"; font-size: 1.5rem; line-height: 1; color: #A78BFA;}
    /* Raised 3D buttons - soft shadow, gradient, lift on hover, press on click.
       Only primary/secondary buttons: tertiary buttons stay plain text. */
    [data-testid="stBaseButton-secondary"], [data-testid="stBaseButton-primary"] {
      border-radius: 12px !important;
      box-shadow: 0 4px 10px rgba(0,0,0,0.35), inset 0 1px 0 rgba(255,255,255,0.18) !important;
      border: 1px solid rgba(255,255,255,0.10) !important;
      transition: transform 0.08s ease, box-shadow 0.08s ease !important;
    }
    [data-testid="stBaseButton-secondary"]:hover, [data-testid="stBaseButton-primary"]:hover {
      transform: translateY(-1px);
      box-shadow: 0 7px 16px rgba(0,0,0,0.45), inset 0 1px 0 rgba(255,255,255,0.22) !important;
    }
    [data-testid="stBaseButton-secondary"]:active, [data-testid="stBaseButton-primary"]:active {
      transform: translateY(1px);
      box-shadow: 0 2px 6px rgba(0,0,0,0.35) !important;
    }
    /* Tertiary buttons (category names, View All) are plain text, never pills */
    [data-testid="stBaseButton-tertiary"] {background:transparent !important;border:none !important;box-shadow:none !important;color:#F3E8FF !important;padding:2px 0 !important;min-height:0 !important;}
    /* Category tiles are one fixed size everywhere (like the web version):
       never stretched by a wide column, same in Explore and Quick Donate. */
    .cat-tile {width:min(110px,17vw);max-width:100%;aspect-ratio:1;margin:0 auto;border-radius:12px;display:flex;align-items:center;justify-content:center;}
    /* Cards (bordered containers) are glass: see-through dark purple
       with a soft blur, like the web version with a transparency effect */
    div[data-testid="stVerticalBlockBorderWrapper"] {background:rgba(36,22,64,0.62) !important;border:1px solid rgba(167,139,250,0.28) !important;border-radius:16px !important;backdrop-filter:blur(10px) !important;-webkit-backdrop-filter:blur(10px) !important;}
    /* Navigation drawer: slides in from the LEFT like the web version,
       overlaying the page instead of pushing content down. */
    @keyframes drawerIn {from {transform:translateX(-105%);} to {transform:translateX(0);}}
    div[data-testid="stVerticalBlockBorderWrapper"]:has(.drawer-marker) {position:fixed !important;left:0 !important;top:0 !important;height:100vh !important;height:100dvh !important;width:min(320px,85vw) !important;z-index:999999 !important;overflow-y:auto !important;border-radius:0 16px 16px 0 !important;box-shadow:8px 0 32px rgba(0,0,0,0.25) !important;animation:drawerIn 0.25s ease-out !important;}
    /* On phones only the small rows stay side-by-side: top bar,
       category tiles, need cards, section headers. */
    @media (max-width: 768px) {
      div[data-testid="stHorizontalBlock"]:has([data-testid="stTextInput"]) {flex-direction:row !important;flex-wrap:nowrap !important;}
      div[data-testid="stHorizontalBlock"]:has(.cat-tile) {flex-direction:row !important;flex-wrap:nowrap !important;}
      div[data-testid="stHorizontalBlock"]:has(.need-title) {flex-direction:row !important;flex-wrap:nowrap !important;}
      div[data-testid="stHorizontalBlock"]:has(.need-btns) {flex-direction:row !important;flex-wrap:nowrap !important;}
      div[data-testid="stHorizontalBlock"]:has(.section-title) {flex-direction:row !important;flex-wrap:nowrap !important;}
      .stat-card {flex:1 1 40% !important;}
    }
    [data-testid="stBaseButton-primary"] {
      background: linear-gradient(135deg,#7C3AED,#A855F7 60%,#C084FC) !important;
      color: white !important;
      box-shadow: 0 6px 16px rgba(124,58,237,0.5), inset 0 1px 0 rgba(255,255,255,0.3) !important;
    }
    .block-container {padding-top: 1rem; padding-bottom: 2rem;}
    .hero-photo {width:100%;height:260px;object-fit:cover;border-radius:12px;display:block;}
    .hero-body {padding:24px 24px 26px 24px;}
    .hero-body h1 {color:#F3E8FF !important;margin:0;font-size:2rem;line-height:1.15;}
    .hero-body h1 span {color:#A78BFA !important;}
    .hero-body p {color:#C4B5FD !important;margin:10px 0 0 0;font-size:1.05rem;}
    .stat-grid {display:flex;flex-wrap:wrap;gap:12px;margin:14px 0 6px 0;}
    .stat-card {flex:1 1 0;min-width:0;background:rgba(36,22,64,0.62);border:1px solid rgba(167,139,250,0.28);border-radius:16px;padding:16px;display:flex;align-items:center;gap:14px;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);}
    .stat-icon {width:52px;height:52px;border-radius:14px;background:#F3E8FF;display:flex;align-items:center;justify-content:center;font-size:1.6rem;flex-shrink:0;}
    .stat-icon svg {width:28px;height:28px;}
    .need-title {color:#F3E8FF;font-weight:700;font-size:1.05rem;line-height:1.25;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
    .stat-num {font-size:1.4rem;font-weight:800;color:#F3E8FF;line-height:1.1;}
    .stat-label {color:#C4B5FD;font-size:0.85rem;margin-top:2px;}
    .emoji-tile {background:linear-gradient(135deg,#2A1745,#241640);border-radius:12px;height:110px;display:flex;align-items:center;justify-content:center;font-size:3rem;}
    .pill {display:inline-block;padding:3px 12px;border-radius:999px;font-size:0.8rem;font-weight:600;margin:2px 0 8px 0;}
    .pbar {height:8px;background:#3D2361;border-radius:999px;overflow:hidden;margin:4px 0 6px 0;}
    .pbar > div {height:100%;background:linear-gradient(90deg,#A855F7,#EC4899);border-radius:999px;}
    .bar-row {display:flex;justify-content:space-between;color:#C4B5FD;font-size:0.85rem;}
    .bar-row b {color:#F3E8FF;}
    .banner {background:linear-gradient(135deg,rgba(46,16,101,0.8),rgba(76,29,149,0.8) 55%,rgba(109,40,217,0.8));border:1px solid rgba(167,139,250,0.28);padding:22px 24px;border-radius:14px;margin-top:20px;text-align:left;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);}
    .banner h3 {margin:0 0 6px 0;color:#F3E8FF;font-size:1.3rem;line-height:1.3;}
    .banner p {margin:0;color:#C4B5FD;}
</style>
""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- data
CATEGORIES = {
    "Food": "🍲",
    "Books": "📚",
    "Clothes": "👕",
    "Stationery": "✏️",
    "Education": "🎓",
    "Medical": "🩺",
    "Toys": "🧸",
    "Other": "✨",
}

# Pastel pill colours per category (background, text)
PILL = {
    "Food": ("#FFEDD5", "#9A3412"),
    "Books": ("#DBEAFE", "#1E40AF"),
    "Clothes": ("#EDE9FE", "#5B21B6"),
    "Stationery": ("#FCE7F3", "#9D174D"),
    "Education": ("#D1FAE5", "#065F46"),
    "Medical": ("#FEE2E2", "#991B1B"),
    "Toys": ("#FEF3C7", "#92400E"),
    "Other": ("#E5E7EB", "#374151"),
}

# Folder where this app.py lives - images are looked up next to it,
# so the app works whether it is at the repo root or inside a subfolder.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _assets_dir():
    """Find the images folder next to app.py, ignoring letter case.

    GitHub uploads often create 'Assets' (capital A) while code asks for
    'assets' - Linux is case-sensitive, so accept either spelling.
    """
    for name in os.listdir(BASE_DIR):
        if name.lower() == "assets" and os.path.isdir(os.path.join(BASE_DIR, name)):
            return os.path.join(BASE_DIR, name)
    return os.path.join(BASE_DIR, "assets")


ASSETS_DIR = _assets_dir()

# Thumbnail photo per category - same photos as the Muse web version.
# Categories with no photo (Stationery, Medical, Toys, Other) fall back to
# a pastel category-icon tile, exactly like the web version does.
THUMB = {
    "Books": os.path.join(ASSETS_DIR, "need-bags.jpg"),
    "Food": os.path.join(ASSETS_DIR, "need-meals.jpg"),
    "Clothes": os.path.join(ASSETS_DIR, "need-uniforms.jpg"),
    "Education": os.path.join(ASSETS_DIR, "hero-girl.jpg"),
}

# Category icons - same line-icon style and colours as the Muse web version
# (foreground colour, pastel background, simple SVG path data).
ICONS = {
    "Food": ("#e8762d", "#fff1e4",
             '<path d="M3 11h18"/><path d="M5 11c0 4.4 3.1 7 7 7s7-2.6 7-7"/><line x1="9" y1="7" x2="9" y2="5"/><line x1="15" y1="7" x2="15" y2="5"/>'),
    "Books": ("#3d7bff", "#e8f0ff",
              '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>'),
    "Clothes": ("#8b46e8", "#f2e8ff",
                '<path d="M20.38 3.46 16 2a4 4 0 0 1-8 0L3.62 3.46a2 2 0 0 0-1.34 2.23l.58 3.47a1 1 0 0 0 .99.84H6v10a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V10h2.15a1 1 0 0 0 .99-.84l.58-3.47a2 2 0 0 0-1.34-2.23z"/>'),
    "Stationery": ("#e8437c", "#ffe9f1",
                   '<path d="M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z"/>'),
    "Education": ("#159a6c", "#e2f6ec",
                  '<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5"/>'),
    "Medical": ("#e5484d", "#ffecec",
                '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M12 11v4M10 13h4"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/>'),
    "Toys": ("#d9930d", "#fff3d6",
             '<circle cx="12" cy="13" r="5"/><circle cx="7.5" cy="8.5" r="2"/><circle cx="16.5" cy="8.5" r="2"/><circle cx="10" cy="12" r="0.6" fill="currentColor" stroke="none"/><circle cx="14" cy="12" r="0.6" fill="currentColor" stroke="none"/>'),
    "Other": ("#6b6880", "#eeeef4",
              '<circle cx="5" cy="12" r="1.5" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="1.5" fill="currentColor" stroke="none"/><circle cx="19" cy="12" r="1.5" fill="currentColor" stroke="none"/>'),
}


def category_icon_tile(category):
    """Pastel square tile with the category's line icon - same look as the web version.
    Fixed size (never stretched); color is set so currentColor details (the
    'Other' dots, teddy eyes) render in the icon colour, not white."""
    fg, bg, paths = ICONS.get(category, ICONS["Other"])
    return (f"<div class='cat-tile' style='background:{bg};color:{fg};'>"
            f"<svg style='width:55%;height:auto;' viewBox='0 0 24 24' fill='none' stroke='{fg}' "
            f"stroke-width='2' stroke-linecap='round' stroke-linejoin='round'>{paths}</svg></div>")


# Line icons for the stat cards (Feather-style, like the web version).
STAT_SVGS = {
    "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "heart": '<path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/>',
    "check": '<polyline points="20 6 9 17 4 12"/>',
}


def _line_svg(paths, color, size=28):
    """One inline SVG line icon in the given colour."""
    return (f"<svg width='{size}' height='{size}' viewBox='0 0 24 24' fill='none' stroke='{color}' "
            f"stroke-width='2' stroke-linecap='round' stroke-linejoin='round'>{paths}</svg>")


# Progress-bar gradient per category (web version: Food/Books orange, rest purple-pink).
BAR_GRADIENT = {
    "Food": "linear-gradient(90deg,#FBBF24,#F97316)",
    "Books": "linear-gradient(90deg,#FBBF24,#F97316)",
}

# Gradient initial tiles for Top NGOs (web version colours).
NGO_TILE = {
    "ABC Foundation": ("AF", "linear-gradient(135deg,#7C3AED,#A855F7)"),
    "FoodCare India": ("FI", "linear-gradient(135deg,#F97316,#FB923C)"),
    "Bright Future NGO": ("BF", "linear-gradient(135deg,#10B981,#34D399)"),
    "Care & Share": ("CS", "linear-gradient(135deg,#EC4899,#F472B6)"),
}

DEFAULT_NEEDS = [
    {"id": 1, "title": "School Bags for 30 Children", "ngo": "ABC Foundation",
     "location": "Bhopal, MP", "category": "Books", "needed": 30, "raised": 15,
     "unit": "bags", "emoji": "🎒",
     "desc": "30 school-going children of ABC Foundation need durable school bags "
             "with compartments for books, lunch box and water bottle."},
    {"id": 2, "title": "Nutritious Meals for 50 Children", "ngo": "FoodCare India",
     "location": "Indore, MP", "category": "Food", "needed": 50, "raised": 28,
     "unit": "meals", "emoji": "🍲",
     "desc": "One month of hot, nutritious lunch for 50 children - dal, rice, "
             "seasonal vegetables and milk, served fresh every day."},
    {"id": 3, "title": "Winter Uniforms for 20 Children", "ngo": "Care & Share",
     "location": "Jabalpur, MP", "category": "Clothes", "needed": 20, "raised": 7,
     "unit": "uniforms", "emoji": "🧥",
     "desc": "Warm winter uniforms - sweater, trousers and woollen cap - for 20 "
             "children before the cold season starts."},
    {"id": 4, "title": "Stationery Kits for 40 Children", "ngo": "Bright Future NGO",
     "location": "Gwalior, MP", "category": "Stationery", "needed": 40, "raised": 22,
     "unit": "kits", "emoji": "✏️",
     "desc": "Complete stationery kit: notebooks, pencils, eraser, sharpener, scale, "
             "colours and geometry box for 40 children."},
    {"id": 5, "title": "Medical Checkup Camp for 60 Children", "ngo": "FoodCare India",
     "location": "Indore, MP", "category": "Medical", "needed": 60, "raised": 35,
     "unit": "checkups", "emoji": "🩺",
     "desc": "Free health checkup camp - height, weight, eyesight, dental screening "
             "and basic medicines for 60 children."},
    {"id": 6, "title": "Story Books for 25 Children", "ngo": "ABC Foundation",
     "location": "Bhopal, MP", "category": "Education", "needed": 25, "raised": 10,
     "unit": "books", "emoji": "📚",
     "desc": "Age-appropriate Hindi and English story books to build a small reading "
             "corner library for 25 children."},
    {"id": 7, "title": "Toys for 35 Children", "ngo": "Care & Share",
     "location": "Jabalpur, MP", "category": "Toys", "needed": 35, "raised": 12,
     "unit": "toys", "emoji": "🧸",
     "desc": "Safe, educational toys - building blocks, puzzles and soft toys - for "
             "35 children in the shelter home."},
    {"id": 8, "title": "School Fees Support for 15 Children", "ngo": "Bright Future NGO",
     "location": "Gwalior, MP", "category": "Education", "needed": 15, "raised": 6,
     "unit": "children", "emoji": "🎓",
     "desc": "One term of school fees for 15 children from low-income families so "
             "that no child drops out mid-year."},
]

DEFAULT_NGOS = [
    {"name": "ABC Foundation", "location": "Bhopal, MP", "rating": 4.8, "reviews": 120,
     "focus": "Education & Nutrition", "children": 1250, "drives": 86, "emoji": "🏫",
     "desc": "Working since 2015 for child education in Bhopal - runs learning centres, "
             "distributes school kits and supports nutrition for underprivileged children."},
    {"name": "FoodCare India", "location": "Indore, MP", "rating": 4.6, "reviews": 98,
     "focus": "Food & Health", "children": 980, "drives": 64, "emoji": "🍲",
     "desc": "Serves hot meals and organises health camps for children across Indore. "
             "Every donation is tracked from kitchen to child."},
    {"name": "Bright Future NGO", "location": "Gwalior, MP", "rating": 4.7, "reviews": 75,
     "focus": "Education & Skill Development", "children": 860, "drives": 52, "emoji": "🌟",
     "desc": "Runs weekend learning and skill classes for children in Gwalior, with a "
             "focus on reading, maths and computer basics."},
    {"name": "Care & Share", "location": "Jabalpur, MP", "rating": 4.5, "reviews": 63,
     "focus": "Clothing & Shelter", "children": 720, "drives": 41, "emoji": "🤝",
     "desc": "Supports shelter homes in Jabalpur with clothes, blankets, toys and "
             "daily essentials for children without family support."},
]

MONTHLY_DONATIONS = {
    "Jun": 92, "Jul": 118, "Aug": 105, "Sep": 142, "Oct": 167, "Nov": 189, "Dec": 154,
}

# ---------------------------------------------------------------- session state
def init_state():
    if "user" not in st.session_state:
        st.session_state.user = None
    if "accounts" not in st.session_state:
        st.session_state.accounts = {
            "aman@gmail.com": {"name": "Aman Pandey", "password": "amanpandey", "role": "Donor"},
        }
    if "page" not in st.session_state:
        st.session_state.page = "Dashboard"
    if "needs" not in st.session_state:
        st.session_state.needs = copy.deepcopy(DEFAULT_NEEDS)
    if "donations" not in st.session_state:
        st.session_state.donations = []
    if "activity" not in st.session_state:
        st.session_state.activity = [
            {"text": "You donated Books (10) to ABC Foundation", "when": "2 days ago"},
            {"text": "You donated Food (20) to FoodCare India", "when": "5 days ago"},
            {"text": "You donated Stationery (15) to Bright Future NGO", "when": "1 week ago"},
            {"text": "You donated Clothes (8) to Care & Share", "when": "2 weeks ago"},
        ]
    if "bookmarks" not in st.session_state:
        st.session_state.bookmarks = {1}
    if "view_need" not in st.session_state:
        st.session_state.view_need = None
    if "view_ngo" not in st.session_state:
        st.session_state.view_ngo = None
    if "donate_category" not in st.session_state:
        st.session_state.donate_category = "All"
    if "needs_category" not in st.session_state:
        st.session_state.needs_category = "All"
    if "pending_query" not in st.session_state:
        st.session_state.pending_query = ""
    if "volunteers" not in st.session_state:
        st.session_state.volunteers = []
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "flash" not in st.session_state:
        st.session_state.flash = None
    if "menu_open" not in st.session_state:
        st.session_state.menu_open = False
    if "notif_open" not in st.session_state:
        st.session_state.notif_open = False
    if "avatar_open" not in st.session_state:
        st.session_state.avatar_open = False


init_state()

# ---------------------------------------------------------------- helpers
def get_need(nid):
    for n in st.session_state.needs:
        if n["id"] == nid:
            return n
    return None


def need_progress(need):
    return need["raised"] / need["needed"] if need["needed"] else 0


def goto(page):
    st.session_state.page = page
    st.session_state.view_need = None
    st.session_state.view_ngo = None
    st.session_state.menu_open = False
    st.session_state.notif_open = False
    st.session_state.avatar_open = False
    st.rerun()


def show_image(path, emoji, category=None):
    """Show a local photo if it exists. If the category has no photo (like
    Stationery/Medical in the web version), show its pastel icon tile.
    The app never crashes on a missing image file."""
    if path and os.path.exists(path):
        st.image(path, width="stretch")
    elif category and category in ICONS:
        st.markdown(category_icon_tile(category), unsafe_allow_html=True)
    else:
        st.markdown(
            f"<div class='emoji-tile'>{emoji}</div>",
            unsafe_allow_html=True,
        )


@st.cache_data
def _hero_data_uri():
    """Hero photo as a data URI, computed once and cached. Without this,
    every button click re-read and re-encoded the 175KB photo, which is
    a big part of why the app felt slow."""
    hero_path = os.path.join(ASSETS_DIR, "hero-girl.jpg")
    if os.path.exists(hero_path):
        try:
            with open(hero_path, "rb") as f:
                return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()
        except Exception:
            return None
    return None


def hero_banner():
    """Hero card like the web version: photo on top, headline and subtitle
    below, full-width Explore Needs button."""
    img_uri = _hero_data_uri()
    with st.container(border=True):
        if img_uri:
            st.markdown(
                f"<img src='{img_uri}' alt='School supplies' class='hero-photo'>",
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                "<div class='emoji-tile' style='height:260px;'>💜</div>",
                unsafe_allow_html=True,
            )
        st.markdown(
            """<div class="hero-body">
  <h1>Small Act,<br><span>Big Impact.</span></h1>
  <p>Your little contribution can bring a big change in a child's life.</p>
</div>""",
            unsafe_allow_html=True,
        )
        if st.button("Explore Needs →", type="primary", width="stretch"):
            st.session_state.needs_category = "All"
            goto("Needs")


def stat_cards(total_donations):
    """4 stat cards in one row (2x2 on phones) with pastel icon tiles and
    line icons - like the web version."""
    stats = [
        (total_donations, "Total Donations", "users", "#E8F0FF"),
        (320, "Happy Donors", "heart", "#F2E8FF"),
        (560, "Completed Drives", "check", "#FEF3C7"),
        (4250, "Children Impacted", "users", "#EDE9FE"),
    ]
    cards = []
    for num, label, icon, bg in stats:
        cards.append(
            f"<div class='stat-card'><div class='stat-icon' style='background:{bg};'>"
            f"{_line_svg(STAT_SVGS[icon], '#7C6BB0')}</div>"
            f"<div><div class='stat-num'>{num:,}</div><div class='stat-label'>{label}</div></div></div>"
        )
    st.markdown(f"<div class='stat-grid'>{''.join(cards)}</div>", unsafe_allow_html=True)


def category_tile_grid(prefix, on_pick, row_sizes=None):
    """Grid of category tiles: the exact pastel SVG icon tile from the web
    version, with the category name as a text button below it."""
    cat_names = list(CATEGORIES.keys())
    if row_sizes is None:
        row_sizes = [4] * ((len(cat_names) + 3) // 4)
    idx = 0
    for size in row_sizes:
        cols = st.columns(size)
        for i, cat in enumerate(cat_names[idx:idx + size]):
            with cols[i]:
                st.markdown(category_icon_tile(cat), unsafe_allow_html=True)
                if st.button(cat, key=f"{prefix}_{cat}", type="tertiary", width="stretch"):
                    on_pick(cat)
        idx += size


def bookmark_button(need):
    marked = need["id"] in st.session_state.bookmarks
    label = "🔖 Bookmarked" if marked else "🔖 Bookmark"
    if st.button(label, key=f"bm_{need['id']}", width="stretch"):
        if marked:
            st.session_state.bookmarks.discard(need["id"])
            st.session_state.flash = "Removed from bookmarks."
        else:
            st.session_state.bookmarks.add(need["id"])
            st.session_state.flash = "🔖 Saved to My Bookmarks."
        st.rerun()


def need_card(need):
    """One need card like the web version: photo left, title/NGO/pill in the
    middle, raised-needed + progress bar on the right; Donate / Details /
    Bookmark buttons below."""
    with st.container(border=True):
        img_col, txt_col, num_col = st.columns([1, 2.1, 1.1])
        with img_col:
            thumb = THUMB.get(need["category"])
            show_image(thumb, need["emoji"], need["category"])
        with txt_col:
            st.markdown(f"<div class='need-title'>{need['title']}</div>", unsafe_allow_html=True)
            st.caption(f"{need['ngo']}  •  {need['location']}")
            bg, fg = PILL.get(need["category"], ("#E5E7EB", "#374151"))
            st.markdown(
                f"<span class='pill' style='background:{bg};color:{fg};'>{need['category']}</span>",
                unsafe_allow_html=True,
            )
        with num_col:
            remaining = need["needed"] - need["raised"]
            pct = int(need_progress(need) * 100)
            bar = BAR_GRADIENT.get(need["category"], "linear-gradient(90deg,#A855F7,#EC4899)")
            st.markdown(
                f"""<div style='text-align:right;'><b style='color:#F3E8FF;font-size:1.05rem;'>{need['raised']} / {need['needed']}</b></div>
<div class='pbar'><div style='width:{pct}%;background:{bar};'></div></div>
<div style='text-align:right;color:#C4B5FD;font-size:0.85rem;'>{remaining} still needed</div>""",
                unsafe_allow_html=True,
            )
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown("<span class='need-btns'></span>", unsafe_allow_html=True)
            if st.button("💜 Donate", key=f"donate_{need['id']}",
                         type="primary", width="stretch",
                         disabled=(remaining <= 0)):
                donate_dialog(need)
        with c2:
            if st.button("👁️ Details", key=f"details_{need['id']}", width="stretch"):
                st.session_state.view_need = need["id"]
                st.session_state.page = "Needs"
                st.rerun()
        with c3:
            bookmark_button(need)


@st.dialog("💜 Donate")
def donate_dialog(need):
    st.write(f"**{need['emoji']} {need['title']}**")
    st.write(f"{need['ngo']}  •  {need['location']}")
    remaining = need["needed"] - need["raised"]
    st.write(f"Still needed: **{remaining} {need['unit']}**")
    qty = st.number_input(
        f"Quantity ({need['unit']})",
        min_value=1, max_value=max(remaining, 1), value=1, step=1,
    )
    st.write(f"Total amount: **₹{qty * 100}**  (₹100 per item)")
    if st.button("✅ Confirm Donation", type="primary", width="stretch"):
        need["raised"] += qty
        st.session_state.donations.insert(0, {
            "need": need["title"], "ngo": need["ngo"], "qty": qty,
            "unit": need["unit"], "amount": qty * 100,
            "when": "Just now", "status": "Confirmed",
        })
        st.session_state.activity.insert(0, {
            "text": f"You donated {need['category']} ({qty}) to {need['ngo']}",
            "when": "Just now",
        })
        st.session_state.flash = "🎉 Thank you! Donation successful — progress bar, activity and My Donations updated."
        st.rerun()

# ---------------------------------------------------------------- auth (login / signup)
def auth_page():
    left, right = st.columns([1.25, 1])
    with left:
        st.markdown(
            """
<div class="hero-card" style="margin-bottom:0;">
  <div class="hero-body">
    <h1>💜 HopeHub</h1>
    <p>Share Today, Change Tomorrow — Donation &amp; Child Welfare Platform</p>
  </div>
</div>
""",
            unsafe_allow_html=True,
        )
    with right:
        show_image(os.path.join(ASSETS_DIR, "hero-girl.jpg"), "💜")
    st.write("Log in to donate, bookmark needs and track your impact. New here? "
             "Create a free account in 30 seconds.")

    tab_login, tab_signup = st.tabs(["🔐 Login", "📝 Sign Up"])

    with tab_login:
        with st.form("login_form"):
            email = st.text_input("Email", placeholder="aman@gmail.com")
            password = st.text_input("Password", type="password", placeholder="amanpandey")
            submitted = st.form_submit_button("Log In", type="primary", width="stretch")
            if submitted:
                acc = st.session_state.accounts.get(email.strip().lower())
                if acc and acc["password"] == password:
                    st.session_state.user = {
                        "name": acc["name"],
                        "email": email.strip().lower(),
                        "role": acc["role"],
                    }
                    st.query_params["u"] = email.strip().lower()
                    st.success(f"Welcome back, {acc['name']}! 🎉")
                    st.rerun()
                else:
                    st.error("Galat email ya password. Demo account: aman@gmail.com / amanpandey")
        st.info("💡 **Demo account** — Email: `aman@gmail.com`  |  Password: `amanpandey`")

    with tab_signup:
        with st.form("signup_form"):
            name = st.text_input("Full name", placeholder="Aman Pandey")
            email = st.text_input("Email", placeholder="you@example.com")
            password = st.text_input("Password", type="password")
            confirm = st.text_input("Confirm password", type="password")
            submitted = st.form_submit_button("Create Account", type="primary", width="stretch")
            if submitted:
                email_key = email.strip().lower()
                if not name or not email or not password:
                    st.error("Please fill all fields.")
                elif password != confirm:
                    st.error("Passwords do not match.")
                elif email_key in st.session_state.accounts:
                    st.error("Is email se account pehle se hai — please log in.")
                else:
                    st.session_state.accounts[email_key] = {
                        "name": name, "password": password, "role": "Donor",
                    }
                    st.session_state.user = {"name": name, "email": email_key, "role": "Donor"}
                    st.query_params["u"] = email_key
                    st.success(f"Account created — welcome to HopeHub, {name}! 🎉")
                    st.rerun()

    st.divider()
    st.caption("Minor Project-1 • B.Tech CSE, LNCT Indore • Aman Pandey & Avni Pal")


# ---------------------------------------------------------------- sidebar
PAGES = ["Dashboard", "Donate", "Needs", "My Donations", "My Bookmarks",
         "NGOs", "Volunteer", "Impact", "About Us", "Contact Us"]
PAGE_ICONS = {
    "Dashboard": "🏠", "Donate": "🎁", "Needs": "🧒", "My Donations": "💜",
    "My Bookmarks": "🔖", "NGOs": "🏫", "Volunteer": "🙌", "Impact": "📈",
    "About Us": "ℹ️", "Contact Us": "📞",
}


def sidebar():
    with st.sidebar:
        st.markdown("## 💜 HopeHub")
        st.caption("Share Today, Change Tomorrow")
        if st.session_state.user:
            st.success(f"👤 **{st.session_state.user['name']}**\n\n{st.session_state.user['role']}")
            if st.button("🚪 Log Out", width="stretch"):
                st.session_state.user = None
                st.session_state.page = "Dashboard"
                st.query_params.clear()
                st.rerun()
        st.divider()
        for p in PAGES:
            is_active = (p == st.session_state.page)
            if st.button(f"{PAGE_ICONS[p]}  {p}", key=f"nav_{p}", width="stretch",
                         type="primary" if is_active else "secondary"):
                if p == "Needs":
                    st.session_state.needs_category = "All"
                goto(p)
        st.divider()
        st.caption("Minor Project-1 • LNCT Indore")
        st.markdown(
            """
<div style="background:rgba(36,22,64,0.62);border:1px solid rgba(167,139,250,0.28);border-radius:16px;padding:18px;text-align:center;margin-top:12px;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);">
  <div style="font-size:2.2rem;">💗</div>
  <p style="color:#F3E8FF;font-weight:700;margin:8px 0;">Be the reason<br>someone smiles today.</p>
</div>
""",
            unsafe_allow_html=True,
        )
        if st.button("🎁 Donate Now", key="sidebar_donate", type="primary", width="stretch"):
            goto("Donate")


# ---------------------------------------------------------------- top bar
def _search_changed():
    """Search text changed: full rerun so the live results panel and the
    Needs page mirror the new query. (The top bar is a fragment, so
    without this the results outside it would not update as you type.)"""
    st.rerun()


@st.fragment
def top_bar():
    """Top bar like the web version on every page: hamburger menu + search
    + bell + avatar. All three controls are real buttons that toggle a
    panel below the top bar (no popovers: popovers did not open reliably
    on the user's phone). Only one panel is open at a time.
    This is a fragment: tapping a toggle reruns ONLY the top bar, not
    the whole dashboard, so the buttons respond instantly instead of
    re-loading the hero photo, needs and tiles on every tap."""
    ham_col, search_col, bell_col, avatar_col = st.columns([1.5, 5.5, 1, 1])
    with ham_col:
        if st.button("☰", key="hamburger", width="stretch"):
            # Always OPEN (never toggle): a second tap while the rerun is
            # still slow must not close the drawer again.
            st.session_state.menu_open = True
            st.session_state.notif_open = False
            st.session_state.avatar_open = False
            # No st.rerun(): the fragment reruns itself on the click.
    with search_col:
        st.text_input("🔍 Search for needs, NGOs, donation drives…",
                      placeholder="Search for needs, NGOs…",
                      label_visibility="collapsed",
                      key="top_search",
                      on_change=_search_changed)
    with bell_col:
        if st.button("🔔", key="bell_btn", width="stretch"):
            st.session_state.notif_open = not st.session_state.notif_open
            st.session_state.menu_open = False
            st.session_state.avatar_open = False
            # No st.rerun(): the fragment reruns itself on the click.
    with avatar_col:
        user = st.session_state.user or {"name": "Guest", "email": "", "role": ""}
        initials = "".join(w[0] for w in user["name"].split()[:2]).upper() or "?"
        if st.button(f"{initials} ⌄", key="avatar_btn", width="stretch"):
            st.session_state.avatar_open = not st.session_state.avatar_open
            st.session_state.menu_open = False
            st.session_state.notif_open = False
            # No st.rerun(): the fragment reruns itself on the click.

    if st.session_state.menu_open:
        with st.container(border=True):
            st.markdown("<span class='drawer-marker'></span>", unsafe_allow_html=True)
            close_col, _ = st.columns([1, 5])
            with close_col:
                if st.button("✕ Close", key="menu_close", width="stretch"):
                    st.session_state.menu_open = False
                    # No st.rerun(): the fragment reruns itself on the click.
            st.markdown(
                """
<div style="display:flex;align-items:center;gap:12px;margin-bottom:12px;">
  <div style="width:48px;height:48px;border-radius:14px;background:linear-gradient(135deg,#A855F7,#EC4899);display:flex;align-items:center;justify-content:center;font-size:1.6rem;flex-shrink:0;">💜</div>
  <div><div style="font-size:1.3rem;font-weight:800;color:#F3E8FF;line-height:1.1;">HopeHub</div>
  <div style="color:#C4B5FD;font-size:0.85rem;">Share Today, Change Tomorrow</div></div>
</div>
""",
                unsafe_allow_html=True,
            )
            for p in PAGES:
                is_active = (p == st.session_state.page)
                if st.button(f"{PAGE_ICONS[p]}  {p}", key=f"menu_{p}", width="stretch",
                             type="primary" if is_active else "secondary"):
                    if p == "Needs":
                        st.session_state.needs_category = "All"
                    goto(p)
            st.markdown(
                """
<div style="background:rgba(36,22,64,0.62);border:1px solid rgba(167,139,250,0.28);border-radius:16px;padding:18px;text-align:center;margin-top:12px;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);">
  <div style="font-size:2.2rem;">💗</div>
  <p style="color:#F3E8FF;font-weight:700;margin:8px 0;">Be the reason<br>someone smiles today.</p>
</div>
""",
                unsafe_allow_html=True,
            )
            if st.button("🎁 Donate Now", key="menu_donate_now", type="primary", width="stretch"):
                goto("Donate")

    if st.session_state.notif_open:
        with st.container(border=True):
            st.write("**🔔 Notifications**")
            for act in st.session_state.activity[:5]:
                st.write(f"💜 {act['text']}  —  *{act['when']}*")

    if st.session_state.avatar_open:
        with st.container(border=True):
            st.write(f"**{user['name']}**")
            if user["email"]:
                st.caption(user["email"])
            st.caption(user["role"])
            if st.button("🚪 Log Out", key="avatar_logout", width="stretch"):
                st.session_state.user = None
                st.session_state.page = "Dashboard"
                st.session_state.menu_open = False
                st.session_state.notif_open = False
                st.session_state.avatar_open = False
                st.query_params.clear()
                st.rerun()


def live_search_panel():
    """Live search results under the top bar: as the user types in the
    top search, matching needs appear instantly - no submit button."""
    top_q = st.session_state.get("top_search", "").strip()
    if not top_q or st.session_state.page == "Needs":
        return
    q = top_q.lower()
    matches = [n for n in st.session_state.needs
               if q in n["title"].lower() or q in n["ngo"].lower()
               or q in n["location"].lower() or q in n["category"].lower()]
    with st.container(border=True):
        if not matches:
            st.info(f"No needs match '{top_q}'. Try another word.")
            return
        st.write(f"**🔍 {len(matches)} result(s) for '{top_q}':**")
        for n in matches[:5]:
            c1, c2 = st.columns([4, 1])
            with c1:
                st.write(f"{n['emoji']} **{n['title']}** — {n['ngo']}, {n['location']}")
            with c2:
                if st.button("View", key=f"sr_{n['id']}", width="stretch"):
                    st.session_state.view_need = n["id"]
                    st.session_state.page = "Needs"
                    st.session_state.menu_open = False
                    st.rerun()
        if st.button("See all results →", key="see_all_results", width="stretch"):
            st.session_state.pending_query = top_q
            goto("Needs")


# ---------------------------------------------------------------- dashboard
def section_header(title, view_all_key=None, on_view_all=None):
    """Section title like the web version: bold title left, purple View All right."""
    c1, c2 = st.columns([4, 1])
    with c1:
        st.markdown(
            f"<div class='section-title' style='color:#F3E8FF;font-size:1.25rem;font-weight:800;margin:6px 0 2px 0;'>"
            f"{title}</div>",
            unsafe_allow_html=True,
        )
    with c2:
        if on_view_all is not None:
            if st.button("View All", key=view_all_key, type="tertiary", width="stretch"):
                on_view_all()


def activity_row(act):
    """One activity row like the web version: pastel icon tile, two-line text,
    date on the right."""
    m = re.match(r"You donated (\w+)(?: \((\d+)\))? to (.+)", act["text"])
    if m:
        cat, qty, ngo = m.group(1), m.group(2), m.group(3)
        line1 = f"You donated <b>{cat}</b>" + (f" ({qty})" if qty else "")
        line2 = f"to {ngo}"
    else:
        cat, line1, line2 = "Other", act["text"], ""
    fg, bg, paths = ICONS.get(cat, ICONS["Other"])
    icon = _line_svg(paths, fg, 26)
    st.markdown(
        f"""<div style='display:flex;gap:12px;align-items:center;padding:12px 0;border-bottom:1px solid #3D2361;'>
<div style='width:48px;height:48px;border-radius:12px;background:{bg};display:flex;align-items:center;justify-content:center;flex-shrink:0;'>{icon}</div>
<div style='flex:1;min-width:0;'><div style='color:#F3E8FF;font-weight:600;'>{line1}</div>
<div style='color:#C4B5FD;font-size:0.9rem;'>{line2}</div></div>
<div style='color:#A78BFA;font-size:0.85rem;white-space:nowrap;'>{act['when']}</div></div>""",
        unsafe_allow_html=True,
    )


def ngo_row(ngo):
    """One Top NGO row like the web version: gradient initial tile,
    name + city, star rating and reviews on the right."""
    initials, grad = NGO_TILE.get(ngo["name"], ("?", "linear-gradient(135deg,#7C3AED,#A855F7)"))
    st.markdown(
        f"""<div style='display:flex;gap:12px;align-items:center;padding:12px 0;border-bottom:1px solid #3D2361;'>
<div style='width:48px;height:48px;border-radius:12px;background:{grad};display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800;flex-shrink:0;'>{initials}</div>
<div style='flex:1;min-width:0;'><div style='color:#F3E8FF;font-weight:700;'>{ngo['name']}</div>
<div style='color:#C4B5FD;font-size:0.9rem;'>{ngo['location']}</div></div>
<div style='text-align:right;white-space:nowrap;'><span style='color:#F59E0B;'>★</span> <b style='color:#F59E0B;'>{ngo['rating']}</b> <span style='color:#C4B5FD;font-size:0.85rem;'>({ngo['reviews']})</span></div></div>""",
        unsafe_allow_html=True,
    )


def page_dashboard():
    """Dashboard like the web version (mobile layout): hero, stats,
    Recent Needs, Explore, Quick Donate, Recent Donation Activity,
    Top NGOs and the footer banner, in one column."""
    def _all_needs():
        st.session_state.needs_category = "All"
        goto("Needs")

    def _all_ngos():
        goto("NGOs")

    def _my_donations():
        goto("My Donations")

    def _donate():
        goto("Donate")

    def _explore(cat):
        st.session_state.needs_category = cat
        goto("Needs")

    def _quick(cat):
        st.session_state.donate_category = cat
        goto("Donate")

    hero_banner()
    stat_cards(1248 + len(st.session_state.donations))

    section_header("Recent Needs", "va_needs", _all_needs)
    for need in st.session_state.needs[:3]:
        need_card(need)

    with st.container(border=True):
        section_header("Explore by Category", "va_explore", _all_needs)
        category_tile_grid("explore", _explore, row_sizes=[5, 5])

    with st.container(border=True):
        section_header("Quick Donate", "va_qd", _donate)
        category_tile_grid("qd", _quick, row_sizes=[3, 3, 2])

    section_header("Recent Donation Activity", "va_activity", _my_donations)
    with st.container(border=True):
        for act in st.session_state.activity[:4]:
            activity_row(act)

    section_header("Top NGOs", "va_ngos", _all_ngos)
    with st.container(border=True):
        for ngo in DEFAULT_NGOS[:3]:
            ngo_row(ngo)

    st.markdown(
        f"""<div class="banner">
  <div style="color:#EC4899;margin-bottom:8px;">{_line_svg(STAT_SVGS['heart'], '#EC4899', 36)}</div>
  <h3>Join thousands of kind hearts making a difference.</h3>
  <p>Your support today can create a better tomorrow.</p>
</div>""",
        unsafe_allow_html=True,
    )
    if st.button("Start Donating Now →", type="primary", width="stretch"):
        goto("Donate")


# ---------------------------------------------------------------- donate page
def page_donate():
    st.title("🎁 Donate")
    st.write("Choose a category and a need, then press **Donate** — confirm in the popup "
             "and your donation instantly updates the progress bar, activity and My Donations.")

    cats = ["All"] + list(CATEGORIES.keys())
    current = st.session_state.donate_category
    idx = cats.index(current) if current in cats else 0
    chosen = st.selectbox("Category", cats, index=idx)
    st.session_state.donate_category = chosen

    needs = st.session_state.needs
    if chosen != "All":
        needs = [n for n in needs if n["category"] == chosen]
    if not needs:
        st.warning("Is category me abhi koi need nahi hai.")
        return
    for i in range(0, len(needs), 2):
        cols = st.columns(2)
        for j, need in enumerate(needs[i:i + 2]):
            with cols[j]:
                need_card(need)


# ---------------------------------------------------------------- needs page
def page_needs():
    st.title("🧒 Needs")
    need = get_need(st.session_state.view_need) if st.session_state.view_need else None
    if need:
        if st.button("← Back to all needs"):
            st.session_state.view_need = None
            st.rerun()
        with st.container(border=True):
            img_col, txt_col = st.columns([1, 2.6])
            with img_col:
                show_image(THUMB.get(need["category"]), need["emoji"], need["category"])
            with txt_col:
                st.subheader(f"{need['emoji']} {need['title']}")
                st.write(f"**NGO:** {need['ngo']}  •  **Location:** {need['location']}  •  **Category:** {need['category']}")
                st.write(need["desc"])
                remaining = need["needed"] - need["raised"]
                pct = int(need_progress(need) * 100)
                st.markdown(
                    f"""<div class="bar-row"><span><b>{need['raised']} / {need['needed']}</b> {need['unit']}</span><span>{remaining} still needed</span></div>
<div class="pbar"><div style="width:{pct}%;"></div></div>""",
                    unsafe_allow_html=True,
                )
            c1, c2 = st.columns(2)
            with c1:
                if st.button("💜 Donate Now", key="detail_donate", type="primary",
                             width="stretch", disabled=(remaining <= 0)):
                    donate_dialog(need)
            with c2:
                bookmark_button(need)
        return

    initial_query = st.session_state.pending_query
    st.session_state.pending_query = ""
    if not initial_query:
        # Mirror the top-bar live search on the Needs page: typing there
        # filters this list instantly, and the box shows the same query.
        initial_query = st.session_state.get("top_search", "")
    query = st.text_input("🔍 Search for needs, NGOs, donation drives…",
                          value=initial_query,
                          placeholder="e.g. school bags, FoodCare, Indore")
    cats = ["All"] + list(CATEGORIES.keys())
    current = st.session_state.needs_category
    idx = cats.index(current) if current in cats else 0
    chosen = st.selectbox("Filter by category", cats, index=idx)
    st.session_state.needs_category = chosen

    needs = st.session_state.needs
    if chosen != "All":
        needs = [n for n in needs if n["category"] == chosen]
    if query.strip():
        q = query.strip().lower()
        needs = [n for n in needs
                 if q in n["title"].lower() or q in n["ngo"].lower()
                 or q in n["location"].lower() or q in n["category"].lower()]

    st.write(f"Showing **{len(needs)}** need(s).")
    if not needs:
        st.warning("Kuch nahi mila — try a different search or category.")
        return
    for i in range(0, len(needs), 2):
        cols = st.columns(2)
        for j, nd in enumerate(needs[i:i + 2]):
            with cols[j]:
                need_card(nd)

# ---------------------------------------------------------------- my donations
def page_my_donations():
    st.title("💜 My Donations")
    donations = st.session_state.donations
    if not donations:
        st.info("Abhi tak koi donation nahi ki. Neeche button se needs dekho aur pehli donation karo!")
        if st.button("🧒 Browse Needs", type="primary"):
            st.session_state.needs_category = "All"
            goto("Needs")
        return
    total_items = sum(d["qty"] for d in donations)
    total_amount = sum(d["amount"] for d in donations)
    c1, c2, c3 = st.columns(3)
    c1.metric("Donations", len(donations))
    c2.metric("Items donated", total_items)
    c3.metric("Total amount", f"₹{total_amount:,}")
    for d in donations:
        with st.container(border=True):
            st.write(f"**{d['need']}**  •  {d['ngo']}")
            st.write(f"{d['qty']} {d['unit']}  •  ₹{d['amount']}  •  {d['when']}  •  ✅ {d['status']}")


# ---------------------------------------------------------------- my bookmarks
def page_bookmarks():
    st.title("🔖 My Bookmarks")
    saved = [n for n in st.session_state.needs if n["id"] in st.session_state.bookmarks]
    if not saved:
        st.info("Koi bookmark nahi hai. Needs page pe 🔖 Bookmark dabao, yahan save ho jayega.")
        if st.button("🧒 Browse Needs", type="primary"):
            st.session_state.needs_category = "All"
            goto("Needs")
        return
    st.write(f"**{len(saved)}** saved need(s).")
    for need in saved:
        need_card(need)


# ---------------------------------------------------------------- NGOs
def page_ngos():
    st.title("🏫 NGOs")
    ngo = None
    if st.session_state.view_ngo:
        ngo = next((g for g in DEFAULT_NGOS if g["name"] == st.session_state.view_ngo), None)
    if ngo:
        if st.button("← Back to all NGOs"):
            st.session_state.view_ngo = None
            st.rerun()
        with st.container(border=True):
            st.subheader(f"{ngo['emoji']} {ngo['name']}")
            st.write(f"📍 {ngo['location']}  •  ⭐ {ngo['rating']} ({ngo['reviews']} reviews)")
            st.write(f"**Focus:** {ngo['focus']}")
            st.write(ngo["desc"])
            c1, c2 = st.columns(2)
            c1.metric("Children helped", f"{ngo['children']:,}")
            c2.metric("Drives completed", ngo["drives"])
            st.subheader("Needs from this NGO")
            their_needs = [n for n in st.session_state.needs if n["ngo"] == ngo["name"]]
            for nd in their_needs:
                need_card(nd)
            if st.button("🎁 Donate to this NGO", type="primary", width="stretch"):
                st.session_state.donate_category = "All"
                goto("Donate")
        return

    for ngo in DEFAULT_NGOS:
        with st.container(border=True):
            st.subheader(f"{ngo['emoji']} {ngo['name']}")
            st.caption(f"📍 {ngo['location']}  •  ⭐ {ngo['rating']} ({ngo['reviews']} reviews)")
            st.write(f"**Focus:** {ngo['focus']}  •  👧 {ngo['children']:,} children  •  ✅ {ngo['drives']} drives")
            if st.button("👁️ View Profile", key=f"ngo_{ngo['name']}", width="stretch"):
                st.session_state.view_ngo = ngo["name"]
                st.rerun()


# ---------------------------------------------------------------- volunteer
def page_volunteer():
    st.title("🙌 Volunteer")
    st.write("Apna time do — bachon ko padhao, events me help karo, ya donation drives organise karo.")
    with st.form("volunteer_form"):
        name = st.text_input("Full name", value=st.session_state.user["name"] if st.session_state.user else "")
        email = st.text_input("Email", value=st.session_state.user["email"] if st.session_state.user else "")
        phone = st.text_input("Phone", placeholder="98765 43210")
        area = st.selectbox("I want to help with", ["Teaching", "Food Distribution", "Event Organisation", "Fundraising", "Medical Camps", "Other"])
        days = st.multiselect("Available days", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
        submitted = st.form_submit_button("🙌 Join as Volunteer", type="primary", width="stretch")
        if submitted:
            if not name or not email:
                st.error("Name aur email bharo.")
            else:
                st.session_state.volunteers.insert(0, {
                    "name": name, "email": email, "area": area,
                    "days": ", ".join(days) if days else "Flexible",
                })
                st.success(f"Thank you, {name}! 🙌 You are registered as a volunteer for **{area}**. NGO team jald contact karegi.")
    if st.session_state.volunteers:
        st.subheader("Recently joined volunteers (this session)")
        for v in st.session_state.volunteers:
            st.write(f"🙌 **{v['name']}** — {v['area']}  •  {v['days']}")


# ---------------------------------------------------------------- impact
def page_impact():
    st.title("📈 Impact")
    st.write("HopeHub ki wajah se ab tak kya badla — numbers aur real stories.")
    stat_cards(1248 + len(st.session_state.donations))

    st.subheader("Monthly donations (last 7 months)")
    st.bar_chart(MONTHLY_DONATIONS)

    st.subheader("💬 Stories of change")
    with st.expander("📚 Riya can go to school now"):
        st.write("Riya (9, Bhopal) ke paas school bag aur books nahi the. ABC Foundation "
                 "ke through donors ne uska poora kit sponsor kiya — aaj wo roz school jaati hai.")
    with st.expander("🍲 A hot meal every day"):
        st.write("FoodCare India ke meal drive se Indore ke 50 bachon ko roz garam khana "
                 "milta hai. Attendance 40% badhi hai.")
    with st.expander("🧥 Warm winters in Jabalpur"):
        st.write("Care & Share ke winter drive me 200+ uniforms aur sweaters baante gaye — "
                 "is saal kisi bachche ko thand me school miss nahi karna pada.")


# ---------------------------------------------------------------- about
def page_about():
    st.title("ℹ️ About Us")
    st.write("**HopeHub** ek donation aur child welfare platform hai — donors, NGOs aur "
             "volunteers ko ek jagah jodta hai, taaki har bachche tak madad pahunche.")
    st.subheader("🎯 Our Mission")
    st.write("No child should miss school, food or healthcare because of poverty. "
             "Hum donation ko transparent aur trackable banate hain.")
    st.subheader("👥 Team — Minor Project-1")
    st.table({
        "Name": ["Aman Pandey", "Avni Pal"],
        "Enrollment No.": ["0820CS241003", "0820CS241010"],
        "Role": ["Developer (Frontend & Logic)", "Developer (Design & Documentation)"],
    })
    st.write("**College:** Lakshmi Narain College of Technology (LNCT), Indore  •  "
             "**Course:** B.Tech CSE, V Semester  •  **Academic Year:** 2026–27")
    st.subheader("🛠️ Tech Stack")
    st.write("Python + Streamlit (this app)  •  HTML / CSS / JavaScript (web version)  •  "
             "React, Node.js, Express, MongoDB (planned full stack)")
    st.subheader("⚠️ Demo limitations")
    st.write("- No real payment gateway — donations are demo only.\n"
             "- No database yet — accounts, donations and bookmarks live only in the "
             "browser session and reset on refresh.\n"
             "- NGO and need data is sample data for the college demo.")


# ---------------------------------------------------------------- contact
def page_contact():
    st.title("📞 Contact Us")
    st.write("**Email:** support@hopehub.in  •  **Phone:** +91 98765 43210  •  "
             "**Address:** LNCT Campus, Indore, Madhya Pradesh")
    with st.form("contact_form"):
        name = st.text_input("Your name", value=st.session_state.user["name"] if st.session_state.user else "")
        email = st.text_input("Your email", value=st.session_state.user["email"] if st.session_state.user else "")
        message = st.text_area("Message", placeholder="Apna sawal ya suggestion likho…")
        submitted = st.form_submit_button("📩 Send Message", type="primary", width="stretch")
        if submitted:
            if not name or not email or not message:
                st.error("Saare fields bharo.")
            else:
                st.session_state.messages.insert(0, {"name": name, "message": message})
                st.success("Message sent! ✅ Humari team jald reply karegi.")
    if st.session_state.messages:
        st.subheader("Your messages (this session)")
        for m in st.session_state.messages:
            st.write(f"💬 **{m['name']}:** {m['message']}")


# ---------------------------------------------------------------- main router
def main():
    # Remember-me: the login is kept in the URL (?u=email), so a refresh or a
    # redeploy (which wipes the server session) does not log the user out.
    if st.session_state.user is None:
        saved = st.query_params.get("u")
        if saved:
            acc = st.session_state.accounts.get(saved.lower())
            if acc:
                st.session_state.user = {"name": acc["name"], "email": saved.lower(), "role": acc["role"]}
    if st.session_state.user is None:
        auth_page()
        return

    sidebar()
    top_bar()
    live_search_panel()

    if st.session_state.get("flash"):
        st.success(st.session_state.flash)
        st.session_state.flash = None

    page = st.session_state.page
    if page == "Dashboard":
        page_dashboard()
    elif page == "Donate":
        page_donate()
    elif page == "Needs":
        page_needs()
    elif page == "My Donations":
        page_my_donations()
    elif page == "My Bookmarks":
        page_bookmarks()
    elif page == "NGOs":
        page_ngos()
    elif page == "Volunteer":
        page_volunteer()
    elif page == "Impact":
        page_impact()
    elif page == "About Us":
        page_about()
    elif page == "Contact Us":
        page_contact()


main()
