# ============================================================
#  Copyright (c) 2025 Purvi Bots
#  Licensed Under The MIT License.
#  Unauthorized Fork, Import, Or Redistribution Without
#  Permission Is Strictly Prohibited & May Lead To Legal Action.
#  If You Fork Or Import This Source, You MUST Give Proper Credit.
#
#  Author  : Im-NotCoder
#  Telegram: @KingxAra | @Purvi_Bots
# ============================================================

import os, asyncio, time, logging
from datetime import datetime
from pyrogram import Client, filters, idle
from pyrogram.errors import FloodWait
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

API_ID = int(os.getenv("API_ID", "24168862"))
API_HASH = os.getenv("API_HASH", "916a9424dd1e58ab7955001ccc0172b3")
BOT_TOKEN = os.getenv("BOT_TOKEN")
STRING_SESSION = os.getenv("STRING_SESSION")
OWNER_ID = int(os.getenv("OWNER_ID", "7473021518"))

BOT_LIST = [
    "SonaliMusicBot",
    "PurviSongRobot",
    "PurviChatsBot",
    "StringFatherRobot",
    "BiolinkCleanerBot",
    "PurviReactionBot",
    "PurviGuardianBot",
    "Sessioninfobot",
    "PurviBanallBot",
    "PurviAutoDelBot",
    "ForceJoinerBot",
    "RequestApproverProBot",
    "PurviRobot"
]

app = Client("PurviBots", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)
userbot = Client("PurviUser", api_id=API_ID, api_hash=API_HASH, session_string=STRING_SESSION)

logging.basicConfig(level=logging.INFO, format="[%(asctime)s - %(levelname)s] - %(message)s")
LOGGER = logging.getLogger("PurviChecker")

COOLDOWN = 3600
cooldowns = {}  

@app.on_message(filters.command("start"))
async def start_command(_, message):
    buttons = InlineKeyboardMarkup([
        [InlineKeyboardButton("💬 sᴜᴘᴘᴏʀᴛ", url="https://t.me/purvi_bots"),
         InlineKeyboardButton("📢 ᴜᴘᴅᴀᴛᴇs", url="https://t.me/purvi_updates")],
        [InlineKeyboardButton("🤖 ᴀʟʟ ʙᴏᴛs", url="https://t.me/PurviBots")]
    ])
    bot = await app.get_me()
    await message.reply_photo(
        photo="https://PurviBox.vercel.app/1797678660391.jpg",
        caption=f"""
**⏤͟͟͞͞★ ʜᴇʏ {message.from_user.mention}

❖ ɪ ᴀᴍ {bot.mention}

▸ ɪ ᴄᴀɴ ᴄʜᴇᴄᴋ ʙᴏᴛs sᴛᴀᴛᴜs.
▸ ᴜsᴇ /check ᴛᴏ ᴄʜᴇᴄᴋ ᴀʟʟ ʙᴏᴛs.
▸ ᴇᴀᴄʜ ᴜsᴇʀ ᴄᴀɴ ᴄʜᴇᴄᴋ ᴏɴʟʏ ᴏɴᴄᴇ ɪɴ 1 ʜᴏᴜʀ.

━━━━━━━━━━━━━━━━━━━**
""",
        reply_markup=buttons
    )

@app.on_message(filters.command(["botschk", "check", "alive", "checkbots", "alivebots"]))
async def bots_chk(_, message):
    user_id = message.from_user.id

    if user_id != OWNER_ID:
        remaining = COOLDOWN - (int(time.time()) - cooldowns.get(user_id, 0))
        if remaining > 0:
            mins, secs = divmod(remaining, 60)
            return await message.reply_text(
                f"**★ ʏᴏᴜ ᴜsᴇᴅ ᴄᴏᴍᴍᴀɴᴅ ʀᴇᴄᴇɴᴛʟʏ.**\n\n**🥀 ᴛʀʏ ᴀɢᴀɪɴ ɪɴ** `{mins}ᴍ {secs}s`",
                disable_web_page_preview=True
            )
        cooldowns[user_id] = int(time.time())

    start_time = datetime.now()
    LOGGER.info(f"Check Requested By : {user_id}")
    msg = await message.reply_text("**✨ ᴄʜᴇᴄᴋɪɴɢ ʙᴏᴛs sᴛᴀᴛᴜs...**", disable_web_page_preview=True)
    response = "**✨ ʙᴏᴛ sᴛᴀᴛᴜs ᴄʜᴇᴄᴋᴇᴅ**\n\n"
    online = offline = error = 0

    for bot_username in BOT_LIST:
        try:
            LOGGER.info(f"Checking : @{bot_username}")
            bot = await userbot.get_users(bot_username)
            bot_id = bot.id
            try:
                await userbot.send_message(bot_id, "/start")
            except FloodWait as fw:
                LOGGER.warning(f"FloodWait {fw.value}s : @{bot_username}")
                await asyncio.sleep(fw.value)
            await asyncio.sleep(3)

            last_message = None
            async for m in userbot.get_chat_history(bot_id, limit=1):
                last_message = m

            if last_message and last_message.from_user and last_message.from_user.id == bot_id:
                online += 1
                LOGGER.info(f"ONLINE : @{bot_username}")
                response += f"**╭⎋ [{bot.first_name}](https://t.me/{bot.username})**\n**╰⊚ sᴛᴀᴛᴜs : ᴏɴʟɪɴᴇ ✅**\n\n"
            else:
                offline += 1
                LOGGER.info(f"OFFLINE : @{bot_username}")
                response += f"**╭⎋ [{bot.first_name}](https://t.me/{bot.username})**\n**╰⊚ sᴛᴀᴛᴜs : ᴏғғʟɪɴᴇ ❌**\n\n"
        except Exception as e:
            error += 1
            LOGGER.error(f"ERROR : @{bot_username} -> {e}")
            response += f"**╭⎋ @{bot_username}**\n**╰⊚ sᴛᴀᴛᴜs : ᴇʀʀᴏʀ ⚠️**\n\n"

    taken = (datetime.now() - start_time).seconds
    response += (
        f"✅ **ᴏɴʟɪɴᴇ :** `{online}` ┃ ❌ **ᴏғғʟɪɴᴇ :** `{offline}`\n"
        f"⚠️ **ᴇʀʀᴏʀ :** `{error}` ┃ ⏱️ **ᴛɪᴍᴇ :** `{taken}s`\n"
        f"━━━━━━━━━━━━━━━━━━━"
    )
    buttons = InlineKeyboardMarkup([[InlineKeyboardButton("⊚ ᴄʟᴏsᴇ ⊚", callback_data="close")]])
    await msg.edit_text(response, reply_markup=buttons, disable_web_page_preview=True)

@app.on_callback_query(filters.regex("close"))
async def close_callback(_, query: CallbackQuery):
    await query.message.delete()

async def main():
    LOGGER.info("✨ Starting Bot...")
    await app.start()
    LOGGER.info("✨ Starting Userbot...")
    await userbot.start()
    me_bot = await app.get_me()
    me_user = await userbot.get_me()
    LOGGER.info(f"✅ Bot Started As : @{me_bot.username}")
    LOGGER.info(f"✅ Userbot Started As : {me_user.first_name}")
    LOGGER.info("🚀 Purvi Checker System Started Successfully!")
    await idle()

if __name__ == "__main__":
    asyncio.get_event_loop().run_until_complete(main())
