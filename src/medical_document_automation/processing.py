from medical_document_automation.extraction import extract_document_fields
from medical_document_automation.ocr import (
    extract_text_from_image,
    extract_text_from_pdf,
)


def process_image_document(image_path: str) -> dict[str, str | None]:
    text = extract_text_from_image(image_path)
    return extract_document_fields(text)


def process_pdf_document(pdf_path: str) -> dict[str, str | None]:
    text = extract_text_from_pdf(pdf_path)
    return extract_document_fields(text)