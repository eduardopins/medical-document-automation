from pathlib import Path

from medical_document_automation.renamer import (
    REVIEW_FOLDER,
    build_filename,
    extract_fa_fields,
    extract_name_from_line,
    rename_folder,
    unique_destination,
)

OCR_TEXT = "Nome de Registro: MARIA EXEMPLO DE SOUZA Idade: 42 anos\nData Atendimento: 15/03/2026"


def test_extract_fa_fields():
    assert extract_fa_fields(OCR_TEXT) == ("MARIA EXEMPLO DE SOUZA", "15/03/2026")


def test_extract_fa_fields_tolerates_ocr_noise():
    text = "Nome  de Registro; JOAO DA SILVA ldade 30\ndata atendimento: 02/01/2026"
    assert extract_fa_fields(text) == ("JOAO DA SILVA", "02/01/2026")


def test_extract_fa_fields_missing():
    assert extract_fa_fields("no fields here") == (None, None)


def test_name_needs_at_least_two_words():
    assert extract_name_from_line("MARIA Idade: 42") is None


def test_build_filename_removes_accents_and_symbols():
    assert build_filename("JOSÉ D'ÁVILA", "01/01/2026") == "JOSE_DAVILA_FA_01_01_26.pdf"


def test_unique_destination_never_overwrites(tmp_path: Path):
    (tmp_path / "A_FA_01_01_26.pdf").touch()
    assert unique_destination(tmp_path / "A_FA_01_01_26.pdf").name == "A_FA_01_01_26_2.pdf"


def test_rename_folder_renames_and_sets_aside(tmp_path: Path):
    inbox, outbox = tmp_path / "in", tmp_path / "out"
    inbox.mkdir()
    for name in ("good.pdf", "no_date.pdf", "broken.pdf"):
        (inbox / name).touch()

    def fake_read(pdf: Path):
        if pdf.name == "broken.pdf":
            raise RuntimeError("corrupt file")
        return ("MARIA EXEMPLO", "15/03/2026" if pdf.name == "good.pdf" else None)

    report = rename_folder(inbox, outbox, read_fields=fake_read)

    assert report.renamed == [("good.pdf", "MARIA_EXEMPLO_FA_15_03_26.pdf")]
    assert {name for name, _ in report.to_review} == {"no_date.pdf", "broken.pdf"}
    assert (outbox / "MARIA_EXEMPLO_FA_15_03_26.pdf").exists()
    assert (outbox / REVIEW_FOLDER / "no_date.pdf").exists()
    assert not any(inbox.iterdir())
