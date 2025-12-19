# file: pages/page_assessment.py
import streamlit as st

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
        if st.button("🧑‍⚕️ Talk to Doctor"):
            navigate("psychiatrist_map")
            st.stop()

    # -------------------------------
    # Page Header
    # -------------------------------
    st.markdown("<h1 style='color:#1e3a8a;'>📝 Mental Health Assessment</h1>", unsafe_allow_html=True)
    st.info("Answer honestly. This is a self-assessment, not a medical diagnosis.")

    # -------------------------------
    # Questions
    # -------------------------------
    questions = {
        "Little interest or pleasure in doing things": 0,
        "Feeling down, depressed, or hopeless": 0,
        "Trouble falling or staying asleep": 0,
        "Feeling tired or having little energy": 0,
        "Feeling nervous, anxious, or on edge": 0,
        "Not being able to stop worrying": 0,
        "Trouble relaxing": 0
    }

    options = {
        "Not at all": 0,
        "Several days": 1,
        "More than half the days": 2,
        "Nearly every day": 3
    }

    score = 0

    for q in questions:
        response = st.radio(
            q,
            options.keys(),
            horizontal=True,
            key=q
        )
        score += options[response]

    # -------------------------------
    # Submit
    # -------------------------------
    if st.button("📊 View Results"):
        st.subheader("🧠 Your Assessment Result")

        if score <= 5:
            st.success("🟢 Low risk. Keep maintaining healthy habits.")
        elif score <= 10:
            st.warning("🟡 Mild symptoms. Consider self-care and monitoring.")
        elif score <= 15:
            st.error("🟠 Moderate symptoms. Professional support is recommended.")
        else:
            st.error("🔴 High risk. Please consult a mental health professional.")

        st.markdown(f"**Total Score:** {score}")

        if score >= 10:
            st.markdown("### 🧑‍⚕️ Next Step")
            if st.button("Find a Psychiatrist"):
                navigate("psychiatrist_map")
                st.stop()
