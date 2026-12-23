from dotenv import load_dotenv
import os

COMMAND_PREFIX="!"
load_dotenv()
TOKEN = os.getenv("TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))
REMINDER_CHANNEL_ID = int(os.getenv("REMINDER_CHANNEL_ID"))
CREATE_CHANNEL_ID = int(os.getenv("CREATE_CHANNEL_ID"))
DAYS=["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
DATA_FILE = "reminders.json"
SOUND_CHANNEL_ID=int(os.getenv("SOUND_CHANNEL_ID"))
SOUNDS_DIR="./sounds"
VOCAL_SOUND_DELAY_INTERVAL=[30, 450]
SOUNDS_EXTENSIONS=(".mp3", ".wav", ".ogg", ".flac", ".m4a")
TWITCH_SECRET=os.getenv("TWITCH_SECRET")
TWITCH_ID=os.getenv("TWITCH_ID")
TWITCH_CHANNEL=int(os.getenv("TWITCH_CHANNEL"))
GENERAL_CHANNEL_ID=int(os.getenv("GENERAL_CHANNEL_ID"))
PAOLINE_ID=int(os.getenv("PAOLINE_ID", "0"))
OWNER_ID=int(os.getenv("OWNER_ID", "0"))
