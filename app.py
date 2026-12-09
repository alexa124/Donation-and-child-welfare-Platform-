import streamlit as st
import sqlite3
import hashlib
import secrets
from datetime import datetime, date
from pathlib import Path
import pandas as pd

st.set_page_config(page_title="HopeHub | Give Hope", page_icon="💚", layout="wide", initial_sidebar_state="expanded")

DB_PATH = Path(__file__).with_name("hopehub.db")

def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_conn() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL, email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL, role TEXT NOT NULL DEFAULT 'Donor',
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS donations(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER, donor_name TEXT NOT NULL, category TEXT NOT NULL,
            description TEXT NOT NULL, quantity TEXT NOT NULL,
            city TEXT NOT NULL, fulfillment TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Pending', created_at TEXT NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        );
        CREATE TABLE IF NOT EXISTS volunteers(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER, name TEXT NOT NULL, email TEXT NOT NULL,
            phone TEXT NOT NULL, city TEXT NOT NULL, interest TEXT NOT NULL,
            availability TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'New',
            created_at TEXT NOT NULL
        );
        """)
        count = con.execute("SELECT COUNT(*) FROM donations").fetchone()[0]
        if count == 0:
            samples = [
                ("Aarav Sharma","Books & Stationery","School notebooks and pencils for children","50 notebooks","Indore","Drop-off","Approved", "2026-12-02 10:30"),
                ("Priya Verma","Food","Packed dry ration kits","10 kits","Bhopal","Pickup required","Pending", "2026-12-04 14:15"),
                ("Rohan Gupta","Clothes","Winter jackets for children","12 jackets","Indore","Drop-off","Delivered", "2026-12-05 09:00"),
            ]
            con.executemany("""INSERT INTO donations
                (donor_name,category,description,quantity,city,fulfillment,status,created_at)
                VALUES(?,?,?,?,?,?,?,?)""", samples)

def hash_password(password, salt=None):
    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 150000).hex()
    return f"{salt}${digest}"

def verify_password(password, stored):
    try:
        salt, digest = stored.split("$", 1)
        return secrets.compare_digest(hash_password(password, salt).split("$",1)[1], digest)
    except Exception:
        return False

def query_df(sql, params=()):
    with get_conn() as con:
        return pd.read_sql_query(sql, con, params=params)

def execute(sql, params=()):
    with get_conn() as con:
        cur = con.execute(sql, params)
        con.commit()
        return cur.lastrowid

def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .stApp { background: #f6f9f6; }
    [data-testid="stSidebar"] { background: #102f27; }
    [data-testid="stSidebar"] * { color: #edf7ef !important; }
    .hero { background: linear-gradient(115deg,#103d30,#1e7053); padding: 2.2rem 2.4rem; border-radius: 22px; color: white; margin: .3rem 0 1.4rem 0; }
    .hero h1 { font-family: Manrope,sans-serif; font-size: 2.55rem; margin: 0 0 .4rem 0; color: white; }
    .hero p { color: #dcefe4; font-size: 1.05rem; margin: 0; }
    .eyebrow { color:#bce5c9; font-weight:700; letter-spacing:2px; font-size:.72rem; text-transform:uppercase; }
    .metric-card { background:white; border:1px solid #e3ece5; border-radius:16px; padding:18px 20px; box-shadow:0 4px 18px rgba(20,60,40,.04); }
    .metric-label { color:#64756b; font-size:.85rem; }
    .metric-value { color:#153f31; font-family:Manrope,sans-serif; font-size:1.8rem; font-weight:800; }
    .section-title { font-family:Manrope,sans-serif; color:#153f31; font-weight:800; font-size:1.45rem; margin:1rem 0 .2rem 0; }
    .small-muted { color:#6c7d72; font-size:.9rem; }
    div.stButton > button { background:#176b4f; color:white; border:0; border-radius:10px; padding:.55rem 1rem; font-weight:700; }
    div.stButton > button:hover { background:#10543d; color:white; border:0; }
    .stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] { border-radius:10px; }
    </style>
    """, unsafe_allow_html=True)

