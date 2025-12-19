# file: pages/page_profile.py
import streamlit as st
import sqlite3
from datetime import datetime

def show(navigate):
    # -------------------------------
    # Check Login
    # -------------------------------
    if not st.session_state.get("logged_in"):
        st.warning("Please log in to view your profile.")
        navigate("login")
        st.stop()

    # -------------------------------
    # DB Connection
    # -------------------------------
    conn = sqlite3.connect("users.db", check_same_thread=False)
    cursor = conn.cursor()

    # -------------------------------
    # Navigation
    # -------------------------------
    col1, col2 = st.columns([8, 2])
    with col1:
        if st.button("🏠 Home"):
            navigate("home")
            st.stop()
    with col2:
        if st.button("🚪 Logout"):
            st.session_state.logged_in = False
            st.session_state.page = "login"
            st.stop()

    # -------------------------------
    # Header
    # -------------------------------
    st.markdown("<h1 style='color:#1e3a8a;'>👤 My Profile</h1>", unsafe_allow_html=True)

    # -------------------------------
    # Personal Info Card
    # -------------------------------
    name = st.session_state.get("name", "User")
    email = st.session_state.get("email", "Not set")
    st.markdown(f"""
    <div style="
        display:flex;
        align-items:center;
        gap:20px;
        padding:20px;
        border-radius:14px;
        background:#f0f4f8;
        box-shadow:0 4px 14px rgba(0,0,0,0.08);
        margin-bottom:25px;
    ">
        <div style="
            width:80px;
            height:80px;
            border-radius:50%;
            background:#2563eb;
            display:flex;
            align-items:center;
            justify-content:center;
            color:white;
            font-size:32px;
            font-weight:bold;
        ">{name[0].upper()}</div>
        <div>
            <p><b>Name:</b> {name}</p>
            <p><b>Email:</b> {email}</p>
            <p><b>Status:</b> Logged In ✅</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # -------------------------------
    # Quick Mood Tracker
    # -------------------------------
    st.subheader("😊 Mood Tracker")
    mood = st.radio("How are you feeling today?", ["Happy", "Neutral", "Stressed", "Anxious", "Sad"])
    if st.button("Save Mood"):
        date = datetime.now().strftime("%Y-%m-%d")
        cursor.execute("INSERT INTO moods (patient_name, mood, date) VALUES (?, ?, ?)", (name, mood, date))
        conn.commit()
        st.success("Mood saved!")

    # Show recent moods
    cursor.execute("SELECT mood, date FROM moods WHERE patient_name = ? ORDER BY date DESC LIMIT 5", (name,))
    moods = cursor.fetchall()
    if moods:
        st.markdown("<b>Recent Moods:</b>", unsafe_allow_html=True)
        for m, d in moods:
            st.markdown(f"- {d}: {m}")

    # -------------------------------
    # Appointments Section
    # -------------------------------
    st.subheader("📅 My Appointments")
    cursor.execute("""
        SELECT doctor, issue, appointment_date, appointment_time
        FROM appointments
        WHERE patient_name = ?
        ORDER BY appointment_date DESC, appointment_time DESC
    """, (name,))
    appointments = cursor.fetchall()

    if not appointments:
        st.info("You have no appointments booked yet.")
    else:
        for doctor, issue, date, time in appointments:
            st.markdown(f"""
            <div style="
                border-left:6px solid #2563eb;
                padding:15px;
                margin-bottom:15px;
                background:#ffffff;
                border-radius:10px;
                box-shadow:0 3px 10px rgba(0,0,0,0.06);
            ">
                <p><b>Doctor:</b> {doctor}</p>
                <p><b>Issue:</b> {issue}</p>
                <p><b>Date:</b> {date}</p>
                <p><b>Time:</b> {time}</p>
            </div>
            """, unsafe_allow_html=True)

    if st.button("➕ Book Another Appointment"):
        navigate("psychiatrist_map")
        st.stop()

    # -------------------------------
    # Quick Actions
    # -------------------------------
    st.subheader("⚡ Quick Actions")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("📝 Journal"):
            navigate("journal")
            st.stop()
    with col2:
        if st.button("🧘 Meditation"):
            navigate("meditation")
            st.stop()
    with col3:
        if st.button("📊 Progress"):
            navigate("progress")
            st.stop()
