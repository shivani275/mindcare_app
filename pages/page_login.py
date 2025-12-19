# file: pages/page_login.py

import streamlit as st
import sqlite3

# -------------------------------
# Database Functions
# -------------------------------
def create_users_table():
    with sqlite3.connect("users.db") as conn:
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE,
                password TEXT
            )
        ''')
        conn.commit()

def check_user(username, password):
    with sqlite3.connect("users.db") as conn:
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        return c.fetchone()

# -------------------------------
# Page Function
# -------------------------------
def show(navigate):
    create_users_table()

    # Redirect to home if already logged in
    if st.session_state.get("logged_in"):
        navigate("home")
        st.stop()

    # -------------------------------
    # Page Styling
    # -------------------------------
    st.markdown("""
        <style>
        .login-container {
            background: rgba(255,255,255,0.95);
            border-radius: 20px;
            padding: 2.5rem;
            max-width: 420px;
            margin: 8vh auto;
            box-shadow: 0 12px 25px rgba(0, 0, 0, 0.35);
        }
        .login-title {
            text-align: center;
            font-size: 28px;
            color: #1e3a8a;
            font-weight: bold;
            margin-bottom: 1rem;
        }
        .stButton>button {
            border-radius: 10px;
            padding: 0.6rem 1.2rem;
            background-color: #1e3a8a;
            color: white;
            border: none;
            font-weight: bold;
            transition: 0.3s;
            width: 100%;
        }
        .stButton>button:hover {
            background-color: #3742fa;
            transform: scale(1.05);
        }
        </style>
    """, unsafe_allow_html=True)

    # -------------------------------
    # Login Form
    # -------------------------------
    st.markdown('<div class="login-container">', unsafe_allow_html=True)
    st.markdown('<div class="login-title">🔐 Login to MindCare</div>', unsafe_allow_html=True)

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username and password:
            user = check_user(username, password)
            if user:
                st.session_state["logged_in"] = True
                st.session_state["user"] = username
                st.success("✅ Login successful! Redirecting to home...")
                navigate("home")
                st.stop()
            else:
                st.error("❌ Invalid username or password.")
        else:
            st.warning("⚠️ Please enter both username and password.")

    if st.button("Create an Account 🆕"):
        navigate("signup")
        st.stop()

    st.markdown('</div>', unsafe_allow_html=True)