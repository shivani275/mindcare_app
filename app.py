# file: app.py
import sqlite3
import streamlit as st
from pages import page_profile 

# -------------------------------
# IMPORT PAGES
# -------------------------------
from pages import (
    page_home,
    page_login,
    page_signup,
    page_emotion,
    page_chatbot,
    page_psychiatrist_map,
    page_resources,
    page_self_assessment,
    page_assessment,
    page_doctor,
)

# -------------------------------
# DATABASE
# -------------------------------
conn = sqlite3.connect("users.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    name TEXT,
    email TEXT,
    phone TEXT,
    profile_pic TEXT
)
""")
conn.commit()

# -------------------------------
# SESSION STATE DEFAULTS
# -------------------------------
if "page" not in st.session_state:
    st.session_state.page = "login"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "name" not in st.session_state:
    st.session_state.name = "User"

if "profile_pic" not in st.session_state:
    st.session_state.profile_pic = None

# -------------------------------
# ROUTES
# -------------------------------
ROUTES = {
    "login": page_login,
    "signup": page_signup,
    "home": page_home,
    "emotion": page_emotion,
    "chatbot": page_chatbot,
    "psychiatrist_map": page_psychiatrist_map,
    "resources": page_resources,
    "self_assessment": page_self_assessment,
    "assessment": page_assessment,
    "doctor": page_doctor,
    "profile": page_profile,  # placeholder
}

# -------------------------------
# NAVIGATION FUNCTION (CORRECT)
# -------------------------------
def navigate(page_name: str):
    st.session_state.page = page_name
    st.rerun()   # ✅ correct way (no experimental / no stop)

# -------------------------------
# MAIN RENDER FUNCTION
# -------------------------------
def render_page():

    # NOT LOGGED IN → ONLY login/signup
    if not st.session_state.logged_in:
        if st.session_state.page == "signup":
            page_signup.show(navigate)
        else:
            page_login.show(navigate)
        return

    # LOGGED IN → ROUTE TO PAGE
    page = ROUTES.get(st.session_state.page, page_home)
    page.show(navigate)

# -------------------------------
# RUN APP
# -------------------------------
if __name__ == "__main__":
    render_page()
