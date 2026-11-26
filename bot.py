from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes
import os

WEBAPP_URL = "https://ownerjoni66-dot.github.io/my-telegram-app/"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton(
            "🚀 OPEN ALL APPS",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    welcome = """
✨ WELCOME TO MY ALL-IN-ONE BOT ✨

আসসালামু আলাইকুম! 💙

আমাদের All-in-One Bot-এ তোমাকে স্বাগতম।

এখানে পাবে:
🎵 Music
🎮 Games
🌐 Websites
🛠 Tools

সবকিছু এক জায়গায়!

👇 নিচের বাটনে ক্লিক করে শুরু করো।
"""

    await update.message.reply_text(
        welcome,
        reply_markup=reply_markup
    )

app = Application.builder().token(os.environ["BOT_TOKEN"]).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()
