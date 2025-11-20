from telegram.ext import ApplicationBuilder
from handlers.start_handler import start
from handlers.backend import ocr_photo

app = ApplicationBuilder().token("YOUR_BOT_TOKEN").build()

# register handlers
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.PHOTO, ocr_photo))

# run the bot
app.run_polling()
