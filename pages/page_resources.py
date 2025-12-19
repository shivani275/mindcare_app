# file: pages/page_resources.py
import streamlit as st
import app_config as config

def show(navigate):
    # -------------------------------
    # Page Title
    # -------------------------------
    st.markdown("<h1 style='color:#1e3a8a;'>📚 Resources</h1>", unsafe_allow_html=True)

    st.markdown("""
        <div style="background:#f0f4ff;padding:15px 20px;margin:10px 0;
                    border-radius:12px;box-shadow:0px 2px 8px rgba(0,0,0,0.05);">
            A curated list of trusted mental health resources to guide you on your wellness journey.
        </div>
    """, unsafe_allow_html=True)

    # -------------------------------
    # Resource Cards
    # -------------------------------
    resources = [
        {
            "title": "🧠 National Mental Health Programme (India)",
            "link": "https://main.mohfw.gov.in/major-programmes/other-national-health-programmes/national-mental-health-programme",
            "desc": "Government initiative to provide comprehensive mental health services."
        },
        {
            "title": "📞 NIMHANS Helpline",
            "link": "http://nimhans.ac.in/helpline",
            "desc": "24x7 mental health support helpline run by NIMHANS."
        },
        {
            "title": "🌐 WHO Mental Health Resources",
            "link": "https://www.who.int/health-topics/mental-health",
            "desc": "Global mental health insights, guides, and research from WHO."
        },
        {
            "title": "📱 iCall – Mental Health Helpline",
            "link": "https://icallhelpline.org/",
            "desc": "Free professional counselling and support via phone and email."
        },
    ]

    for res in resources:
        st.markdown(f"""
        <div style="background:#ffffffdd;padding:15px 20px;margin:10px 0;
                    border-radius:12px;box-shadow:0px 4px 12px rgba(0,0,0,0.08);">
            <h3 style="margin:0;color:#1e3a8a;">{res['title']}</h3>
            <p style="margin:5px 0;color:#374151;font-size:0.95rem;">{res['desc']}</p>
            <a href="{res['link']}" target="_blank" style="color:#2563eb;font-weight:500;text-decoration:none;">
                🔗 Visit Resource
            </a>
        </div>
        """, unsafe_allow_html=True)

    # -------------------------------
    # Disclaimer
    # -------------------------------
    st.markdown("""
        <div style="background:#fff7ed;padding:12px 18px;margin-top:20px;
                    border-left:6px solid #f97316;border-radius:8px;">
            ⚠️ These resources are external links. Please verify credibility before use.
        </div>
    """, unsafe_allow_html=True)

    # -------------------------------
    # Back Button
    # -------------------------------
    if st.button("🏠 Back to Home"):
        navigate("home")