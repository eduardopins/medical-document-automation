from pdf2image import convert_from_path
from PIL import Image
import pytesseract


def extract_text_from_image(image_path: str, language: str = "eng") -> str:
    with Image.open(image_path) as image:
        text = pytesseract.image_to_string(image, lang=language)

    return text.strip()

def convert_pdf_to_images(pdf_path: str):
    return convert_from_path(pdf_path)


def extract_text_from_pdf(pdf_path: str, language: str = "eng") -> str:
    pages = convert_pdf_to_images(pdf_path)
    page_texts = []

    for page in pages:
        text = pytesseract.image_to_string(page, lang=language)
        page_texts.append(text.strip())

    return "\n".join(page_texts)
