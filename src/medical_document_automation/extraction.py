import re


def extract_document_id(text: str) -> str | None:
    match = re.search(r"Document ID:\s*(.+)", text)

    if match:
        return match.group(1).strip()

    return None


def extract_patient(text: str) -> str | None:
    match = re.search(r"Patient:\s*(.+)", text)

    if match:
        return match.group(1).strip()

    return None


def extract_date(text: str) -> str | None:
    match = re.search(r"Date:\s*(\d{4}-\d{2}-\d{2})", text)

    if match:
        return match.group(1)

    return None


def extract_diagnosis(text: str) -> str | None:
    match = re.search(r"Diagnosis:\s*(.+)", text)

    if match:
        return match.group(1).strip()

    return None


def extract_status(text: str) -> str | None:
    match = re.search(r"Status:\s*(.+)", text)

    if match:
        return match.group(1).strip()

    return None


def extract_document_fields(text: str) -> dict[str, str | None]:
    return {
        "document_id": extract_document_id(text),
        "patient": extract_patient(text),
        "date": extract_date(text),
        "diagnosis": extract_diagnosis(text),
        "status": extract_status(text),
    }
