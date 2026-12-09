import streamlit as st
import sqlite3, hashlib, secrets
from pathlib import Path
from datetime import datetime
import pandas as pd

st.set_page_config(page_title="HopeHub | Dashboard", page_icon="💜", layout="wide", initial_sidebar_state="expanded")
DB = Path(__file__).with_name("hopehub.db")

# ---------------- Data layer ----------------
def db():
    c = sqlite3.connect(DB, check_same_thread=False)
    c.row_factory = sqlite3.Row
    return c

def init_db():
    with db() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS users(
          id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
          email TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL,
          role TEXT NOT NULL DEFAULT 'Donor', created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS needs(
          id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL,
          ngo TEXT NOT NULL, city TEXT NOT NULL, category TEXT NOT NULL,
          target INTEGER NOT NULL DEFAULT 1, fulfilled INTEGER NOT NULL DEFAULT 0,
          description TEXT NOT NULL, image TEXT NOT NULL DEFAULT '',
          status TEXT NOT NULL DEFAULT 'Open', created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS donations(
          id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER,
          donor_name TEXT NOT NULL, category TEXT NOT NULL,
          item_name TEXT NOT NULL, quantity TEXT NOT NULL,
          ngo TEXT NOT NULL, city TEXT NOT NULL,
          note TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT 'Received',
          created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS bookmarks(
          user_id INTEGER NOT NULL, need_id INTEGER NOT NULL,
          PRIMARY KEY(user_id, need_id)
        );
        CREATE TABLE IF NOT EXISTS volunteers(
          id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER,
          name TEXT NOT NULL, email TEXT NOT NULL, phone TEXT NOT NULL,
          city TEXT NOT NULL, interest TEXT NOT NULL, availability TEXT NOT NULL,
          status TEXT NOT NULL DEFAULT 'New', created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS ngo_directory(
          id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
          city TEXT NOT NULL, focus TEXT NOT NULL, rating REAL NOT NULL,
          description TEXT NOT NULL
        );
        """)
        if c.execute("SELECT COUNT(*) FROM needs").fetchone()[0] == 0:
            needs = [
              ("School Bags for 30 Children","ABC Foundation","Bhopal","Education",30,15,"Help provide school bags and learning essentials to children from low-income families.","https://images.unsplash.com/photo-1503676260728-1c00da094a0b?auto=format&fit=crop&w=700&q=80"),
              ("Nutritious Meals for 50 Children","FoodCare India","Indore","Food",50,28,"Support nutritious meal kits for children and their families.","https://images.unsplash.com/photo-1488521787991-ed7bbaae773c?auto=format&fit=crop&w=700&q=80"),
              ("Winter Uniforms for 20 Children","Care & Share","Jabalpur","Clothes",20,7,"Provide warm winter uniforms and clothing for school-going children.","https://images.unsplash.com/photo-1489987707025-afc232f7ea0f?auto=format&fit=crop&w=700&q=80"),
              ("Books for a Community Library","Bright Future NGO","Bhopal","Books",40,19,"Build a small community library with age-appropriate books.","https://images.unsplash.com/photo-1507842217343-583bb7270b66?auto=format&fit=crop&w=700&q=80"),
              ("First-aid Kits for Children","ABC Foundation","Indore","Medical",25,10,"Help stock basic first-aid kits for learning centres.","https://images.unsplash.com/photo-1584515933487-779824d29309?auto=format&fit=crop&w=700&q=80"),
            ]
            c.executemany("""INSERT INTO needs(title,ngo,city,category,target,fulfilled,description,image,created_at)
              VALUES(?,?,?,?,?,?,?,?,?)""", [(*n, datetime.now().strftime("%Y-%m-%d %H:%M")) for n in needs])
        if c.execute("SELECT COUNT(*) FROM ngo_directory").fetchone()[0] == 0:
            ngos = [
              ("ABC Foundation","Bhopal","Education & Child Welfare",4.8,"Supporting access to education and safe learning environments."),
              ("FoodCare India","Indore","Food & Nutrition",4.6,"Working with communities to improve food security for children."),
              ("Bright Future NGO","Bhopal","Education",4.7,"Building learning opportunities through books and mentoring."),
              ("Care & Share","Jabalpur","Clothing & Essentials",4.7,"Connecting families with essential clothing and supplies."),
            ]
            c.executemany("INSERT INTO ngo_directory(name,city,focus,rating,description) VALUES(?,?,?,?,?)",ngos)

def read(sql, params=()):
    with db() as c: return pd.read_sql_query(sql,c,params=params)

def write(sql, params=()):
    with db() as c:
        cur=c.execute(sql,params); c.commit(); return cur.lastrowid

def hash_pw(pw, salt=None):
    salt=salt or secrets.token_hex(16)
    return salt+"$"+hashlib.pbkdf2_hmac("sha256",pw.encode(),salt.encode(),180000).hex()

def check_pw(pw, stored):
    try:
        salt,digest=stored.split("$",1)
        return secrets.compare_digest(hash_pw(pw,salt).split("$",1)[1],digest)
    except Exception: return False

init_db()

# ---------------- Styling ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root{--ink:#20243a;--muted:#7c8195;--purple:#6548d7;--lav:#f2efff;--line:#ecebf4;--paper:#fff;--bg:#f8f8fc;--green:#19a979}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:#f7f7fb;color:var(--ink)}
.block-container{max-width:1500px;padding-top:1.15rem;padding-bottom:2rem}
[data-testid="stSidebar"]{background:#fff;border-right:1px solid #efeff5}
[data-testid="stSidebar"] *{color:#555b70}
[data-testid="stSidebar"] [data-testid="stRadio"] label{padding:8px 10px;border-radius:10px;font-weight:600}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover{background:#f2efff}
h1,h2,h3,h4{font-family:'Manrope',sans-serif!important;color:#252941;letter-spacing:-.035em}
p{color:#74798d}
.brand{font:800 1.45rem Manrope;color:#22263e;margin:.2rem 0 0}
.brand-sub{font-size:.62rem;color:#999db0;letter-spacing:.02em}
.topline{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid #efeff5;border-radius:12px;padding:9px 14px;color:#85899a;font-size:.82rem;margin-bottom:14px}
.hero{background:linear-gradient(90deg,rgba(244,241,255,.98) 0%,rgba(244,241,255,.95) 47%,rgba(244,241,255,.10) 72%),url('https://images.unsplash.com/photo-1488521787991-ed7bbaae773c?auto=format&fit=crop&w=1200&q=85');background-size:cover;background-position:center 38%;border:1px solid #eee9ff;border-radius:17px;padding:25px 27px;min-height:190px;display:flex;flex-direction:column;justify-content:center}
.hero h1{font-size:2.05rem;line-height:1.08;margin:0 0 8px;color:#20233d!important}
.hero h1 span{color:#6446d5}
.hero p{max-width:310px;font-size:.86rem;line-height:1.45;margin:0 0 13px;color:#666b80}
.hero-tag{font-size:.67rem;font-weight:800;letter-spacing:.14em;color:#6c53ce;margin-bottom:7px}
.card{background:#fff;border:1px solid #efeff5;border-radius:15px;padding:15px 16px;box-shadow:0 4px 16px rgba(43,42,78,.025);height:100%}
.card-title{font:700 .95rem Manrope;color:#292d45;margin-bottom:10px}
.mini{font-size:.72rem;color:#8b8fa1}
.stat{display:flex;align-items:center;gap:10px;padding:12px 9px;background:#fff;border-right:1px solid #f0eff5}
.stat:first-child{border-radius:14px 0 0 14px}
.stat:last-child{border-radius:0 14px 14px 0;border:0}
.stat-icon{width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:1.1rem}
.stat-num{font:800 1.05rem Manrope;color:#2b2e45}
.stat-label{font-size:.65rem;color:#888da0}
.need-row{display:flex;gap:10px;align-items:center;padding:8px 0;border-bottom:1px solid #f1f0f6}
.need-row:last-child{border-bottom:0}
.need-img{width:70px;height:48px;object-fit:cover;border-radius:8px}
.need-title{font-size:.76rem;font-weight:700;color:#34384f}
.need-sub{font-size:.65rem;color:#888da0}
.progress{height:6px;background:#ececf3;border-radius:20px;overflow:hidden;margin:5px 0}
.progress > div{height:100%;border-radius:20px}
.category-tile{background:#fff;border:1px solid #efeff5;border-radius:12px;padding:10px 4px;text-align:center}
.category-emoji{font-size:1.2rem}
.category-name{font-size:.65rem;font-weight:700;color:#54596c;margin-top:3px}
.activity{display:flex;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid #f0eff5}
.activity:last-child{border:0}
.activity-icon{width:32px;height:32px;border-radius:10px;display:flex;align-items:center;justify-content:center;background:#f1efff}
.activity-title{font-size:.72rem;font-weight:700;color:#3a3e54}
.activity-sub{font-size:.65rem;color:#9296a5}
.ngo-chip{border:1px solid #eeeef4;border-radius:10px;padding:9px 7px;text-align:center;background:#fff}
.cta{background:linear-gradient(90deg,#f1eaff,#fff0f3);border:1px solid #f0e8fb;border-radius:13px;padding:13px 18px;text-align:center;color:#45405f;font-size:.8rem}
div.stButton>button,div[data-testid="stFormSubmitButton"]>button{background:#6246d3;color:#fff;border:0;border-radius:9px;font-weight:700;padding:.48rem .9rem}
div.stButton>button:hover,div[data-testid="stFormSubmitButton"]>button:hover{background:#4f35bd;color:#fff}
div[data-testid="stTextInput"] input,div[data-testid="stTextArea"] textarea,div[data-testid="stSelectbox"]>div>div{border-radius:9px;background:#fff}
hr{border-color:#eeedf4}
</style>
""",unsafe_allow_html=True)

# ---------------- Helpers ----------------
def current(): return st.session_state.get("user")
def section(title, link=None):
    st.markdown(f'<div style="display:flex;justify-content:space-between;align-items:center;margin:10px 0 7px"><div class="card-title" style="margin:0">{title}</div></div>',unsafe_allow_html=True)
def stat_item(emoji,num,label,bg):
    st.markdown(f'<div class="stat"><div class="stat-icon" style="background:{bg}">{emoji}</div><div><div class="stat-num">{num}</div><div class="stat-label">{label}</div></div></div>',unsafe_allow_html=True)
def progress_bar(done,total,color="#6548d7"):
    pct=min(100,int(done/total*100)) if total else 0
    return f'<div class="progress"><div style="width:{pct}%;background:{color}"></div></div>'
def auth_screen():
    st.markdown("<h2>Welcome to HopeHub</h2><p>Sign in to manage your donations, bookmarks and volunteer activity.</p>",unsafe_allow_html=True)
    a,b=st.tabs(["Sign in","Create account"])
    with a:
        with st.form("login"):
            email=st.text_input("Email")
            pw=st.text_input("Password",type="password")
            ok=st.form_submit_button("Sign in",use_container_width=True)
        if ok:
            r=read("SELECT * FROM users WHERE email=?",(email.strip().lower(),))
            if not r.empty and check_pw(pw,r.iloc[0].password_hash):
                x=r.iloc[0];st.session_state.user={"id":int(x.id),"name":x.name,"email":x.email,"role":x.role};st.rerun()
            else:st.error("Email or password is incorrect.")
    with b:
        with st.form("register"):
            name=st.text_input("Full name")
            email2=st.text_input("Email address")
            p1=st.text_input("Password (8+ characters)",type="password")
            p2=st.text_input("Confirm password",type="password")
            ok2=st.form_submit_button("Create account",use_container_width=True)
        if ok2:
            if not name.strip() or not email2.strip() or len(p1)<8:st.error("Enter your details and use at least 8 characters.")
            elif p1!=p2:st.error("Passwords do not match.")
            else:
                try:
                    write("INSERT INTO users(name,email,password_hash,created_at) VALUES(?,?,?,?)",(name.strip(),email2.strip().lower(),hash_pw(p1),datetime.now().isoformat(timespec="minutes")))
                    st.success("Account created. Please sign in.")
                except sqlite3.IntegrityError:st.error("This email is already registered.")

# ---------------- Sidebar navigation ----------------
with st.sidebar:
    st.markdown('<div style="display:flex;gap:9px;align-items:center"><div style="font-size:1.7rem">💜</div><div><div class="brand">HopeHub</div><div class="brand-sub">Share Today, Change Tomorrow</div></div></div>',unsafe_allow_html=True)
    st.markdown("<div style='height:18px'></div>",unsafe_allow_html=True)
    u=current()
    pages=["Dashboard","Donate","Needs","My Donations","My Bookmarks","NGOs","Volunteer","Impact","About Us","Contact Us"]
    if u and u["role"]=="Admin": pages.append("Admin Panel")
    page=st.radio("MENU",pages,label_visibility="collapsed")
    st.markdown("<div style='height:18px'></div>",unsafe_allow_html=True)
    st.markdown('<div style="background:#fff7fb;border:1px solid #f4e6ef;border-radius:13px;padding:14px;text-align:center"><div style="font-size:1.7rem">💗</div><b style="font-size:.78rem;color:#35394f">Be the reason<br>someone smiles today.</b></div>',unsafe_allow_html=True)
    if st.button("Donate Now",use_container_width=True):st.session_state.page_override="Donate";st.rerun()
    st.markdown("<div style='height:12px'></div>",unsafe_allow_html=True)
    if u:
        st.caption(f"Signed in as {u['name']}")
        if st.button("Sign out",use_container_width=True):st.session_state.pop("user",None);st.rerun()
    else:
        if st.button("Sign in / Register",use_container_width=True):st.session_state.auth=True;st.rerun()

if st.session_state.get("auth"):
    auth_screen()
    st.stop()

if "page_override" in st.session_state:
    page=st.session_state.pop("page_override")

u=current()
# top bar
left, right = st.columns([5,2])
with left:
    search=st.text_input("⌕  Search for needs, NGOs, donation drives...",label_visibility="collapsed",placeholder="Search for needs, NGOs, donation drives...")
with right:
    if u: st.markdown(f"<div style='text-align:right;padding:8px 4px;color:#53586c;font-size:.78rem'>🔔　<b>{u['name']}</b>　 · Donor</div>",unsafe_allow_html=True)
    else:
        if st.button("Sign in / Register",key="toplogin"):st.session_state.auth=True;st.rerun()

# ---------------- Dashboard ----------------
if page=="Dashboard":
    st.markdown("""
    <div class="hero"><div class="hero-tag">A LITTLE KINDNESS GOES A LONG WAY</div>
    <h1>Small Act,<br><span>Big Impact.</span></h1>
    <p>Your little contribution can bring a big change in a child's life.</p>
    </div>""",unsafe_allow_html=True)
    st.write("")
    total=int(read("SELECT COUNT(*) n FROM donations").iloc[0].n)
    donors=int(read("SELECT COUNT(DISTINCT user_id) n FROM donations WHERE user_id IS NOT NULL").iloc[0].n)
    completed=int(read("SELECT COUNT(*) n FROM donations WHERE status='Completed'").iloc[0].n)
    children=int(read("SELECT COALESCE(SUM(fulfilled),0) n FROM needs").iloc[0].n)
    s1,s2,s3,s4=st.columns(4)
    with s1:stat_item("♧",f"{1248+total:,}","Total Donations","#f1edff")
    with s2:stat_item("💙",f"{320+donors:,}","Happy Donors","#eaf4ff")
    with s3:stat_item("◷",f"{560+completed:,}","Completed Drives","#fff3e8")
    with s4:stat_item("♙",f"{4250+children:,}","Children Impacted","#ffeef6")
    st.write("")
    left,right=st.columns([1.65,1])
    with left:
        with st.container(border=True):
            section("Recent Needs")
            needs=read("SELECT * FROM needs ORDER BY id DESC LIMIT 3")
            for _,r in needs.iterrows():
                pct=int(r.fulfilled/r.target*100) if r.target else 0
                st.markdown(f"""<div class="need-row"><img class="need-img" src="{r.image}"><div style="flex:1"><div class="need-title">{r.title}</div><div class="need-sub">{r.ngo}, {r.city}　<span class="pill">{r.category}</span></div></div><div style="width:115px;text-align:right"><div class="need-title">{r.fulfilled} / {r.target}</div>{progress_bar(r.fulfilled,r.target,"#1aa879" if r.category=="Food" else "#6548d7")}<div class="need-sub">Still needed</div></div></div>""",unsafe_allow_html=True)
            if st.button("View all needs →"):st.session_state.page_override="Needs";st.rerun()
        with st.container(border=True):
            section("Explore by Category")
            cats=[("🍲","Food"),("📘","Books"),("👕","Clothes"),("🖍️","Stationery"),("🎓","Education"),("🩺","Medical"),("🧸","Toys"),("•••","Other")]
            cols=st.columns(8)
            for col,(emoji,name) in zip(cols,cats):
                with col:
                    st.markdown(f'<div class="category-tile"><div class="category-emoji">{emoji}</div><div class="category-name">{name}</div></div>',unsafe_allow_html=True)
    with right:
        with st.container(border=True):
            section("Quick Donate")
            cats=[("🍲","Food"),("📘","Books"),("👕","Clothes"),("🖍️","Stationery"),("🎓","Education"),("🩺","Medical"),("🧸","Toys"),("•••","Other")]
            for row in range(4):
                cols=st.columns(2)
                for col,(emoji,name) in zip(cols,cats[row*2:row*2+2]):
                    with col:
                        if st.button(f"{emoji}  {name}",key=f"quick_{name}",use_container_width=True):
                            st.session_state.quick_category=name;st.session_state.page_override="Donate";st.rerun()
        with st.container(border=True):
            section("Recent Donation Activity")
            acts=read("SELECT * FROM donations ORDER BY id DESC LIMIT 4")
            icons={"Food":"🍲","Books":"📘","Clothes":"👕","Stationery":"🖍️","Education":"🎓","Medical":"🩺","Toys":"🧸"}
            for _,r in acts.iterrows():
                st.markdown(f'<div class="activity"><div class="activity-icon">{icons.get(r.category,"💜")}</div><div style="flex:1"><div class="activity-title">You donated {r.category}</div><div class="activity-sub">to {r.ngo}</div></div><div class="mini">{str(r.created_at)[:10]}</div></div>',unsafe_allow_html=True)
            if st.button("View all activity →"):st.session_state.page_override="My Donations";st.rerun()
        with st.container(border=True):
            section("Top NGOs")
            ngos=read("SELECT * FROM ngo_directory ORDER BY rating DESC LIMIT 3")
            cols=st.columns(3)
            for col,(_,r) in zip(cols,ngos.iterrows()):
                with col:st.markdown(f'<div class="ngo-chip"><div style="font-size:1.2rem">🏛️</div><b style="font-size:.65rem">{r["name"]}</b><div style="font-size:.63rem;color:#d99b36">★ {r["rating"]:.1f}</div></div>',unsafe_allow_html=True)
    st.markdown('<div class="cta">💗　<b>Join thousands of kind hearts making a difference.</b>　 Your support today can create a better tomorrow.</div>',unsafe_allow_html=True)
    st.write("")
    if st.button("Start Donating Now →",use_container_width=True):st.session_state.page_override="Donate";st.rerun()

# ---------------- Donate ----------------
elif page=="Donate":
    st.title("Make a Donation")
    st.caption("Choose what you would like to contribute and where it can make a difference.")
    if not u:
        st.info("Sign in or register to submit a donation.")
        auth_screen()
    else:
        needs=read("SELECT * FROM needs ORDER BY title")
        preset=st.session_state.pop("quick_category","")
        opts=["Food","Books","Clothes","Stationery","Education","Medical","Toys","Other"]
        with st.form("donation_form"):
            c1,c2=st.columns(2)
            with c1:
                category=st.selectbox("Donation category",opts,index=opts.index(preset) if preset in opts else 0)
                item=st.text_input("What are you donating?",placeholder="e.g. School bags, notebooks, meal kits")
                quantity=st.text_input("Quantity",placeholder="e.g. 10 items / 5 kits")
            with c2:
                ngo_names=sorted(read("SELECT name FROM ngo_directory").name.tolist())
                ngo=st.selectbox("Choose NGO / recipient drive",ngo_names)
                city=st.text_input("Your city")
                note=st.text_area("Additional note (optional)")
            agree=st.checkbox("I confirm the items are safe, lawful and suitable to donate.")
            submit=st.form_submit_button("Submit donation",use_container_width=True)
        if submit:
            if not item.strip() or not quantity.strip() or not city.strip() or not agree:st.error("Complete required fields and confirm the declaration.")
            else:
                write("INSERT INTO donations(user_id,donor_name,category,item_name,quantity,ngo,city,note,status,created_at) VALUES(?,?,?,?,?,?,?,?,?,?)",(u["id"],u["name"],category,item.strip(),quantity.strip(),ngo,city.strip(),note.strip(),"Received",datetime.now().strftime("%Y-%m-%d")))
                st.success("Your donation has been recorded. Thank you for making a difference.")
                st.balloons()

# ---------------- Needs ----------------
elif page=="Needs":
    st.title("Community Needs")
    st.caption("Browse active requests shared by partner organizations.")
    needs=read("SELECT * FROM needs ORDER BY id DESC")
    f1,f2=st.columns(2)
    with f1:cat=st.selectbox("Category",["All"]+sorted(needs.category.unique().tolist()))
    with f2:city=st.selectbox("City",["All"]+sorted(needs.city.unique().tolist()))
    if cat!="All":needs=needs[needs.category==cat]
    if city!="All":needs=needs[needs.city==city]
    for _,r in needs.iterrows():
        with st.container(border=True):
            a,b=st.columns([4,1])
            with a:
                st.markdown(f"### {r.title}")
                st.caption(f"{r.ngo} · {r.city} · {r.category}")
                st.write(r.description)
                st.markdown(f"**{r.fulfilled} of {r.target} supported**")
                st.progress(min(1,r.fulfilled/r.target if r.target else 0))
            with b:
                if u:
                    saved=not read("SELECT * FROM bookmarks WHERE user_id=? AND need_id=?",(u["id"],int(r.id))).empty
                    if st.button("♥ Saved" if saved else "♡ Bookmark",key=f"bm_{r.id}"):
                        if saved:write("DELETE FROM bookmarks WHERE user_id=? AND need_id=?",(u["id"],int(r.id)))
                        else:write("INSERT OR IGNORE INTO bookmarks(user_id,need_id) VALUES(?,?)",(u["id"],int(r.id)))
                        st.rerun()
                else:st.caption("Sign in to bookmark")

# ---------------- My Donations ----------------
elif page=="My Donations":
    st.title("My Donations")
    if not u:st.info("Sign in to view your donations.")
    else:
        mine=read("SELECT category,item_name,quantity,ngo,city,status,created_at FROM donations WHERE user_id=? ORDER BY id DESC",(u["id"],))
        if mine.empty:st.info("You haven't made a donation yet.")
        else:st.dataframe(mine,use_container_width=True,hide_index=True)

# ---------------- Bookmarks ----------------
elif page=="My Bookmarks":
    st.title("My Bookmarks")
    if not u:st.info("Sign in to view saved needs.")
    else:
        saved=read("SELECT n.* FROM needs n JOIN bookmarks b ON n.id=b.need_id WHERE b.user_id=?",(u["id"],))
        if saved.empty:st.info("No bookmarked needs yet. Visit Needs to save a cause.")
        else:
            for _,r in saved.iterrows():
                with st.container(border=True):
                    st.markdown(f"**{r.title}** · {r.ngo} · {r.city}")
                    st.write(r.description)

# ---------------- NGOs ----------------
elif page=="NGOs":
    st.title("Partner NGOs")
    st.caption("Explore organizations listed in this project prototype.")
    ngos=read("SELECT * FROM ngo_directory ORDER BY rating DESC")
    for _,r in ngos.iterrows():
        with st.container(border=True):
            a,b=st.columns([4,1])
            with a:
                st.markdown(f"### 🏛️ {r['name']}")
                st.caption(f"{r['city']} · {r['focus']}")
                st.write(r["description"])
            with b:st.metric("Community rating",f"★ {r['rating']:.1f}")

# ---------------- Volunteer ----------------
elif page=="Volunteer":
    st.title("Become a Volunteer")
    st.caption("Give your time, skills and energy to a cause.")
    if not u:st.info("Sign in to register as a volunteer.")
    else:
        with st.form("vol_form"):
            name=st.text_input("Full name",value=u["name"])
            email=st.text_input("Email",value=u["email"])
            phone=st.text_input("Phone number")
            city=st.text_input("City")
            interest=st.selectbox("Area of interest",["Pickup & delivery","Teaching","Event support","Food distribution","Community outreach","Other"])
            availability=st.selectbox("Availability",["Weekdays","Weekends","Both","Flexible"])
            ok=st.form_submit_button("Register as volunteer",use_container_width=True)
        if ok:
            if not all([name.strip(),email.strip(),phone.strip(),city.strip()]):st.error("Please complete all fields.")
            else:
                write("INSERT INTO volunteers(user_id,name,email,phone,city,interest,availability,created_at) VALUES(?,?,?,?,?,?,?,?)",(u["id"],name,email,phone,city,interest,availability,datetime.now().strftime("%Y-%m-%d")))
                st.success("Thank you! Your volunteer registration has been saved.")

# ---------------- Impact ----------------
elif page=="Impact":
    st.title("Our Collective Impact")
    st.caption("A snapshot of the contributions recorded on HopeHub.")
    a,b,c=st.columns(3)
    a.metric("Donations recorded",1248+int(read("SELECT COUNT(*) n FROM donations").iloc[0].n))
    b.metric("Volunteer registrations",int(read("SELECT COUNT(*) n FROM volunteers").iloc[0].n))
    c.metric("Active needs",int(read("SELECT COUNT(*) n FROM needs WHERE status='Open'").iloc[0].n))
    needs=read("SELECT category,SUM(target) target,SUM(fulfilled) fulfilled FROM needs GROUP BY category")
    if not needs.empty:
        st.subheader("Needs progress by category")
        st.bar_chart(needs.set_index("category")[["target","fulfilled"]])
    st.info("Dashboard impact figures include illustrative sample data for this academic prototype. Replace sample figures with verified records before public use.")

# ---------------- About ----------------
elif page=="About Us":
    st.title("About HopeHub")
    st.subheader("Share Today, Change Tomorrow.")
    st.write("HopeHub is a community donation platform concept designed to connect donors, people in need, volunteers and NGOs through a single digital space.")
    st.markdown("**Our objectives**")
    st.markdown("- Make donation discovery and contribution easier.\n- Organize needs by category and location.\n- Encourage volunteer participation.\n- Improve visibility into donation activity and community impact.")
    st.warning("HopeHub is a student project prototype. NGO profiles and need listings are sample entries and are not independently verified.")

# ---------------- Contact ----------------
elif page=="Contact Us":
    st.title("Contact HopeHub")
    st.caption("Send a message to the project team.")
    with st.form("contact"):
        name=st.text_input("Your name",value=u["name"] if u else "")
        email=st.text_input("Email",value=u["email"] if u else "")
        subject=st.selectbox("Reason",["General enquiry","Donation support","Volunteer support","NGO partnership","Feedback"])
        message=st.text_area("Your message")
        send=st.form_submit_button("Send message")
    if send:
        if not name.strip() or not email.strip() or not message.strip():st.error("Please complete all fields.")
        else:st.success("Thanks. Your message has been prepared in this demo. Connect an email backend to receive submissions.")

# ---------------- Admin ----------------
elif page=="Admin Panel":
    st.title("Admin Panel")
    if not u or u["role"]!="Admin":st.error("Admin access only.")
    else:
        needs=read("SELECT * FROM needs ORDER BY id DESC")
        st.subheader("Create a need")
        with st.form("new_need"):
            title=st.text_input("Need title")
            ngo=st.text_input("NGO name")
            city=st.text_input("City")
            category=st.selectbox("Category",["Food","Books","Clothes","Stationery","Education","Medical","Toys","Other"])
            target=st.number_input("Target quantity",min_value=1,value=20)
            desc=st.text_area("Description")
            image=st.text_input("Image URL (optional)")
            submit=st.form_submit_button("Publish need")
        if submit:
            if not title.strip() or not ngo.strip() or not city.strip() or not desc.strip():st.error("Complete the required fields.")
            else:
                write("INSERT INTO needs(title,ngo,city,category,target,description,image,created_at) VALUES(?,?,?,?,?,?,?,?)",(title,ngo,city,category,int(target),desc,image,datetime.now().strftime("%Y-%m-%d")))
                st.success("Need published.");st.rerun()
        st.subheader("Donation records")
        st.dataframe(read("SELECT * FROM donations ORDER BY id DESC"),use_container_width=True,hide_index=True)

st.markdown("<hr><div style='text-align:center;color:#9a9cad;font-size:.72rem'>HopeHub · Share Today, Change Tomorrow · Student project prototype</div>",unsafe_allow_html=True)
