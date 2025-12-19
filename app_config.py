# app_config.py
import os
from dotenv import load_dotenv

# Load all environment variables from .env
load_dotenv()

# 🔑 API Keys
OPENAI_API_KEY = "sk-xxxxxxxxxxxxxxxxxxxx"


# Model Configs
# -------------------------------
CHAT_MODEL = "gpt-4o-mini"  # fallback could be "gpt-3.5-turbo"
MAX_TOKENS = 150
TEMPERATURE = 0.7

# Debug Mode
# -------------------------------
DEBUG_MODE = True   # Set False in production

# -------------------------------
# App Basic Info
# -------------------------------
APP_NAME = "MindCare"
APP_ICON = "🌿"

# -------------------------------
# API Keys / Endpoints
# -------------------------------
VAPI_KEY = "your_vapi_key_here"          # Add your actual API key
VAPI_BASE_URL = "https://vapi.voiceapi.io" # Add base URL if needed

# file: app_config.py

OPENAI_API_KEY = "your_openai_api_key_here"

# -------------------------------
# Other configurations
# -------------------------------
DEFAULT_LANGUAGE = "en"
DB_NAME = "users.db"           # SQLite database file

# -------------------------------
# Theme Colors
# -------------------------------
PRIMARY_COLOR = "#1e3a8a"      # Dark Blue
SECONDARY_COLOR = "#374151"    # Grayish text
ACCENT_COLOR = "#6366f1"       # Optional accent

# -------------------------------
# Map Settings
# -------------------------------
MAP_CENTER = [20.5937, 78.9629]
MAP_ZOOM = 5
MAP_WIDTH = "100%"
MAP_HEIGHT = 500
PSYCHIATRISTS_CSV = "psychiatrists.csv"  # Path to your CSV

# Example psychiatrist locations
PSYCHIATRISTS = [
    {"name": "Dr. A", "lat": 19.0760, "lon": 72.8777},
    {"name": "Dr. B", "lat": 28.6139, "lon": 77.2090},
]