def hero(kicker, title, subtitle):
    st.markdown(f'<div class="hero"><div class="eyebrow">{kicker}</div><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)

def metric(label, value, note=""):
    st.markdown(f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{value}</div><div class="small-muted">{note}</div></div>', unsafe_allow_html=True)

def current_user():
    return st.session_state.get("user")

def logout():
    st.session_state.pop("user", None)
    st.rerun()

init_db()
inject_css()

with st.sidebar:
    st.markdown("## 💚 HopeHub")
    st.caption("Small acts. Brighter futures.")
    st.divider()
    user = current_user()
    if user:
        st.markdown(f"**{user['name']}**")
        st.caption(user["role"])
        pages = ["Home", "Explore Donations", "Donate", "Volunteer", "My Activity"]
        if user["role"] == "Admin":
            pages.append("Admin Dashboard")
        page = st.radio("NAVIGATION", pages, label_visibility="collapsed")
        st.divider()
        if st.button("Log out", use_container_width=True):
            logout()
    else:
        page = st.radio("NAVIGATION", ["Home", "Explore Donations", "Sign in / Register"], label_visibility="collapsed")
        st.divider()
        st.caption("A community-powered platform for meaningful giving.")

if st.session_state.get("page_override"):
    page = st.session_state.pop("page_override")

if page == "Home":
    hero("A COMMUNITY THAT CARES", "Give a little. Change a lot.", "Connect what you can give with children and communities that need it most.")
    c1,c2,c3 = st.columns(3)
    total = query_df("SELECT COUNT(*) n FROM donations")["n"][0]
    delivered = query_df("SELECT COUNT(*) n FROM donations WHERE status='Delivered'")["n"][0]
    volunteers = query_df("SELECT COUNT(*) n FROM volunteers")["n"][0]
    with c1: metric("DONATIONS POSTED", f"{total:,}", "Community contributions")
    with c2: metric("SUCCESSFULLY DELIVERED", f"{delivered:,}", "Marked as delivered")
    with c3: metric("VOLUNTEERS REGISTERED", f"{volunteers:,}", "People ready to help")
    st.markdown('<div class="section-title">Make an impact your way</div><div class="small-muted">Choose a simple action to get started.</div>', unsafe_allow_html=True)
    a,b,c = st.columns(3)
    with a:
        st.markdown("### 📚 Donate essentials")
        st.write("Share books, stationery, clothes, food and other useful items.")
        if st.button("Post a donation", key="home_donate"): st.session_state["page_override"]="Donate"; st.rerun()
    with b:
        st.markdown("### 🤝 Give your time")
        st.write("Support collection drives, sorting, delivery and community events.")
        if st.button("Become a volunteer", key="home_vol"): st.session_state["page_override"]="Volunteer"; st.rerun()
    with c:
        st.markdown("### 🔎 Find a contribution")
        st.write("Explore available community donations and their current status.")
        if st.button("Explore donations", key="home_explore"): st.session_state["page_override"]="Explore Donations"; st.rerun()
    st.markdown("---")
    st.markdown('<div class="section-title">Our promise</div>', unsafe_allow_html=True)
    st.write("HopeHub is designed to make giving more organized and transparent. Every listing has a category, location, fulfillment preference and status so that contributions can be coordinated clearly.")
    st.info("Demo note: This is a student-project prototype. Listings are community-submitted and are not independently verified. Do not enter payment-card, bank or other sensitive information.")

elif page == "Explore Donations":
    hero("COMMUNITY EXCHANGE", "Explore donations", "Discover contributions shared by people in the community.")
    df = query_df("SELECT category, city, status, description, quantity, fulfillment, donor_name, created_at FROM donations ORDER BY id DESC")
    f1,f2 = st.columns(2)
    categories = ["All"] + sorted(df["category"].dropna().unique().tolist()) if not df.empty else ["All"]
    cities = ["All"] + sorted(df["city"].dropna().unique().tolist()) if not df.empty else ["All"]
    with f1: cat = st.selectbox("Filter by category", categories)
    with f2: city = st.selectbox("Filter by city", cities)
    if cat != "All": df = df[df.category == cat]
    if city != "All": df = df[df.city == city]
    if df.empty:
        st.info("No donations match these filters yet.")
    else:
        for _, r in df.iterrows():
            with st.container(border=True):
                left,right = st.columns([4,1])
                with left:
                    st.markdown(f"**{r['category']} · {r['city']}**")
                    st.write(r["description"])
                    st.caption(f"Quantity: {r['quantity']}  |  Fulfillment: {r['fulfillment']}  |  Shared by: {r['donor_name']}")
                with right:
                    st.markdown(f"**{r['status']}**")
                    st.caption(str(r["created_at"])[:10])

elif page == "Sign in / Register":
    hero("WELCOME TO HOPEHUB", "Your kindness belongs here.", "Create an account to post donations, volunteer and track your activity.")
    tab1,tab2 = st.tabs(["Sign in","Create account"])
    with tab1:
        with st.form("login_form"):
            email = st.text_input("Email address")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Sign in", use_container_width=True)
        if submitted:
            rows = query_df("SELECT * FROM users WHERE email=?", (email.strip().lower(),))
            if not rows.empty and verify_password(password, rows.iloc[0]["password_hash"]):
                row = rows.iloc[0]
                st.session_state["user"] = {"id":int(row["id"]),"name":row["name"],"email":row["email"],"role":row["role"]}
                st.success("Signed in successfully.")
                st.rerun()
            else:
                st.error("Invalid email or password.")
    with tab2:
        with st.form("register_form"):
            name = st.text_input("Full name")
            email2 = st.text_input("Email address", key="reg_email")
            p1 = st.text_input("Create password", type="password", key="reg_p1")
            p2 = st.text_input("Confirm password", type="password", key="reg_p2")
            role = st.selectbox("I want to join as", ["Donor","Volunteer"])
            reg = st.form_submit_button("Create account", use_container_width=True)
        if reg:
            if not name.strip() or not email2.strip() or len(p1) < 8:
                st.error("Enter your name and email, and use a password with at least 8 characters.")
            elif p1 != p2:
                st.error("Passwords do not match.")
            else:
                try:
                    execute("INSERT INTO users(name,email,password_hash,role,created_at) VALUES(?,?,?,?,?)",
                            (name.strip(),email2.strip().lower(),hash_password(p1),role,datetime.now().isoformat(timespec="minutes")))
                    st.success("Account created. Please sign in.")
                except sqlite3.IntegrityError:
                    st.error("An account with this email already exists.")

elif page == "Donate":
    hero("MAKE A CONTRIBUTION", "Post a donation", "Tell the community what you can share. Keep details clear so coordination is easier.")
    user = current_user()
    if not user:
        st.warning("Please sign in or create an account to post a donation.")
    else:
        with st.form("donation_form"):
            category = st.selectbox("Donation category", ["Food","Books & Stationery","Clothes","Toys","Healthcare essentials","Education support","Other"])
            description = st.text_area("What are you donating?", placeholder="Describe the items, condition and any useful details.")
            quantity = st.text_input("Quantity", placeholder="e.g. 20 notebooks / 5 food kits")
            city = st.text_input("City", placeholder="e.g. Indore")
            fulfillment = st.selectbox("How can it be handed over?", ["Drop-off","Pickup required","Direct delivery"])
            agree = st.checkbox("I confirm that the items are safe, lawful and suitable to donate.")
            submit = st.form_submit_button("Publish donation", use_container_width=True)
        if submit:
            if not all([description.strip(),quantity.strip(),city.strip()]) or not agree:
                st.error("Complete all fields and confirm the donation declaration.")
            else:
                execute("""INSERT INTO donations(user_id,donor_name,category,description,quantity,city,fulfillment,status,created_at)
                           VALUES(?,?,?,?,?,?,?,?,?)""",
                        (user["id"],user["name"],category,description.strip(),quantity.strip(),city.strip(),fulfillment,"Pending",datetime.now().isoformat(timespec="minutes")))
                st.success("Your donation has been posted.")
                st.balloons()

elif page == "Volunteer":
    hero("BE THE DIFFERENCE", "Volunteer with HopeHub", "Offer your time and skills to help contributions reach the right people.")
    user = current_user()
    if not user:
        st.warning("Please sign in or create an account to register as a volunteer.")
    else:
        with st.form("volunteer_form"):
            name = st.text_input("Full name", value=user["name"])
            email = st.text_input("Email", value=user["email"])
            phone = st.text_input("Phone number")
            city = st.text_input("City")
            interest = st.selectbox("How would you like to help?", ["Donation pickup & delivery","Sorting and packaging","Teaching and mentoring","Community outreach","Event support","Any suitable activity"])
            availability = st.selectbox("Availability", ["Weekdays","Weekends","Both weekdays and weekends","Flexible"])
            submit = st.form_submit_button("Register as volunteer", use_container_width=True)
        if submit:
            if not all([name.strip(),email.strip(),phone.strip(),city.strip()]):
                st.error("Please complete all fields.")
            else:
                execute("""INSERT INTO volunteers(user_id,name,email,phone,city,interest,availability,status,created_at)
                           VALUES(?,?,?,?,?,?,?,?,?)""",
                        (user["id"],name.strip(),email.strip(),phone.strip(),city.strip(),interest,availability,"New",datetime.now().isoformat(timespec="minutes")))
                st.success("Thanks for stepping forward. Your volunteer registration is saved.")

elif page == "My Activity":
    hero("YOUR HOPEHUB", "My activity", "Keep track of the contributions and volunteer registrations linked to your account.")
    user = current_user()
    if not user:
        st.warning("Please sign in to view your activity.")
    else:
        donations = query_df("SELECT category,description,quantity,city,status,created_at FROM donations WHERE user_id=? ORDER BY id DESC",(user["id"],))
        volunteers = query_df("SELECT interest,city,availability,status,created_at FROM volunteers WHERE user_id=? ORDER BY id DESC",(user["id"],))
        st.markdown("### My donations")
        if donations.empty: st.caption("You have not posted any donations yet.")
        else: st.dataframe(donations, use_container_width=True, hide_index=True)
        st.markdown("### My volunteer registrations")
        if volunteers.empty: st.caption("You have not registered for a volunteer activity yet.")
        else: st.dataframe(volunteers, use_container_width=True, hide_index=True)

elif page == "Admin Dashboard":
    hero("PLATFORM OVERVIEW", "Admin dashboard", "Review donation listings and volunteer registrations.")
    user = current_user()
    if not user or user["role"] != "Admin":
        st.error("Admin access only.")
    else:
        donations = query_df("SELECT * FROM donations ORDER BY id DESC")
        volunteers = query_df("SELECT * FROM volunteers ORDER BY id DESC")
        x,y,z = st.columns(3)
        with x: metric("TOTAL DONATIONS",len(donations))
        with y: metric("PENDING",int((donations.status=="Pending").sum()) if not donations.empty else 0)
        with z: metric("VOLUNTEERS",len(volunteers))
        st.markdown("### Donation moderation")
        if not donations.empty:
            selected = st.selectbox("Select donation ID", donations["id"].tolist())
            status = st.selectbox("Update status", ["Pending","Approved","Matched","Delivered","Rejected"])
            if st.button("Save donation status"):
                execute("UPDATE donations SET status=? WHERE id=?",(status,int(selected)))
                st.success("Donation status updated.")
                st.rerun()
            st.dataframe(donations[["id","donor_name","category","city","status","created_at"]],use_container_width=True,hide_index=True)
        st.markdown("### Volunteer registrations")
        if not volunteers.empty:
            st.dataframe(volunteers[["id","name","email","phone","city","interest","availability","status"]],use_container_width=True,hide_index=True)
        else: st.caption("No volunteer registrations yet.")

# Demo admin provisioning instructions are intentionally kept out of the UI.
st.markdown("---")
st.caption("HopeHub · Student project prototype · Built with Streamlit")
