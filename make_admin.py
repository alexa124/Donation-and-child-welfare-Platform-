import sqlite3, sys
from pathlib import Path
if len(sys.argv)!=2: raise SystemExit("Usage: python make_admin.py registered-email@example.com")
p=Path(__file__).with_name("hopehub.db")
if not p.exists(): raise SystemExit("Database not found. Run app.py and register first.")
c=sqlite3.connect(p)
cur=c.execute("UPDATE users SET role='Admin' WHERE email=?",(sys.argv[1].strip().lower(),))
c.commit()
print("Admin access granted." if cur.rowcount else "No user found with that email.")
c.close()
