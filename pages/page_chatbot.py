import streamlit as st
from utils.chatbot_engine import get_bot_response
import app_config as config
import sounddevice as sd
import soundfile as sf
import requests
import os
from utils.database import add_patient, get_doctors

# -------------------------------
# Add test patient only once per session
# -------------------------------
if "db_initialized" not in st.session_state:
    add_patient("Shivani", 25, "9998887777")
    st.session_state.db_initialized = True

# Fetch doctors (can be used elsewhere in the page)
doctors = get_doctors()

def show(navigate=None):
    if navigate is None:
        navigate = lambda x: None  # fallback

    # -------------------------------
    # Top Navigation / Back to Home
    # -------------------------------
    nav_col1, nav_col2 = st.columns([9, 1])
    with nav_col2:
        st.markdown("""
            <style>
            div.stButton > button:first-child {
                background-color: #1e3a8a;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 6px 14px;
                cursor: pointer;
                transition: 0.3s;
                font-size: 0.9rem;
            }
            div.stButton > button:first-child:hover {
                background-color: #374151;
            }
            </style>
        """, unsafe_allow_html=True)

        if st.button("🏠 Home", key="back_home_internal"):
            navigate("home")
            st.stop()

    # -------------------------------
    # Page Content
    # -------------------------------
    st.markdown("<h1 style='color:#1e3a8a;'>💬 AI Assistant</h1>", unsafe_allow_html=True)
    st.markdown("Type or speak your message, and our AI assistant will respond.")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {"sender": "Bot", "message": "Hello 👋 I'm your MindCare assistant. How are you feeling today?"}
        ]

    chat_container = st.container()

    # -------------------------------
    # Voice Recording Function
    # -------------------------------
    def record_audio(duration=5, fs=44100):
        try:
            st.info(f"🎙️ Recording for {duration} seconds...")
            audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
            sd.wait()
            filename = "user_audio.wav"
            sf.write(filename, audio, fs)
            st.success("✅ Recording complete!")
            return filename
        except Exception as e:
            st.error(f"Recording failed: {e}")
            return None

    # -------------------------------
    # Voice to Text
    # -------------------------------
    def voice_to_text(file_path):
        if not file_path or not os.path.exists(file_path):
            return ""
        url = f"{config.VAPI_BASE_URL}/speech-to-text"
        headers = {"Authorization": f"Bearer {config.VAPI_KEY}"}
        try:
            with open(file_path, "rb") as f:
                files = {"file": f}
                response = requests.post(url, headers=headers, files=files, verify=False, timeout=15)
            result = response.json()
            return result.get("text", "")
        except Exception as e:
            st.error(f"Voice-to-text error: {e}")
            return ""

    # -------------------------------
    # Text to Voice
    # -------------------------------
    def text_to_voice(text, output_file="bot_response.wav"):
        url = f"{config.VAPI_BASE_URL}/text-to-speech"
        headers = {"Authorization": f"Bearer {config.VAPI_KEY}"}
        data = {"text": text, "voice": "female", "format": "wav"}
        try:
            response = requests.post(url, headers=headers, json=data, verify=False, timeout=15)
            if response.status_code == 200:
                with open(output_file, "wb") as f:
                    f.write(response.content)
                return output_file
            else:
                st.warning("⚠️ Could not generate voice response")
                return None
        except Exception as e:
            st.error(f"Text-to-voice error: {e}")
            return None

    # -------------------------------
    # Quick Mood Selector
    # -------------------------------
    st.subheader("🌟 Quick Mood Selector")
    col_m1, col_m2, col_m3, col_m4, col_m5, col_clear = st.columns([1, 1, 1, 1, 1, 1])

    mood_map = {
        "😊 Happy": "I am feeling happy",
        "😔 Sad": "I am feeling sad",
        "😡 Angry": "I am feeling angry",
        "😰 Anxious": "I am feeling anxious",
        "😴 Tired": "I am feeling tired",
    }

    user_input = ""

    if col_m1.button("😊 Happy"): user_input = mood_map["😊 Happy"]
    if col_m2.button("😔 Sad"): user_input = mood_map["😔 Sad"]
    if col_m3.button("😡 Angry"): user_input = mood_map["😡 Angry"]
    if col_m4.button("😰 Anxious"): user_input = mood_map["😰 Anxious"]
    if col_m5.button("😴 Tired"): user_input = mood_map["😴 Tired"]

    if col_clear.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

    # -------------------------------
    # Input Section (Text + Voice)
    # -------------------------------
    col1, col2 = st.columns([4, 1])
    with col1:
        typed_input = st.text_input("Type your message here:")
    with col2:
        if st.button("🎤"):
            audio_file = record_audio()
            if audio_file:
                typed_input = voice_to_text(audio_file)
                if typed_input:
                    user_input = typed_input
                    st.session_state.chat_history.append({"sender": "You (voice)", "message": user_input})
                    with st.spinner("🤖 Thinking..."):
                        response = get_bot_response(user_input)
                    st.session_state.chat_history.append({"sender": "Bot", "message": response})
                    bot_audio_file = text_to_voice(response)
                    if bot_audio_file:
                        st.audio(bot_audio_file, format="audio/wav")

    if typed_input and not user_input:
        user_input = typed_input

    # -------------------------------
    # Send Button
    # -------------------------------
    if st.button("Send") and user_input.strip():
        st.session_state.chat_history.append({"sender": "You", "message": user_input})
        with st.spinner("🤖 Thinking..."):
            response = get_bot_response(user_input)
        st.session_state.chat_history.append({"sender": "Bot", "message": response})
        bot_audio_file = text_to_voice(response)
        if bot_audio_file:
            st.audio(bot_audio_file, format="audio/wav")

    # -------------------------------
    # Display Chat History
    # -------------------------------
    with chat_container:
        for chat in st.session_state.chat_history:
            sender = chat["sender"]
            message = chat["message"]

            bubble_style = """
                padding: 10px;
                margin: 8px 0;
                border-radius: 10px;
                display: inline-block;
                max-width: 80%;
                word-wrap: break-word;
            """

            if "You" in sender:
                st.markdown(
                    f'''<div style="text-align: right; background-color: #DCF8C6; {bubble_style}">
                        <b>{sender}:</b> {message}</div>''',
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    f'''<div style="text-align: left; background-color: #F1F0F0; {bubble_style}">
                        <b>🤖 Bot:</b> {message}</div>''',
                    unsafe_allow_html=True
                )