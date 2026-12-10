# HopeHub full stack: React + Node/Express + MongoDB on Vercel

## 1. GitHub (same repository, Streamlit keeps working)
Upload to the main page: package.json, vite.config.js, vercel.json, index.html,
main.jsx, App.jsx, styles.css
Then: Add file -> Create new file -> name it  api/index.js  -> paste the code -> Commit.
The existing assets folder is reused for photos.

## 2. MongoDB Atlas (mongodb.com/atlas)
1. Create a free account and a Free cluster.
2. Create a database user with a strong password.
3. Network Access -> add 0.0.0.0/0 (needed because Vercel has changing IP addresses;
   the database is then protected by that password, so make it strong).
4. Connect -> Drivers -> copy the connection string and put your password in it.

## 3. Vercel (vercel.com)
1. Sign in with GitHub -> Add New -> Project -> import the repository.
2. Add four Environment Variables:
   MONGODB_URI = your connection string
   JWT_SECRET  = any long random text (30+ characters)
   GMAIL_USER  = the project's Gmail address
   GMAIL_APP_PASSWORD = 16 letter App Password (Google Account -> turn on
   2-Step Verification -> App passwords). Not your normal Gmail password.
3. Deploy.

Never put the connection string or JWT_SECRET in GitHub or in a chat.

Demo login: aman@gmail.com / amanpandey
