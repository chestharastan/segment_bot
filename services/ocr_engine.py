import pytesseract
from PIL import Image
import os

def extract_text_from_image(image_path, lang='khm+eng'):
    """
    Extract text from image using Tesseract OCR
    
    Args:
        image_path: Path to the image file
        lang: Language code for OCR (default: 'khm+eng' for Khmer and English)
    
    Returns:
        Extracted text string
    """
    try:
        # Open and process the image
        image = Image.open(image_path)
        
        # Perform OCR with specified language
        # 'khm' for Khmer, 'eng' for English, 'khm+eng' for both
        text = pytesseract.image_to_string(image, lang=lang)
        
        return text.strip()
    except Exception as e:
        raise Exception(f"OCR processing failed: {str(e)}")

