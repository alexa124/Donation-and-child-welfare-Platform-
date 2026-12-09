# HopeHub — Dashboard Edition (Streamlit)

This version follows the supplied dashboard reference: left navigation, search bar, hero banner, quick-donate categories, impact stats, recent needs with progress bars, donation activity and top NGO cards.

## Pages / modules
- Dashboard
- Donate
- Needs
- My Donations
- My Bookmarks
- NGOs
- Volunteer
- Impact
- About Us
- Contact Us
- Admin Panel (after account is promoted to Admin)

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Create a GitHub repository and upload `app.py`, `requirements.txt`, `.streamlit/config.toml`, `README.md`, `make_admin.py`, and `.gitignore`.
2. Open https://share.streamlit.io/ and connect GitHub.
3. Select the repository and branch. Set the main file to `app.py`.
4. Deploy.

## Admin setup
1. Register an account through the website.
2. Run `python make_admin.py your-registered-email@example.com` in the project folder.
3. Sign out and sign in again.

Do not commit `hopehub.db` to a public repository. Streamlit Community Cloud local storage is not durable across app recreation/redeployment. For reliable permanent storage, connect a managed database such as Supabase/PostgreSQL and store credentials in Streamlit Secrets.

## Important
This is a functional educational prototype. It does not process online payments, verify NGOs or recipients, or send contact form emails. Dashboard sample figures, sample NGO profiles and initial need listings are illustrative and should be replaced with verified information before public use. Avoid collecting bank/card details or sensitive identity documents.
