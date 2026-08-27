from medical_document_automation.ocr import (
    convert_pdf_to_images,
    extract_text_from_image,
    extract_text_from_pdf,
)

def test_extract_text_from_image_strips_output(monkeypatch, tmp_path):
    image_path = tmp_path / "document.png"
    image_path.touch()

    class FakeImage:
        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc_value, traceback):
            pass

    monkeypatch.setattr(
        "medical_document_automation.ocr.Image.open",
        lambda path: FakeImage(),
    )

    monkeypatch.setattr(
    "medical_document_automation.ocr.preprocess_image",
    lambda image: image,
    )

    monkeypatch.setattr(
        "medical_document_automation.ocr.pytesseract.image_to_string",
        lambda image, lang: "  Patient: John Doe  \n",
    )

    result = extract_text_from_image(str(image_path))

    assert result == "Patient: John Doe"
    


def test_convert_pdf_to_images(monkeypatch):
    fake_pages = ["page-1", "page-2"]

    monkeypatch.setattr(
        "medical_document_automation.ocr.convert_from_path",
        lambda path: fake_pages,
    )

    result = convert_pdf_to_images("document.pdf")

    assert result == fake_pages
    

def test_extract_text_from_pdf(monkeypatch):
    fake_pages = ["page-1", "page-2"]

    monkeypatch.setattr(
        "medical_document_automation.ocr.convert_pdf_to_images",
        lambda path: fake_pages,
    )

    monkeypatch.setattr(
    "medical_document_automation.ocr.preprocess_image",
    lambda page: page,
    )

    monkeypatch.setattr(
        "medical_document_automation.ocr.pytesseract.image_to_string",
        lambda page, lang: f"Text from {page}",
    )

    result = extract_text_from_pdf("document.pdf")

    assert result == "Text from page-1\nText from page-2"

