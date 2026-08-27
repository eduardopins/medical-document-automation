from medical_document_automation.extraction import (
    extract_date,
    extract_diagnosis,
    extract_document_id,
    extract_patient,
    extract_status,
    extract_document_fields,
)

def test_extract_document_id():
    text = """
    Patient: John Doe
    Date: 2026-08-26
    Document ID: MR-001
    Diagnosis: Routine examination
    Status: Stable
    """

    result = extract_document_id(text)

    assert result == "MR-001"


def test_extract_document_id_returns_none_when_missing():
    text = """
    Patient: John Doe
    Date: 2026-08-26
    Diagnosis: Routine examination
    Status: Stable
    """

    result = extract_document_id(text)

    assert result is None


def test_extract_patient():
    text = """
    Patient: John Doe
    Date: 2026-08-26
    Document ID: MR-001
    Diagnosis: Routine examination
    Status: Stable
    """

    result = extract_patient(text)

    assert result == "John Doe"


def test_extract_patient_returns_none_when_missing():
    text = """
    Date: 2026-08-26
    Document ID: MR-001
    Diagnosis: Routine examination
    Status: Stable
    """

    result = extract_patient(text)

    assert result is None


def test_extract_date():
    text = """
    Patient: John Doe
    Date: 2026-08-26
    Document ID: MR-001
    Diagnosis: Routine examination
    Status: Stable
    """

    result = extract_date(text)

    assert result == "2026-08-26"


def test_extract_date_returns_none_when_missing():
    text = """
    Patient: John Doe
    Document ID: MR-001
    Diagnosis: Routine examination
    Status: Stable
    """

    result = extract_date(text)

    assert result is None


def test_extract_diagnosis():
    text = """
    Patient: John Doe
    Date: 2026-08-26
    Document ID: MR-001
    Diagnosis: Routine examination
    Status: Stable
    """

    result = extract_diagnosis(text)

    assert result == "Routine examination"


def test_extract_diagnosis_returns_none_when_missing():
    text = """
    Patient: John Doe
    Date: 2026-08-26
    Document ID: MR-001
    Status: Stable
    """

    result = extract_diagnosis(text)

    assert result is None


def test_extract_status():
    text = """
    Patient: John Doe
    Date: 2026-08-26
    Document ID: MR-001
    Diagnosis: Routine examination
    Status: Stable
    """

    result = extract_status(text)

    assert result == "Stable"


def test_extract_status_returns_none_when_missing():
    text = """
    Patient: John Doe
    Date: 2026-08-26
    Document ID: MR-001
    Diagnosis: Routine examination
    """

    result = extract_status(text)

    assert result is None


def test_extract_document_fields():
    text = """
    Patient: John Doe
    Date: 2026-08-26
    Document ID: MR-001
    Diagnosis: Routine examination
    Status: Stable
    """

    result = extract_document_fields(text)

    assert result == {
        "document_id": "MR-001",
        "patient": "John Doe",
        "date": "2026-08-26",
        "diagnosis": "Routine examination",
        "status": "Stable",
    }


def test_extract_document_fields_with_missing_field():
    text = """
    Patient: John Doe
    Date: 2026-08-26
    Document ID: MR-001
    Status: Stable
    """

    result = extract_document_fields(text)

    assert result == {
        "document_id": "MR-001",
        "patient": "John Doe",
        "date": "2026-08-26",
        "diagnosis": None,
        "status": "Stable",
    }

