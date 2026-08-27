from medical_document_automation.processing import (
    process_image_document,
    process_pdf_document,
)


def test_process_image_document(monkeypatch):
    fake_text = """
    Patient: John Doe
    Date: 2026-08-26
    Document ID: MR-001
    Diagnosis: Routine examination
    Status: Stable
    """

    fake_fields = {
        "document_id": "MR-001",
        "patient": "John Doe",
        "date": "2026-08-26",
        "diagnosis": "Routine examination",
        "status": "Stable",
    }

    monkeypatch.setattr(
        "medical_document_automation.processing.extract_text_from_image",
        lambda path: fake_text,
    )

    monkeypatch.setattr(
        "medical_document_automation.processing.extract_document_fields",
        lambda text: fake_fields,
    )

    result = process_image_document("document.png")

    assert result == fake_fields


def test_process_pdf_document(monkeypatch):
    fake_text = """
    Patient: John Doe
    Date: 2026-08-26
    Document ID: MR-001
    Diagnosis: Routine examination
    Status: Stable
    """

    fake_fields = {
        "document_id": "MR-001",
        "patient": "John Doe",
        "date": "2026-08-26",
        "diagnosis": "Routine examination",
        "status": "Stable",
    }

    monkeypatch.setattr(
        "medical_document_automation.processing.extract_text_from_pdf",
        lambda path: fake_text,
    )

    monkeypatch.setattr(
        "medical_document_automation.processing.extract_document_fields",
        lambda text: fake_fields,
    )

    result = process_pdf_document("document.pdf")

    assert result == fake_fields