from telegram.ext import ContextTypes
from handlers.backend import user_modes, send_main_keyboard

async def start(update, context: ContextTypes.DEFAULT_TYPE):
    """Handle the /start command - welcome user and show selection menu"""
    user = update.message.from_user
    
    # Reset mode for user when they start
    user_modes[user.id] = None
    
    await update.message.reply_text("Welcome to OCR KON KHMER!")
    await send_main_keyboard(update)
