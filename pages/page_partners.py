import streamlit as st

def show(navigate):
    st.markdown("<h1 style='color:#1e3a8a;'>🤝 For Partners</h1>", unsafe_allow_html=True)

    st.markdown("""
        <div style="background:#f0f4ff;padding:20px 25px;margin:20px 0;
                    border-radius:12px;box-shadow:0px 2px 8px rgba(0,0,0,0.05);">
            <p>Information for partners and collaborators:</p>
            <ul>
                <li>Learn about partnership programs</li>
                <li>Collaborate with our mental health experts</li>
                <li>Access partner resources</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

    if st.button("🏠 Back to Home"):
        navigate("home")