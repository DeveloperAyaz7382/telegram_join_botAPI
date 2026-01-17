import asyncio
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import TrackerBot

async def test_single_channel():
    """Test the bot with a single channel"""
    print("🚀 Starting Telegram Tracker Test...")
    
    bot = TrackerBot()
    
    # Override settings for test
    bot.settings.TRACKED_CHANNELS = ["telegram"]  # Test with @telegram
    
    await bot.initialize()
    
    print("📊 Testing member retrieval...")
    members = await bot.tracker.get_new_members("telegram")
    
    print(f"✅ Found {len(members)} members")
    
    if members:
        print("\n📋 Sample member data:")
        sample = members[0]
        for key, value in sample.items():
            print(f"  {key}: {value}")
    
    await bot.tracker.stop()
    print("\n✅ Test completed successfully!")

if __name__ == "__main__":
    asyncio.run(test_single_channel())