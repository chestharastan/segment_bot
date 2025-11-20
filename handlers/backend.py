from telegram import ReplyKeyboardMarkup
from telegram.ext import ContextTypes
import os
import re
from services.ocr_engine import extract_text_from_image

# store user modes
user_modes = {}

def do_sentence_seg(text):
    """Perform sentence segmentation on Khmer text"""
    if not text:
        return None, 0
    
    # Clean text: remove English letters, numbers, and parentheses
    clean_text = re.sub(r'[A-Za-z0-9()/]', '', text)
    # Normalize spaces
    clean_text = re.sub(r'\s+', ' ', clean_text).strip()
    
    if not clean_text:
        return None, 0
    
    # Split by Khmer sentence delimiters (។៕?!)
    sentences = [s.strip() for s in re.split(r'[។៕?!]+', clean_text) if s.strip()]
    
    return sentences, len(sentences)

async def send_main_keyboard(update):
    """Send the main selection keyboard menu"""
    await update.message.reply_text(
        "Choose an action:",
        reply_markup=ReplyKeyboardMarkup(
            [["Text Segment", "OCR"], ["About Bot"]],
            one_time_keyboard=True,
            resize_keyboard=True
        )
    )

async def handle_response(update, context: ContextTypes.DEFAULT_TYPE):
    """Handle user text responses and menu selections"""
    user = update.message.from_user
    text = update.message.text

    if text == "Text Segment":
        user_modes[user.id] = "TEXT"
        await update.message.reply_text("You selected Text Segment. Please type your text or type 'Back' to return.")
    elif text == "OCR":
        user_modes[user.id] = "OCR"
        await update.message.reply_text("You selected OCR. Please send a photo or type 'Back' to return.")
    elif text == "About Bot":
        user_modes[user.id] = None
        await update.message.reply_text("OCR KON KHMER bot extracts Khmer text from images.")
        await send_main_keyboard(update)
    elif text == "Back":
        user_modes[user.id] = None
        await send_main_keyboard(update)
    else:
        mode = user_modes.get(user.id)
        if mode == "TEXT":
            # Perform sentence segmentation
            sentences, count = do_sentence_seg(text)
            
            if sentences is None or count == 0:
                await update.message.reply_text(
                    "Please enter some text for segmentation.\nType 'Back' to return."
                )
            else:
                # Format sentences as numbered list
                result = f"<b>Sentences ({count} sentences)</b>\n\n"
                for i, sent in enumerate(sentences, 1):
                    result += f"{i}. {sent}\n"
                
                await update.message.reply_text(
                    result,
                    parse_mode='HTML'
                )
                await update.message.reply_text("Type 'Back' to return.")
        elif mode == "OCR":
            await update.message.reply_text("Please send a photo for OCR or type 'Back' to return.")
        else:
            await send_main_keyboard(update)

async def handle_photo(update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    mode = user_modes.get(user.id)
    if mode == "OCR":
        try:
            # Get the photo file
            photo_file = await update.message.photo[-1].get_file()
            image_path = f"{user.id}_photo.jpg"
            
            # Download the photo
            await update.message.reply_text("ចាំតិចមេ...")
            await photo_file.download_to_drive(image_path)
            
            # Extract text using Tesseract OCR
            extracted_text = extract_text_from_image(image_path, lang='khm+eng')
            
            # Clean up the downloaded image
            if os.path.exists(image_path):
                os.remove(image_path)
            
            if extracted_text:
                # Send the extracted text
                if len(extracted_text) > 4000:  # Telegram message limit
                    # Split long text into chunks
                    chunks = [extracted_text[i:i+4000] for i in range(0, len(extracted_text), 4000)]
                    await update.message.reply_text(f"<b>Extracted Text (Part 1/{len(chunks)}):</b>\n\n{chunks[0]}", parse_mode='HTML')
                    for i, chunk in enumerate(chunks[1:], 2):
                        await update.message.reply_text(f"<b>Part {i}/{len(chunks)}:</b>\n\n{chunk}", parse_mode='HTML')
                else:
                    await update.message.reply_text(
                        f"<b>Extracted Text:</b>\n\n{extracted_text}",
                        parse_mode='HTML'
                    )
                await update.message.reply_text("Type 'Back' to return.")
            else:
                await update.message.reply_text("No text could be extracted from the image. Please try another image.\nType 'Back' to return.")
        except Exception as e:
            await update.message.reply_text(
                f"Error processing image: {str(e)}\n\nPlease make sure Tesseract OCR is installed and Khmer language data is available.\nType 'Back' to return."
            )
    else:
        await update.message.reply_text("Please select 'OCR' from the menu first.")
