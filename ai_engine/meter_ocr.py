import pytesseract
from PIL import Image, ImageEnhance, ImageFilter
import re
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

def read_meter(image_file):
    try:
        image = Image.open(image_file).convert("RGB")
        image = image.resize((image.width * 2, image.height * 2))
        image = ImageEnhance.Contrast(image).enhance(2)
        image = image.filter(ImageFilter.SHARPEN)

        text = pytesseract.image_to_string(
            image, config="--psm 6"
        )

        numbers = re.findall(r'\d{3,}', text)

        if numbers:
            return {
                "reading": numbers[0],
                "raw_text": text,
                "success": True
            }

        return {
            "reading": None,
            "raw_text": text,
            "success": False
        }

    except Exception as e:
        return {
            "reading": None,
            "raw_text": str(e),
            "success": False
        }