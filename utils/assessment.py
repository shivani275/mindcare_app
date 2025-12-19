import streamlit as st

def show(navigate):
    # 🚨 Redirect to login if not logged in
    if not st.session_state.get("logged_in"):
        st.session_state["page"] = "login"
        st.rerun()
        return

    st.title("📝 Free Mental Health Assessment")
    st.write("Answer a few questions to get a quick insight into your mental well-being.")

    # Example questions
    q1 = st.radio("1️⃣ How often do you feel anxious?", 
                  ["Never", "Sometimes", "Often", "Almost Always"])

    q2 = st.radio("2️⃣ How is your sleep quality?", 
                  ["Excellent", "Good", "Poor", "Very Poor"])

    q3 = st.radio("3️⃣ Do you often feel low or depressed?", 
                  ["Never", "Sometimes", "Often", "Almost Always"])

    if st.button("Submit Assessment"):
        st.success("✅ Thank you for completing the assessment!")
        st.write("👉 A detailed AI-powered report will be available soon.")
