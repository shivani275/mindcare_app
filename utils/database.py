import os
import sqlite3

# -------------------------------
# Database setup in project root
# -------------------------------
# Get the project root folder (one level above utils)
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DB_PATH = os.path.join(PROJECT_ROOT, "users.db")

# Ensure the folder exists (just in case)
os.makedirs(PROJECT_ROOT, exist_ok=True)

# Connect to database
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    return conn

# -------------------------------
# Patients functions
# -------------------------------
def add_patient(name, age, contact):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            contact TEXT
        )
    """)
    cursor.execute("INSERT INTO patients (name, age, contact) VALUES (?, ?, ?)", (name, age, contact))
    conn.commit()
    conn.close()

def get_patients():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients")
    rows = cursor.fetchall()
    conn.close()
    return rows

# -------------------------------
# Doctors sample function
# -------------------------------
def get_doctors():
    doctors = [
        {"id": 1, "name": "Dr. A", "specialty": "Psychiatrist", "contact": "1234567890"},
        {"id": 2, "name": "Dr. B", "specialty": "Psychologist", "contact": "9876543210"},
    ]
    return doctors
