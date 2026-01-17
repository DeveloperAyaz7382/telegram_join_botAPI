import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # Telegram
    API_ID = int(os.getenv("API_ID", 0))
    API_HASH = os.getenv("API_HASH", "")
    PHONE_NUMBER = os.getenv("PHONE_NUMBER", "")
    
    # Google Sheets
    GOOGLE_SHEETS_ID = os.getenv("GOOGLE_SHEETS_ID", "")
    GOOGLE_CREDENTIALS_PATH = os.getenv("GOOGLE_CREDENTIALS_PATH", "config/credentials.json")
    
    # Tracking
    TRACKED_CHANNELS = [channel.strip() for channel in os.getenv("TRACKED_CHANNELS", "").split(",") if channel.strip()]
    CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", 300))
    
    # Logging
    LOG_FILE = "logs/tracker.log"