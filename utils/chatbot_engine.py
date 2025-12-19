import openai
import random
import streamlit as st
import app_config as config  # use ONE config file only

# -------------------------------
# Initialize OpenAI API
# -------------------------------
openai.api_key = config.OPENAI_API_KEY

# -------------------------------
# Predefined rule-based responses
# -------------------------------
RULE_RESPONSES = {
    "greeting": {
        "keywords": ["hello", "hi", "hey", "good morning", "good evening"],
        "responses": ["Hello 👋 How are you feeling today?"]
    },
    "sad": {
        "keywords": ["sad", "depressed", "down", "unhappy", "lonely"],
        "responses": ["I'm really sorry you're feeling this way 💙. Do you want to share what's on your mind?"]
    },
    "happy": {
        "keywords": ["happy", "joy", "excited", "great", "good"],
        "responses": ["That's wonderful! 🎉 What made you feel this way?"]
    },
    "anxious": {
        "keywords": ["anxious", "stressed", "worried", "nervous", "panic"],
        "responses": ["That sounds overwhelming 😔. Taking deep breaths can help. Do you want a relaxation tip?"]
    },
    "angry": {
        "keywords": ["angry", "mad", "frustrated", "upset"],
        "responses": ["It’s okay to feel angry 😡. Talking about it might help. Do you want to share what happened?"]
    },
    "sleep": {
        "keywords": ["sleep", "tired", "insomnia"],
        "responses": ["Sleep is so important 😴. Have you tried a calming bedtime routine?"]
    },
    "thanks": {
        "keywords": ["thanks", "thank you", "thx"],
        "responses": ["You're welcome 💙. I'm always here to listen."]
    }
}

FALLBACK_RESPONSES = [
    "I'm here for you 💙. Tell me more.",
    "That sounds tough. How are you feeling right now?",
    "I understand. Let's work through this together.",
    "Remember, it's okay to take breaks and care for yourself."
]

# -------------------------------
# Chatbot Response Function
# -------------------------------
def get_bot_response(user_input: str) -> str:
    user_input_lower = user_input.lower()

    # Rule-based responses
    for category in RULE_RESPONSES.values():
        if any(keyword in user_input_lower for keyword in category["keywords"]):
            return random.choice(category["responses"])

    # OpenAI fallback
    try:
        response = openai.ChatCompletion.create(
            model=config.CHAT_MODEL,  # e.g. "gpt-3.5-turbo"
            messages=[
                {"role": "system", "content": "You are a helpful and empathetic mental health assistant."},
                {"role": "user", "content": user_input}
            ],
            max_tokens=config.MAX_TOKENS,
            temperature=config.TEMPERATURE
        )

        return response["choices"][0]["message"]["content"].strip()

    except Exception as e:
        if getattr(config, "DEBUG_MODE", False):
            st.sidebar.error(f"⚠️ Chatbot engine error: {e}")
        return random.choice(FALLBACK_RESPONSES)
