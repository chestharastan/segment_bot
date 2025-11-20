from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
from dotenv import load_dotenv
import os
from handlers.start_handler import start
from handlers.backend import handle_response, handle_photo

load_dotenv()

app = ApplicationBuilder().token(os.getenv("BOT_TOKEN")).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_response))
app.add_handler(MessageHandler(filters.PHOTO, handle_photo))

app.run_polling()
