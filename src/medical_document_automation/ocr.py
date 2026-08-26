from PIL import Image
import pytesseract


def extract_text_from_image(image_path: str, language: str = "eng") -> str:
    with Image.open(image_path) as image:
        text = pytesseract.image_to_string(image, lang=language)

    return text.strip()
