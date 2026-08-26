from medical_document_automation.ocr import extract_text_from_image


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
        "medical_document_automation.ocr.pytesseract.image_to_string",
        lambda image, lang: "  Patient: John Doe  \n",
    )

    result = extract_text_from_image(str(image_path))

    assert result == "Patient: John Doe"
