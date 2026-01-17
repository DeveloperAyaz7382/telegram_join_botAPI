import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class GoogleSheetsHandler:
    def __init__(self, credentials_path, sheet_id):
        self.credentials_path = credentials_path
        self.sheet_id = sheet_id
        self.client = None
        self.sheet = None
        
    def authenticate(self):
        """Authenticate with Google Sheets API"""
        try:
            scope = ["https://spreadsheets.google.com/feeds",
                    "https://www.googleapis.com/auth/spreadsheets",
                    "https://www.googleapis.com/auth/drive.file",
                    "https://www.googleapis.com/auth/drive"]
            
            credentials = Credentials.from_service_account_file(
                self.credentials_path, scopes=scope
            )
            
            self.client = gspread.authorize(credentials)
            self.sheet = self.client.open_by_key(self.sheet_id).sheet1
            
            # Initialize headers if sheet is empty
            if not self.sheet.get_all_values():
                headers = ["Username", "User ID", "First Name", "Last Name", 
                          "Phone", "Join Date", "Channel", "Invite Link", "Notes"]
                self.sheet.append_row(headers)
            
            logger.info("Successfully connected to Google Sheets")
            return True
            
        except Exception as e:
            logger.error(f"Google Sheets authentication failed: {e}")
            return False
    
    def add_user(self, user_data):
        """Add user data to Google Sheets"""
        try:
            row = [
                user_data.get("username", ""),
                str(user_data.get("user_id", "")),
                user_data.get("first_name", ""),
                user_data.get("last_name", ""),
                user_data.get("phone", ""),
                user_data.get("join_date", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
                user_data.get("channel", ""),
                user_data.get("invite_link", ""),
                user_data.get("notes", "")
            ]
            
            self.sheet.append_row(row)
            logger.info(f"Added user {user_data.get('username', user_data.get('user_id'))} to Google Sheets")
            return True
            
        except Exception as e:
            logger.error(f"Failed to add user to Google Sheets: {e}")
            return False
    
    def check_user_exists(self, user_id, channel):
        """Check if user already exists in the sheet"""
        try:
            all_values = self.sheet.get_all_values()
            for i, row in enumerate(all_values[1:], start=2):  # Skip header
                if row[1] == str(user_id) and row[6] == channel:
                    return True, i
            return False, None
        except Exception as e:
            logger.error(f"Error checking user existence: {e}")
            return False, None