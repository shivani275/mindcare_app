# file: pages/page_doctor.py
import streamlit as st
import sqlite3
from datetime import date

def show(navigate):
    # -------------------------------
    # Database
    # -------------------------------
    conn = sqlite3.connect("users.db", check_same_thread=False)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS appointments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        age INTEGER,
        gender TEXT,
        height REAL,
        weight REAL,
        issue TEXT,
        appointment_date TEXT,
        appointment_time TEXT,
        notes TEXT,
        doctor TEXT
    )
    """)
    conn.commit()

    # -------------------------------
    # Navigation
    # -------------------------------
    col1, col2 = st.columns([8, 2])
    with col1:
        if st.button("⬅ Back to Map"):
            navigate("psychiatrist_map")
            st.stop()
    with col2:
        if st.button("🏠 Home"):
            navigate("home")
            st.stop()

    # -------------------------------
    # Header
    # -------------------------------
    st.markdown("<h1 style='color:#1e3a8a;'>📅 Book Appointment</h1>", unsafe_allow_html=True)

    doctor = st.session_state.get("selected_doctor")
    if not doctor:
        st.warning("Please select a psychiatrist first.")
        navigate("psychiatrist_map")
        return

    st.success(f"Selected Doctor: **{doctor}**")

    # -------------------------------
    # Appointment Form
    # -------------------------------
    with st.form("appointment_form"):
        st.subheader("👤 Patient Information")

        name = st.text_input("Full Name")
        age = st.number_input("Age", min_value=1, max_value=120)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        height = st.number_input("Height (cm)", min_value=50.0, max_value=250.0)
        weight = st.number_input("Weight (kg)", min_value=10.0, max_value=300.0)

        st.subheader("🧠 Appointment Details")

        issue = st.selectbox(
            "Primary Concern",
            [
                "Anxiety",
                "Depression",
                "Stress",
                "Sleep Disorder",
                "Panic Attacks",
                "Relationship Issues",
                "Other"
            ]
        )

        appointment_date = st.date_input(
            "Preferred Date",
            min_value=date.today()
        )

        appointment_time = st.selectbox(
            "Preferred Time",
            [
                "09:00 AM", "10:00 AM", "11:00 AM",
                "12:00 PM", "02:00 PM", "03:00 PM",
                "04:00 PM", "05:00 PM"
            ]
        )

        notes = st.text_area("Additional Notes (optional)")

        submit = st.form_submit_button("✅ Confirm Appointment")

    # -------------------------------
    # Save Appointment
    # -------------------------------
    if submit:
        if not name.strip():
            st.error("Please enter your name.")
            return

        cursor.execute("""
        INSERT INTO appointments
        (patient_name, age, gender, height, weight, issue, appointment_date, appointment_time, notes, doctor)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            name, age, gender, height, weight,
            issue, str(appointment_date), appointment_time,
            notes, doctor
        ))
        conn.commit()

        st.success("🎉 Appointment booked successfully!")

        st.markdown("### 📌 Appointment Summary")
        st.write(f"**Patient:** {name}")
        st.write(f"**Doctor:** {doctor}")
        st.write(f"**Issue:** {issue}")
        st.write(f"**Date:** {appointment_date}")
        st.write(f"**Time:** {appointment_time}")

        st.info("Doctor will contact you shortly.")

