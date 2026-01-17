from telethon import TelegramClient, events
from telethon.tl.functions.channels import GetParticipantsRequest
from telethon.tl.types import ChannelParticipantsRecent, ChannelParticipant
from telethon.tl.types import User
import asyncio
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class TelegramTracker:
    def __init__(self, api_id, api_hash, phone_number):
        self.api_id = api_id
        self.api_hash = api_hash
        self.phone_number = phone_number
        self.client = None
        self.tracked_channels = {}
        
    async def start(self):
        """Start the Telegram client"""
        self.client = TelegramClient(
            'session_name', 
            self.api_id, 
            self.api_hash
        )
        
        await self.client.start(phone=self.phone_number)
        logger.info("Telegram client started successfully")
        
    async def get_channel_info(self, channel_username):
        """Get information about a channel"""
        try:
            entity = await self.client.get_entity(channel_username)
            return entity
        except Exception as e:
            logger.error(f"Failed to get channel info for {channel_username}: {e}")
            return None
    
    async def get_new_members(self, channel_username, last_checked=None):
        """Get new members who joined via invite links"""
        try:
            channel = await self.client.get_entity(channel_username)
            
            # Get all participants
            participants = await self.client(GetParticipantsRequest(
                channel=channel,
                filter=ChannelParticipantsRecent(),
                offset=0,
                limit=100,
                hash=0
            ))
            
            new_members = []
            for participant in participants.participants:
                if isinstance(participant, ChannelParticipant):
                    user = await self.client.get_entity(participant.user_id)
                    
                    # Create user data dictionary
                    user_data = {
                        "user_id": user.id,
                        "username": user.username if user.username else "",
                        "first_name": user.first_name if user.first_name else "",
                        "last_name": user.last_name if user.last_name else "",
                        "phone": user.phone if user.phone else "",
                        "join_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "channel": channel_username,
                        "invite_link": f"https://t.me/{channel_username}",
                        "notes": "Joined via public link"
                    }
                    
                    new_members.append(user_data)
            
            return new_members
            
        except Exception as e:
            logger.error(f"Error getting members from {channel_username}: {e}")
            return []
    
    async def monitor_channel(self, channel_username, callback):
        """Monitor a channel for new members"""
        @self.client.on(events.ChatAction)
        async def handler(event):
            try:
                # Check if it's a user join event
                if event.user_joined or event.user_added:
                    channel = await event.get_chat()
                    
                    # Get user info
                    user = await event.get_user()
                    
                    user_data = {
                        "user_id": user.id,
                        "username": user.username if user.username else "",
                        "first_name": user.first_name if user.first_name else "",
                        "last_name": user.last_name if user.last_name else "",
                        "phone": user.phone if user.phone else "",
                        "join_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "channel": channel_username,
                        "invite_link": f"https://t.me/{channel_username}",
                        "notes": "Real-time join detected"
                    }
                    
                    # Call callback with user data
                    await callback(user_data)
                    logger.info(f"New user detected in {channel_username}: {user.username or user.id}")
                    
            except Exception as e:
                logger.error(f"Error in event handler: {e}")
        
        logger.info(f"Started monitoring {channel_username}")
    
    async def stop(self):
        """Stop the Telegram client"""
        await self.client.disconnect()
        logger.info("Telegram client stopped")