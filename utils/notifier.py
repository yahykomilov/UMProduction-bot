import os
from dotenv import load_dotenv

load_dotenv()
ADMIN_ID = int(os.getenv("ADMIN_ID"))

async def send_to_admin(bot, message: str):
    await bot.send_message(ADMIN_ID, message, parse_mode="HTML")
