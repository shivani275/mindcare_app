import os
import sqlite3

# Absolute path to your project folder
BASE_DIR = r"C:\Users\ASUS\Documents\mindcare_app"  # use raw string to avoid \ issues

# Ensure the folder exists (optional, but safe)
os.makedirs(BASE_DIR, exist_ok=True)

# Full path to the database
DB_PATH = os.path.join(BASE_DIR, "users.db")

# Connect to the database
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Example table creation
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    contact TEXT
)
""")
conn.commit()
conn.close()

print(f"Database created at: {DB_PATH}")
