import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Google Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Telegram bot configuration
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# Candidate profile resume path (relative to project root)
RESUME_PATH = os.getenv("RESUME_PATH", "resume.pdf")

# Job preferences
PREFERRED_LOCATIONS = os.getenv("PREFERRED_LOCATIONS", "India").split(",")
PREFERRED_WORK_MODES = os.getenv("PREFERRED_WORK_MODES", "remote,hyderabad").split(",")

# Scheduler settings
SCHEDULER_INTERVAL_HOURS = int(os.getenv("SCHEDULER_INTERVAL_HOURS", "3"))