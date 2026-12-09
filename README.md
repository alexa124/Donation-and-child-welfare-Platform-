# HopeHub — Streamlit Donation Platform

A working student-project prototype for community donations and volunteer registration.

## Features
- Home page with platform metrics
- User registration and sign-in
- Donation posting with category, quantity, city and handover preference
- Public donation explorer with filters
- Volunteer registration
- Personal activity page
- Admin dashboard to moderate donation statuses

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Create a GitHub repository and upload `app.py`, `requirements.txt`, and this README.
2. Open https://share.streamlit.io/ and sign in with GitHub.
3. Choose **New app**, select the repository, branch, and `app.py`.
4. Deploy.

## Create an admin account
Register normally first. Then, for local testing, run this command from the project folder:
```bash
python make_admin.py your-email@example.com
```
Then sign in again. On Streamlit Community Cloud, use the app's terminal/management workflow only if available; otherwise configure an admin role through a trusted one-time setup script before deployment. Do not expose an admin password or setup secret in a public repository.

## Important deployment note
This starter uses SQLite for simplicity. Streamlit Community Cloud's local filesystem is not a reliable permanent database for a public production app; data can be lost when the app is redeployed or its environment is recreated. For a real multi-user deployment, migrate the database to a managed service such as Supabase/PostgreSQL and store credentials in Streamlit **App settings → Secrets**.

## Security and project limitations
- This is an educational prototype, not a verified NGO marketplace.
- Do not collect payment card/bank details or sensitive identity documents.
- Before real-world use, add email verification, rate limiting, moderation, privacy policy, secure database hosting, backups, and verified NGO onboarding.
