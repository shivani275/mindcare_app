# file: pages/page_assessment.py
import streamlit as st
import app_config as config
import pandas as pd

def show(navigate):
    st.title("📝 Self Assessment")

    st.markdown("""
        This quick self-assessment can help you reflect on your current mental well-being.  
        ⚠️ **Note**: This is *not* a diagnosis. Please consult a qualified professional for medical advice.
    """)

    # -------------------------------
    # Initialize session storage
    # -------------------------------
    if "assessment_history" not in st.session_state:
        st.session_state.assessment_history = []

    # -------------------------------
    # Assessment Form
    # -------------------------------
    with st.form("assessment_form"):
        st.markdown("#### Over the last 2 weeks, how often have you been bothered by the following problems?")
        questions = [
            "Little interest or pleasure in doing things",
            "Feeling down, depressed, or hopeless",
            "Trouble falling or staying asleep, or sleeping too much",
            "Feeling tired or having little energy",
            "Poor appetite or overeating",
            "Feeling bad about yourself, or that you are a failure",
            "Trouble concentrating on things",
            "Moving or speaking so slowly that other people noticed, or being fidgety/restless",
            "Thoughts that you would be better off dead, or hurting yourself"
        ]

        options = ["Not at all", "Several days", "More than half the days", "Nearly every day"]

        answers = []
        for idx, q in enumerate(questions):
            answers.append(st.radio(f"{idx+1}. {q}", options, index=0, key=f"assessment_q{idx}"))

        submitted = st.form_submit_button("📝 Submit Assessment")

    # -------------------------------
    # Scoring
    # -------------------------------
    if submitted:
        score_map = {"Not at all": 0, "Several days": 1, "More than half the days": 2, "Nearly every day": 3}
        score = sum(score_map[a] for a in answers)

        # Save to history
        st.session_state.assessment_history.append(
            {"Attempt": len(st.session_state.assessment_history) + 1, "Score": score}
        )
        df = pd.DataFrame(st.session_state.assessment_history)

        st.success(f"✅ Your self-assessment score: **{score} / 27**")

        # Feedback messages
        if score <= 4:
            st.info("Your responses suggest **minimal or no depression symptoms**.")
        elif score <= 9:
            st.warning("Your responses suggest **mild symptoms**. Consider monitoring and using wellness resources.")
        elif score <= 14:
            st.warning("Your responses suggest **moderate symptoms**. Seeking professional guidance may help.")
        elif score <= 19:
            st.error("Your responses suggest **moderately severe symptoms**. It’s recommended to consult a mental health professional.")
        else:
            st.error("⚠️ Your responses suggest **severe symptoms**. Please seek professional help urgently.")

        # -------------------------------
        # Progress Chart
        # -------------------------------
        st.markdown("#### 📊 Your Progress Over Time")
        st.line_chart(df.set_index("Attempt"))

    # -------------------------------
    # Back Button
    # -------------------------------
    if st.button("🏠 Back to Home", key="back_home_assessment"):
        navigate("home")