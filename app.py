"""HopeHub - Donation & Child Welfare Platform (Streamlit version)
Minor Project-1 | B.Tech CSE, LNCT Indore | Aman Pandey & Avni Pal

Run locally:  streamlit run app.py
Deploy free:  push this folder to GitHub -> share.streamlit.io -> deploy (main file: app.py)
"""
import base64
import copy
import os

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
    /* Hamburger menu button (top-left): native sidebar toggle, shown as 3 lines */
    [data-testid="collapsedControl"] {display: flex !important; visibility: visible !important; color: #A78BFA !important;}
    [data-testid="collapsedControl"] svg {display: none;}
    [data-testid="collapsedControl"]::before {content: "☰"; font-size: 1.5rem; line-height: 1; color: #A78BFA;}
    /* Raised 3D buttons - soft shadow, gradient, lift on hover, press on click */
    .stButton > button, [data-testid="stBaseButton-secondary"], [data-testid="stBaseButton-primary"] {
      border-radius: 12px !important;
      box-shadow: 0 4px 10px rgba(0,0,0,0.35), inset 0 1px 0 rgba(255,255,255,0.18) !important;
      border: 1px solid rgba(255,255,255,0.10) !important;
      transition: transform 0.08s ease, box-shadow 0.08s ease !important;
    }
    .stButton > button:hover, [data-testid="stBaseButton-secondary"]:hover, [data-testid="stBaseButton-primary"]:hover {
      transform: translateY(-1px);
      box-shadow: 0 7px 16px rgba(0,0,0,0.45), inset 0 1px 0 rgba(255,255,255,0.22) !important;
    }
    .stButton > button:active, [data-testid="stBaseButton-secondary"]:active, [data-testid="stBaseButton-primary"]:active {
      transform: translateY(1px);
      box-shadow: 0 2px 6px rgba(0,0,0,0.35) !important;
    }
    [data-testid="stBaseButton-primary"] {
      background: linear-gradient(135deg,#7C3AED,#A855F7 60%,#C084FC) !important;
      color: white !important;
      box-shadow: 0 6px 16px rgba(124,58,237,0.5), inset 0 1px 0 rgba(255,255,255,0.3) !important;
    }
    .block-container {padding-top: 1rem; padding-bottom: 2rem;}
    .hero-card {background:#241640;border:1px solid #3D2361;border-radius:16px;overflow:hidden;margin-bottom:10px;}
    .hero-card img {width:100%;height:230px;object-fit:cover;display:block;}
    .hero-body {padding:24px 24px 26px 24px;}
    .hero-body h1 {color:#F3E8FF !important;margin:0;font-size:2rem;line-height:1.15;}
    .hero-body h1 span {color:#A78BFA !important;}
    .hero-body p {color:#C4B5FD !important;margin:10px 0 0 0;font-size:1.05rem;}
    .stat-grid {display:flex;flex-wrap:wrap;gap:12px;margin:14px 0 6px 0;}
    .stat-card {flex:1 1 40%;background:#241640;border:1px solid #3D2361;border-radius:16px;padding:16px;display:flex;align-items:center;gap:14px;}
    .stat-icon {width:52px;height:52px;border-radius:14px;background:#F3E8FF;display:flex;align-items:center;justify-content:center;font-size:1.6rem;flex-shrink:0;}
    .stat-num {font-size:1.4rem;font-weight:800;color:#F3E8FF;line-height:1.1;}
    .stat-label {color:#C4B5FD;font-size:0.85rem;margin-top:2px;}
    .emoji-tile {background:linear-gradient(135deg,#2A1745,#3D2361);border-radius:12px;height:110px;display:flex;align-items:center;justify-content:center;font-size:3rem;}
    .pill {display:inline-block;padding:3px 12px;border-radius:999px;font-size:0.8rem;font-weight:600;margin:2px 0 8px 0;}
    .pbar {height:8px;background:#3D2361;border-radius:999px;overflow:hidden;margin:4px 0 6px 0;}
    .pbar > div {height:100%;background:linear-gradient(90deg,#A855F7,#EC4899);border-radius:999px;}
    .bar-row {display:flex;justify-content:space-between;color:#C4B5FD;font-size:0.85rem;}
    .bar-row b {color:#F3E8FF;}
    .banner {background:#241640;border:1px solid #3D2361;padding:18px 24px;border-radius:14px;margin-top:20px;text-align:center;}
    .banner h3 {margin:0 0 4px 0;color:#F3E8FF;}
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


def category_icon_tile(category, height=110):
    """Pastel tile with the category's line icon - same look as the web version."""
    fg, bg, paths = ICONS.get(category, ICONS["Other"])
    return (f"<div style='background:{bg};border-radius:12px;height:{height}px;"
            f"display:flex;align-items:center;justify-content:center;'>"
            f"<svg width='48' height='48' viewBox='0 0 24 24' fill='none' stroke='{fg}' "
            f"stroke-width='2' stroke-linecap='round' stroke-linejoin='round'>{paths}</svg></div>")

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
            {"text": "You donated Books to ABC Foundation", "when": "2 days ago"},
            {"text": "You donated Food to FoodCare India", "when": "5 days ago"},
            {"text": "You donated Stationery to Bright Future NGO", "when": "1 week ago"},
            {"text": "You donated Clothes to Care & Share", "when": "2 weeks ago"},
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


def hero_banner():
    """Hero card like the original dashboard: photo on top, dark card
    below with the headline and subtitle."""
    img_uri = None
    hero_path = os.path.join(ASSETS_DIR, "hero-girl.jpg")
    if os.path.exists(hero_path):
        try:
            with open(hero_path, "rb") as f:
                img_uri = "data:image/png;base64," + base64.b64encode(f.read()).decode()
        except Exception:
            img_uri = None
    if img_uri:
        top = f"<img src='{img_uri}' alt='School supplies'>"
    else:
        top = "<div class='emoji-tile' style='height:230px;border-radius:0;'>💜</div>"
    st.markdown(
        f"""
<div class="hero-card">{top}
  <div class="hero-body">
    <h1>Small Act,<br><span>Big Impact.</span></h1>
    <p>Your little contribution can bring a big change in a child's life.</p>
  </div>
</div>
""",
        unsafe_allow_html=True,
    )
    if st.button("Explore Needs →", type="primary", width="stretch"):
        st.session_state.needs_category = "All"
        goto("Needs")


def stat_cards(total_donations):
    """2x2 dark stat cards with icon tiles."""
    st.markdown(
        f"""
<div class="stat-grid">
  <div class="stat-card"><div class="stat-icon">👥</div><div><div class="stat-num">{total_donations:,}</div><div class="stat-label">Total Donations</div></div></div>
  <div class="stat-card"><div class="stat-icon">💜</div><div><div class="stat-num">320</div><div class="stat-label">Happy Donors</div></div></div>
  <div class="stat-card"><div class="stat-icon">✅</div><div><div class="stat-num">560</div><div class="stat-label">Completed Drives</div></div></div>
  <div class="stat-card"><div class="stat-icon">🧒</div><div><div class="stat-num">4,250</div><div class="stat-label">Children Impacted</div></div></div>
</div>
""",
        unsafe_allow_html=True,
    )


def category_tile_grid(prefix, on_pick):
    """Grid of category buttons. on_pick(cat) runs when one is tapped."""
    cat_names = list(CATEGORIES.keys())
    for row in range(0, len(cat_names), 4):
        cols = st.columns(4)
        for i, cat in enumerate(cat_names[row:row + 4]):
            with cols[i]:
                if st.button(f"{CATEGORIES[cat]}  {cat}", key=f"{prefix}_{cat}", width="stretch"):
                    on_pick(cat)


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
    """One need card: thumbnail, title, NGO, category pill, gradient
    progress bar and working Donate / Details / Bookmark buttons."""
    with st.container(border=True):
        img_col, txt_col = st.columns([1, 2.6])
        with img_col:
            thumb = THUMB.get(need["category"])
            show_image(thumb, need["emoji"], need["category"])
        with txt_col:
            st.subheader(f"{need['emoji']} {need['title']}")
            st.caption(f"{need['ngo']}  •  {need['location']}")
            bg, fg = PILL.get(need["category"], ("#E5E7EB", "#374151"))
            st.markdown(
                f"<span class='pill' style='background:{bg};color:{fg};'>{need['category']}</span>",
                unsafe_allow_html=True,
            )
            remaining = need["needed"] - need["raised"]
            pct = int(need_progress(need) * 100)
            st.markdown(
                f"""<div class="bar-row"><span><b>{need['raised']} / {need['needed']}</b> {need['unit']}</span><span>{remaining} still needed</span></div>
<div class="pbar"><div style="width:{pct}%;"></div></div>""",
                unsafe_allow_html=True,
            )
        c1, c2, c3 = st.columns(3)
        with c1:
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
            "text": f"You donated {need['category']} to {need['ngo']}",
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
<div style="background:#241640;border:1px solid #3D2361;border-radius:16px;padding:18px;text-align:center;margin-top:12px;">
  <div style="font-size:2.2rem;">💗</div>
  <p style="color:#F3E8FF;font-weight:700;margin:8px 0;">Be the reason<br>someone smiles today.</p>
</div>
""",
            unsafe_allow_html=True,
        )
        if st.button("🎁 Donate Now", key="sidebar_donate", type="primary", width="stretch"):
            goto("Donate")


# ---------------------------------------------------------------- top bar
def top_bar():
    """Top bar like the web version on every page: hamburger menu + search
    + bell + avatar. All three controls are real buttons that toggle a
    panel below the top bar (no popovers: popovers did not open reliably
    on the user's phone). Only one panel is open at a time."""
    ham_col, search_col, bell_col, avatar_col = st.columns([1, 6, 1, 1])
    with ham_col:
        ham_label = "✕ Close" if st.session_state.menu_open else "☰ Menu"
        if st.button(ham_label, key="hamburger", width="stretch"):
            st.session_state.menu_open = not st.session_state.menu_open
            st.session_state.notif_open = False
            st.session_state.avatar_open = False
            st.rerun()
    with search_col:
        st.text_input("🔍 Search for needs, NGOs, donation drives…",
                      placeholder="Search for needs, NGOs…",
                      label_visibility="collapsed",
                      key="top_search")
    with bell_col:
        if st.button("🔔", key="bell_btn", width="stretch"):
            st.session_state.notif_open = not st.session_state.notif_open
            st.session_state.menu_open = False
            st.session_state.avatar_open = False
            st.rerun()
    with avatar_col:
        user = st.session_state.user or {"name": "Guest", "email": "", "role": ""}
        initials = "".join(w[0] for w in user["name"].split()[:2]).upper() or "?"
        if st.button(initials, key="avatar_btn", width="stretch"):
            st.session_state.avatar_open = not st.session_state.avatar_open
            st.session_state.menu_open = False
            st.session_state.notif_open = False
            st.rerun()

    if st.session_state.menu_open:
        with st.container(border=True):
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
<div style="background:#241640;border:1px solid #3D2361;border-radius:16px;padding:18px;text-align:center;margin-top:12px;">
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
def page_dashboard():
    hero_banner()
    stat_cards(1248 + len(st.session_state.donations))

    st.subheader("🧒 Recent Needs")
    for need in st.session_state.needs[:3]:
        need_card(need)
    if st.button("View All Needs →", width="stretch"):
        st.session_state.needs_category = "All"
        goto("Needs")

    st.subheader("🧭 Explore by Category")
    def _explore(cat):
        st.session_state.needs_category = cat
        goto("Needs")
    category_tile_grid("explore", _explore)

    st.subheader("⚡ Quick Donate")
    st.caption("Pick a category — you will jump to the Donate page with that category selected.")
    def _quick(cat):
        st.session_state.donate_category = cat
        goto("Donate")
    category_tile_grid("qd", _quick)

    left, right = st.columns(2)
    with left:
        st.subheader("🕒 Recent Donation Activity")
        for act in st.session_state.activity[:5]:
            st.write(f"💜 {act['text']}  —  *{act['when']}*")
    with right:
        st.subheader("🏆 Top NGOs")
        for ngo in sorted(DEFAULT_NGOS, key=lambda x: x["rating"], reverse=True)[:3]:
            st.write(f"{ngo['emoji']} **{ngo['name']}** — {ngo['location']}  •  ⭐ {ngo['rating']} ({ngo['reviews']})")

    st.markdown(
        """
<div class="banner">
  <h3>💜 Join thousands of kind hearts making a difference.</h3>
  <p>Your support today can create a better tomorrow.</p>
</div>
""",
        unsafe_allow_html=True,
    )
    if st.button("🎁 Start Donating Now", type="primary", width="stretch"):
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
