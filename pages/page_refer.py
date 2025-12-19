import streamlit as st
import sqlite3

def show(navigate):
    st.title("📨 Refer a Patient")
    st.markdown("Use this form to refer a patient to **MindCare** for further support.")

    # Form fields
    name = st.text_input("Patient Name")
    email = st.text_input("Patient Email")
    phone = st.text_input("Patient Phone")
    notes = st.text_area("Additional Information")

    # Create referrals table if not exists
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS referrals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            phone TEXT,
            notes TEXT
        )
    """)
    conn.commit()

    # Submit referral
    if st.button("Submit Referral"):
        if not name or not email or not phone:
            st.warning("⚠️ Please fill in all required fields.")
        else:
            cursor.execute("""
                INSERT INTO referrals (name, email, phone, notes)
                VALUES (?, ?, ?, ?)
            """, (name, email, phone, notes))
            conn.commit()
            st.success(f"✅ Patient **{name}** has been referred successfully!")

    conn.close()

    # Back button
    if st.button("🏠 Back to Home"):
        navigate("home")