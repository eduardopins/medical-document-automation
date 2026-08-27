from pdf2image import convert_from_path
from PIL import Image
import pytesseract
from medical_document_automation.preprocessing import preprocess_image


def extract_text_from_image(image_path: str, language: str = "eng") -> str:
    with Image.open(image_path) as image:
        processed_image = preprocess_image(image)
        text = pytesseract.image_to_string(processed_image, lang=language)

    return text.strip()


def convert_pdf_to_images(pdf_path: str):
    return convert_from_path(pdf_path)


def extract_text_from_pdf(pdf_path: str, language: str = "eng") -> str:
    pages = convert_pdf_to_images(pdf_path)
    page_texts = []

    for page in pages:
        processed_page = preprocess_image(page)
        text = pytesseract.image_to_string(processed_page, lang=language)
        page_texts.append(text.strip())

    return "\n".join(page_texts)
