import sqlite3, sys
from pathlib import Path
email = sys.argv[1].strip().lower()
db = Path(__file__).with_name("hopehub.db")
con = sqlite3.connect(db)
cur = con.execute("UPDATE users SET role='Admin' WHERE email=?", (email,))
con.commit()
print("Admin role updated." if cur.rowcount else "Email not found. Register first.")
con.close()
