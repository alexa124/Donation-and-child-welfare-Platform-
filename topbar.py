"""Top bar (hamburger + search + bell + avatar) in its own file, totally
separate from app.py.

Why separate, and why the buttons used to work only sometimes: the search
box used to reload the WHOLE page on every letter (on_change -> st.rerun),
and a tap on ☰ / 🔔 / AP landing mid-reload got lost. Now the search has
no full-page reload: typing only reruns this top-bar fragment (fast), so
the live results update and a button tap is never eaten. The only full
reload on search is when you are ON the Needs page, so its list still
filters live as you type. Navigation buttons still do a full rerun
(via goto), so pages change correctly.
"""

import streamlit as st


def _search_changed():
    """Search text changed: only reload the whole page when on the Needs
    page (so its list filters live). On every other page the fragment
    rerun alone updates the live results panel below."""
    if st.session_state.get("page") == "Needs":
        st.rerun()


@st.fragment
def render_topbar(goto, pages, page_icons):
    """Top bar + its panels + live search results. Runs as a fragment so
    a tap only reruns this part, not the whole dashboard."""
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
            for p in pages:
                is_active = (p == st.session_state.page)
                if st.button(f"{page_icons[p]}  {p}", key=f"menu_{p}", width="stretch",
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

    _live_search_panel(goto)


def _live_search_panel(goto):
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
