import asyncio
import logging
import sys
from datetime import datetime
from config.settings import Settings
from src.telegram_tracker import TelegramTracker
from src.google_sheets import GoogleSheetsHandler

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("logs/tracker.log"),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

class TrackerBot:
    def __init__(self):
        self.settings = Settings()
        self.tracker = None
        self.sheets_handler = None
        self.tracked_users = set()
        
    async def initialize(self):
        """Initialize all components"""
        logger.info("Initializing Telegram Tracker Bot...")
        
        # Initialize Google Sheets
        self.sheets_handler = GoogleSheetsHandler(
            self.settings.GOOGLE_CREDENTIALS_PATH,
            self.settings.GOOGLE_SHEETS_ID
        )
        
        if not self.sheets_handler.authenticate():
            logger.error("Failed to authenticate with Google Sheets. Exiting...")
            sys.exit(1)
        
        # Initialize Telegram Tracker
        self.tracker = TelegramTracker(
            self.settings.API_ID,
            self.settings.API_HASH,
            self.settings.PHONE_NUMBER
        )
        
        await self.tracker.start()
        logger.info("Bot initialized successfully")
    
    async def sync_existing_members(self, channel_username):
        """Sync existing members to Google Sheets"""
        logger.info(f"Syncing existing members from {channel_username}...")
        
        members = await self.tracker.get_new_members(channel_username)
        
        for member in members:
            user_key = f"{member['user_id']}_{channel_username}"
            
            if user_key not in self.tracked_users:
                exists, row_num = self.sheets_handler.check_user_exists(
                    member["user_id"], channel_username
                )
                
                if not exists:
                    self.sheets_handler.add_user(member)
                    self.tracked_users.add(user_key)
                    logger.info(f"Synced user: {member.get('username', member['user_id'])}")
                else:
                    logger.info(f"User already exists: {member.get('username', member['user_id'])}")
        
        logger.info(f"Finished syncing {len(members)} members from {channel_username}")
    
    async def on_new_member(self, user_data):
        """Callback for new member detection"""
        user_key = f"{user_data['user_id']}_{user_data['channel']}"
        
        if user_key not in self.tracked_users:
            exists, row_num = self.sheets_handler.check_user_exists(
                user_data["user_id"], user_data["channel"]
            )
            
            if not exists:
                self.sheets_handler.add_user(user_data)
                self.tracked_users.add(user_key)
                logger.info(f"New user added to sheet: {user_data.get('username', user_data['user_id'])}")
            else:
                logger.info(f"User already in sheet: {user_data.get('username', user_data['user_id'])}")
    
    async def run(self):
        """Main run loop"""
        try:
            await self.initialize()
            
            # Sync existing members for each tracked channel
            for channel in self.settings.TRACKED_CHANNELS:
                if channel:
                    # Initial sync
                    await self.sync_existing_members(channel)
                    
                    # Start monitoring for real-time updates
                    await self.tracker.monitor_channel(channel, self.on_new_member)
            
            logger.info("Bot is running. Press Ctrl+C to stop.")
            
            # Keep the bot running
            while True:
                await asyncio.sleep(self.settings.CHECK_INTERVAL)
                
                # Periodic sync (in case we missed real-time events)
                for channel in self.settings.TRACKED_CHANNELS:
                    if channel:
                        await self.sync_existing_members(channel)
                        
        except KeyboardInterrupt:
            logger.info("Received shutdown signal...")
        except Exception as e:
            logger.error(f"Error in main loop: {e}")
        finally:
            if self.tracker:
                await self.tracker.stop()
            logger.info("Bot stopped")

def main():
    bot = TrackerBot()
    
    # Run the bot
    asyncio.run(bot.run())

if __name__ == "__main__":
    main()