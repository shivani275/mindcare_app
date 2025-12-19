# file: pages/page_home.py
import streamlit as st

st.set_page_config(page_title="MindCare", page_icon="🌿", layout="wide")

def show(navigate):
    # -------------------------------
    # SAFE SESSION STATE INIT
    # -------------------------------
    if "page" not in st.session_state:
        st.session_state.page = "home"

    # -------------------------------
    # CSS STYLES
    # -------------------------------
    st.markdown("""
    <style>
    /* App background */
    .stApp {
        font-family: 'Poppins', sans-serif;
        background-image: url('https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=1650&q=80');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }

    /* Horizontal Navbar */
    .top-nav {
        display: flex;
        justify-content: center;
        gap: 20px;
        padding: 15px;
        background: rgba(255, 255, 255, 0.85);
        border-radius: 14px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        margin-bottom: 40px;
    }

    /* Hero section */
    .hero {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        padding: 50px 30px;
        background: rgba(255,255,255,0.85);
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.15);
    }

    .hero-text {
        max-width: 55%;
    }

    .hero-text h1 {
        font-size: 3rem;
        color: #1e3a8a;
        font-weight: 700;
        margin-bottom: 20px;
    }

    .hero-text p {
        font-size: 1.2rem;
        color: #374151;
    }

    .hero-img img {
        border-radius: 18px;
        max-width: 420px;
        width: 100%;
    }

    /* Quick cards */
    .quick-title {
        text-align: center;
        margin-top: 60px;
        color: white;
        font-size: 2rem;
        font-weight: 600;
    }

    .card {
        text-align: center;
        padding: 25px;
        background: rgba(255,255,255,0.9);
        border-radius: 18px;
        box-shadow: 0 6px 20px rgba(0,0,0,0.15);
        transition: transform 0.3s;
    }

    .card:hover {
        transform: translateY(-6px);
    }

    .footer {
        text-align: center;
        color: #e5e7eb;
        margin: 70px 0 30px;
        font-size: 0.9rem;
    }

    @media (max-width: 768px) {
        .hero {
            flex-direction: column;
            text-align: center;
        }
        .hero-text {
            max-width: 100%;
        }
    }
    </style>
    """, unsafe_allow_html=True)

    # -------------------------------
    # HORIZONTAL NAVBAR ONLY
    # -------------------------------
    nav_items = [
        ("🏠 Home", "home"),
        ("🧑‍⚕️ Appointment", "doctor"),
        ("👤 Profile", "profile"),
        ("📚 Resources", "resources"),
        ("📝 Assessment", "self_assessment"),
    ]

    st.markdown('<div class="top-nav">', unsafe_allow_html=True)
    cols = st.columns(len(nav_items))
    for col, (label, page) in zip(cols, nav_items):
        if col.button(label, key=f"nav_{page}"):
            navigate(page)
    st.markdown('</div>', unsafe_allow_html=True)

    # -------------------------------
    # HERO SECTION
    # -------------------------------
    st.markdown("""
    <div class="hero">
        <div class="hero-text">
            <h1>🌿 Life-changing mental health care</h1>
            <p>
                AI-powered insights, emotional support, and professional care —
                all designed to help you feel better, every day.
            </p>
        </div>
        <div class="hero-img">
            <img src="https://images.unsplash.com/photo-1516302350523-f7f2f7d4c4f3?auto=format&fit=crop&w=800&q=80">
        </div>
    </div>
    """, unsafe_allow_html=True)

    # -------------------------------
    # QUICK ACCESS CARDS
    # -------------------------------
    st.markdown('<div class="quick-title">✨ Quick Access</div>', unsafe_allow_html=True)

    options = [
        ("🧑‍⚕️ Find Psychiatrist", "psychiatrist_map", "https://cdn-icons-png.flaticon.com/512/2965/2965567.png"),
        ("💬 AI Chatbot", "chatbot", "https://cdn-icons-png.flaticon.com/512/4712/4712023.png"),
        ("📸 Emotion Detection", "emotion", "https://cdn-icons-png.flaticon.com/512/2910/2910763.png"),
    ]

    cols = st.columns(3)
    for col, (title, page, img) in zip(cols, options):
        with col:
            st.image(img, width=80)
            if st.button(title, key=f"card_{page}"):
                navigate(page)

    # -------------------------------
    # FOOTER
    # -------------------------------
    st.markdown("""
    <div class="footer">
        © 2025 MindCare | Made with 💙 for your mental wellness
    </div>
    """, unsafe_allow_html=True)
