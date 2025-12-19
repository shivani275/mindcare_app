# file: pages/page_psychiatrist_map.py
import streamlit as st
import pandas as pd

def show(navigate):
    # -------------------------------
    # Navigation
    # -------------------------------
    col1, col2 = st.columns([8, 2])
    with col1:
        if st.button("🏠 Home"):
            navigate("home")
            st.stop()
    with col2:
        if st.button("📝 Assessment"):
            navigate("assessment")
            st.stop()

    # -------------------------------
    # Header
    # -------------------------------
    st.markdown("<h1 style='color:#1e3a8a;'>🗺️ Find a Psychiatrist Near You</h1>", unsafe_allow_html=True)
    st.write("Select a psychiatrist to proceed with booking an appointment.")

    # -------------------------------
    # Dummy Psychiatrist Data
    # -------------------------------
    data = [
        {"name": "Dr. Aarti Sharma", "lat": 19.0760, "lon": 72.8777, "city": "Mumbai"},
        {"name": "Dr. Ramesh Gupta", "lat": 28.6139, "lon": 77.2090, "city": "Delhi"},
        {"name": "Dr. Priya Singh", "lat": 12.9716, "lon": 77.5946, "city": "Bangalore"},
        {"name": "Dr. Sameer Khan", "lat": 13.0827, "lon": 80.2707, "city": "Chennai"},
    ]

    df = pd.DataFrame(data)

    # -------------------------------
    # Map Display
    # -------------------------------
    st.subheader("📍 Nearby Psychiatrists")
    st.map(df.rename(columns={"lat": "latitude", "lon": "longitude"}))

    # -------------------------------
    # Doctor Selection
    # -------------------------------
    st.subheader("🧑‍⚕️ Select a Psychiatrist")

    selected_doctor = st.selectbox(
        "Choose a doctor",
        df["name"].tolist()
    )

    if st.button("📅 Book Appointment"):
        st.session_state.selected_doctor = selected_doctor
        navigate("doctor")
        st.stop()
