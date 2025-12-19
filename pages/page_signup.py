import streamlit as st
import sqlite3
import app_config as config

# ----------------- DATABASE -----------------
def create_users_table():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_user(username, password):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

# ---------------- CSS ----------------
def apply_custom_css():
    st.markdown("""
        <style>
            .stApp {
                background-image: url('https://images.unsplash.com/photo-1503676260728-1c00da094a0b?auto=format&fit=crop&w=1600&q=80');
                background-size: cover;
                background-position: center;
                font-family: 'Segoe UI', sans-serif;
            }
            .signup-container {
                background: rgba(255,255,255,0.95);
                border-radius: 20px;
                padding: 2.5rem;
                max-width: 420px;
                margin: 8vh auto;
                box-shadow: 0 12px 25px rgba(0, 0, 0, 0.35);
            }
            .signup-title {
                text-align: center;
                font-size: 28px;
                color: #1e3a8a;
                font-weight: bold;
                margin-bottom: 1rem;
            }
            .avatar {
                display: block;
                margin: 0 auto 15px auto;
                width: 90px; height: 90px; border-radius: 50%;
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

# ---------------- MAIN ----------------
def show(navigate):
    apply_custom_css()
    create_users_table()

    # ✅ If already logged in → jump to home
    if st.session_state.get("logged_in"):
        navigate("home")
        st.stop()  # Prevents rendering the rest of the page

    # Signup Container
    st.markdown('<div class="signup-container">', unsafe_allow_html=True)
    st.markdown('<img src="https://img.icons8.com/fluency/96/add-user-male.png" class="avatar">', unsafe_allow_html=True)
    st.markdown('<div class="signup-title">📝 Create Your Account</div>', unsafe_allow_html=True)

    # ----------- SIGNUP FORM -----------
    new_user = st.text_input("Choose a Username", key="signup_username")
    new_pass = st.text_input("Choose a Password", type="password", key="signup_password")
    confirm_pass = st.text_input("Confirm Password", type="password", key="signup_confirm_password")

    if st.button("Sign Up", key="signup_btn"):
        if not new_user or not new_pass or not confirm_pass:
            st.warning("⚠️ Please fill in all fields")
        elif new_pass != confirm_pass:
            st.error("❌ Passwords do not match")
        else:
            success = add_user(new_user, new_pass)
            if success:
                st.session_state["logged_in"] = True
                st.session_state["user"] = new_user
                st.success("🎉 Account created! Redirecting to home...")
                navigate("home")
                st.stop()
            else:
                st.error("⚠️ Username already exists. Try another one.")

    # ----------- LOGIN REDIRECT -----------
    if st.button("🔑 Back to Login", key="goto_login_btn"):
        navigate("login")
        st.stop()

    st.markdown('</div>', unsafe_allow_html=True)