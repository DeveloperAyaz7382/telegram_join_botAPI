Telegram Public Link Joiner Tracker Bot

A powerful bot that tracks users joining Telegram channels via public invite links and exports their data to Google Sheets in real-time.

📋 Features
Real-time Tracking: Monitor Telegram channels for new members joining via public links

Google Sheets Integration: Automatically export user data to Google Sheets

Batch Processing: Sync existing channel members on startup

Duplicate Prevention: Smart checking to avoid duplicate entries

Detailed Logging: Comprehensive logging for debugging and monitoring

Multi-channel Support: Track multiple channels simultaneously

🏗️ Project Structure
text
telegram-tracker/
├── config/                 # Configuration files
│   ├── __init__.py
│   ├── settings.py        # Application settings
│   └── credentials.json   # Google Sheets API credentials
├── src/                   # Source code
│   ├── __init__.py
│   ├── telegram_tracker.py # Telegram tracking logic
│   ├── google_sheets.py   # Google Sheets integration
│   └── utils.py          # Utility functions
├── logs/                  # Log files directory
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables
├── .env.example          # Environment template
├── main.py              # Main application entry point
├── test_bot.py          # Test script
└── README.md            # This file
🚀 Quick Start
Prerequisites
Python 3.8 or higher

Telegram account with phone number

Google Cloud account

Google Sheets document

Step 1: Clone and Setup
bash
# Clone or create project directory
mkdir telegram-tracker
cd telegram-tracker

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

Step 2: Install Dependencies
bash
pip install -r requirements.txt

# Install with the corrected requirements
pip install telethon==1.42.0 gspread==6.0.2 python-dotenv==1.0.0 pandas==2.2.0


Step 3: Configure Telegram API
Go to https://my.telegram.org

Log in with your phone number

Click on "API Development Tools"

Create a new application

Note down your API_ID and API_HASH

Step 4: Setup Google Sheets API
Go to Google Cloud Console

Create a new project or select existing one

Enable "Google Sheets API"

Go to "Credentials" → "Create Credentials" → "Service Account"

Create service account with "Editor" role

Download JSON credentials as config/credentials.json

Create a new Google Sheet

Share the sheet with the service account email (found in credentials file)

Step 5: Configuration
Copy the example environment file and update it:

bash
cp .env.example .env
Edit .env with your details:

env
# Telegram API Credentials
API_ID=1234567
API_HASH=your_telegram_api_hash_here
PHONE_NUMBER=+1234567890

# Google Sheets Configuration
GOOGLE_SHEETS_ID=your_google_sheet_id_here
GOOGLE_CREDENTIALS_PATH=config/credentials.json

# Tracking Configuration
TRACKED_CHANNELS=channel1_username,channel2_username
CHECK_INTERVAL=300
Step 6: Place Google Credentials
Move your downloaded Google credentials file to:

text
config/credentials.json
🏃 Running the Bot
Test the Setup
bash
python test_bot.py
This will test the basic functionality with a sample channel.

Run the Main Bot
bash
python main.py
The bot will:

Authenticate with Telegram and Google Sheets

Sync existing members from tracked channels

Start monitoring for new members in real-time

Periodically check for new members (configurable interval)

📊 Google Sheets Output
The bot creates a sheet with the following columns:

Column	Description	Example
Username	Telegram username	@john_doe
User ID	Unique Telegram ID	123456789
First Name	User's first name	John
Last Name	User's last name	Doe
Phone	Phone number (if available)	+1234567890
Join Date	Date and time of joining	2024-01-15 10:30:45
Channel	Source channel username	test_channel
Invite Link	Public invite link	https://t.me/test_channel
Notes	Additional information	Joined via public link
⚙️ Configuration Options
Environment Variables
Variable	Description	Default
API_ID	Telegram API ID	Required
API_HASH	Telegram API Hash	Required
PHONE_NUMBER	Your phone number	Required
GOOGLE_SHEETS_ID	Google Sheet ID	Required
TRACKED_CHANNELS	Comma-separated channel usernames	Required
CHECK_INTERVAL	Sync interval in seconds	300
LOG_LEVEL	Logging level (DEBUG, INFO, WARNING, ERROR)	INFO
Adding Channels to Track
Edit the TRACKED_CHANNELS variable in .env:

env
TRACKED_CHANNELS=telegram,github,technews
Adjusting Check Interval
env
# Check every 5 minutes
CHECK_INTERVAL=300

# Check every 10 minutes
CHECK_INTERVAL=600
🔧 Advanced Usage
Customizing Data Collection
Edit src/telegram_tracker.py to modify what data is collected:

python
# Add custom fields
user_data = {
    "user_id": user.id,
    "username": user.username,
    # Add more fields as needed
}
Multiple Google Sheets
Modify src/google_sheets.py to support multiple sheets:

python
def __init__(self, credentials_path, sheet_ids):
    self.sheets = {}
    for name, sheet_id in sheet_ids.items():
        self.sheets[name] = self.client.open_by_key(sheet_id).sheet1
Database Integration
For larger-scale tracking, consider adding database support:

python
# Add to requirements.txt
# psycopg2-binary  # For PostgreSQL
# mysql-connector-python  # For MySQL
🐛 Troubleshooting
Common Issues
"ApiIdInvalidError"

Ensure your API_ID and API_HASH are correct

Regenerate them if needed

"FloodWaitError"

The bot is making too many requests

Increase CHECK_INTERVAL in .env

Google Sheets Permission Denied

Ensure the sheet is shared with service account email

Check the service account has editor permissions

"Channel Not Found"

Verify channel usernames are correct

Ensure you're a member of the channel

Logs
Check logs/tracker.log for detailed error information:

bash
tail -f logs/tracker.log  # Linux/Mac
type logs\tracker.log    # Windows
📝 API Reference
TelegramTracker Class
python
# Initialize
tracker = TelegramTracker(api_id, api_hash, phone_number)

# Methods
await tracker.start()                    # Start Telegram client
await tracker.get_channel_info(username) # Get channel details
await tracker.get_new_members(username)  # Get recent members
await tracker.monitor_channel(username, callback) # Real-time monitoring
await tracker.stop()                     # Stop client
GoogleSheetsHandler Class
python
# Initialize
sheets = GoogleSheetsHandler(credentials_path, sheet_id)

# Methods
sheets.authenticate()                    # Connect to Google Sheets
sheets.add_user(user_data)               # Add user to sheet
sheets.check_user_exists(user_id, channel) # Check for duplicates
🔒 Privacy and Legal Considerations
Important Disclaimers
Telegram Terms of Service: Ensure your usage complies with Telegram's ToS

User Privacy: Only collect publicly available information

GDPR/CCPA: If tracking EU/California users, ensure compliance

Channel Rules: Respect channel-specific rules and admin preferences

Best Practices
Only track public channels

Provide opt-out mechanisms if required

Secure your API credentials

Regularly review and clean collected data

Be transparent about data collection

🤝 Contributing
Fork the repository

Create a feature branch

Commit your changes

Push to the branch

Open a Pull Request

Development Setup
bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/

# Check code style
flake8 src/
📄 License
This project is for educational purposes. Use responsibly and in compliance with all applicable laws and platform terms.

🆘 Support
For issues and questions:

Check the troubleshooting section

Review the logs in logs/tracker.log

Ensure all dependencies are installed

Verify API credentials are correct