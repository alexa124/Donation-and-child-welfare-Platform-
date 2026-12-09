# 💜 HopeHub — Donation & Child Welfare Platform (Streamlit)

Minor Project-1 | B.Tech CSE, LNCT Indore | Aman Pandey (0820CS241003) & Avni Pal (0820CS241010)

A fully working Streamlit app: Login/Signup, Dashboard, Donate (popup + live progress),
Needs (search + filters + detail pages), My Donations, My Bookmarks, NGO profiles,
Volunteer signup, Impact charts, About and Contact — every button works.

## Demo account
- Email: `aman@gmail.com`
- Password: `amanpandey`

Or create your own account from the Sign Up tab.

## Run on your laptop
```bash
pip install -r requirements.txt
streamlit run app.py
```
Then open http://localhost:8501 in the browser.

## Publish FREE on Streamlit Cloud (with GitHub)
1. **GitHub:** github.com par naya repository banao, naam `hopehub` rakh lo.
2. Is folder ki saari files upload karo: `app.py`, `topbar.py` (top bar alag file me hai — ye bina upload kiye app nahi chalega), `requirements.txt`, `README.md`,
   `.streamlit/config.toml` (`.streamlit` folder ke andar — dark purple theme)
   aur `assets/` folder
   (isme Muse web version wali asli photos hain — `hero-girl.jpg`, `need-bags.jpg`,
   `need-meals.jpg`, `need-uniforms.jpg`). `assets/` folder `app.py` ke bagal me
   hona chahiye. Agar `assets/` upload na ho paye to bhi app chalegi — photos ki
   jagah emoji tiles dikhenge, crash nahi hogi.
   - GitHub website se: repo kholo → **Add file → Upload files** → saari files select karo → Commit.
3. **Streamlit Cloud:** https://share.streamlit.io kholo → **Create app** (ya "New app").
4. Repository select karo (`hopehub`), Branch `main`, **Main file path** me `app.py` likho → **Deploy**.
5. 2–3 minute me tumhari live website ka link mil jayega, jaise:
   `https://hopehub-xxxx.streamlit.app` — ye link kisi ko bhi bhej sakte ho.

## Note (viva ke liye)
- Ye demo version hai: **no real payment gateway, no database**.
- Login, donations aur bookmarks browser session me rehte hain — page refresh par reset ho jate hain.
- Real payment + database ke liye full-stack version (React + Node + MongoDB) future scope hai.
