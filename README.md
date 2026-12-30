# Medical Document Automation

> **Em português:** Automação em Python para documentos de saúde escaneados. O `fa-renamer` lê folhas de atendimento e renomeia cada PDF com o nome do paciente e a data, e manda para revisão manual o que não consegue ler com segurança. A biblioteca também extrai campos estruturados de laudos. Tem 29 testes automatizados.

Python tools for scanned healthcare documents, built from a real billing workflow.

![Scanner files renamed by patient and date](docs/before-after.svg)

## The problem

Clinics scan patient visit forms (FA, *folha de atendimento*) in batches. The scanner names them `scan_0001.pdf`, `scan_0002.pdf`, and someone has to open each file, read the patient's name and date, and rename it by hand. It is slow, and one typo files a document under the wrong patient.

## fa-renamer

```bash
fa-renamer <input_folder> <output_folder>           # process once
fa-renamer <input_folder> <output_folder> --watch   # keep processing new scans
```

1. Converts the first page of each PDF to an image and crops the header strip, where the form prints its fixed fields.
2. Runs OCR on that strip and finds **Nome de Registro** (patient name) and **Data Atendimento** (visit date) with patterns that tolerate common OCR noise. If a field is missing, it tries the whole page.
3. Moves the file to `PATIENT_NAME_FA_DD_MM_YY.pdf`. Two forms with the same name and date get `_2`, `_3`, never an overwrite.
4. If a field still cannot be read, the file goes untouched to `REVISAR_MANUALMENTE/` with the reason. **A wrong name is worse than no name.**

Real output on the fictitious forms in [`samples/input/fa`](samples/input/fa):

```
$ fa-renamer inbox renamed
  renamed   exemplo_ficha_01.pdf  ->  PACIENTE_EXEMPLO_DA_SILVA_FA_01_01_26.pdf
  renamed   exemplo_ficha_02.pdf  ->  MARIA_EXEMPLO_DE_SOUZA_FA_15_03_26.pdf

2 renamed, 0 to review.
```

`--watch` can run in the background through Windows Task Scheduler, so scans are renamed as soon as they land in the folder.

## Structured field extraction

The package also turns a scanned report, as an image or PDF, into fields:

```
image / PDF  ->  preprocessing  ->  OCR (Tesseract)  ->  field extraction  ->  dict
                 grayscale,                              document ID, patient,
                 autocontrast,                           date, diagnosis, status
                 binarization
```

```python
from medical_document_automation.processing import process_image_document

process_image_document("samples/input/sample_medical_report.png")
```

```json
{
  "document_id": "MR-001",
  "patient": "John Doe",
  "date": "2026-08-26",
  "diagnosis": "Routine examination",
  "status": "Stable"
}
```

The same document as a PDF comes out with `"patient": "Jonn Doe"`. That is a real OCR misread, kept here on purpose: OCR output needs a check before anyone relies on it.

## Project structure

| Module | Responsibility |
| --- | --- |
| `renamer.py` | The `fa-renamer` command: reads visit forms, renames or sets them aside |
| `preprocessing.py` | Grayscale, automatic contrast and binarization for cleaner OCR input |
| `ocr.py` | Text from images, and from PDFs page by page |
| `extraction.py` | Finds report fields in OCR text |
| `processing.py` | One call per report: file in, fields out |

## Getting started

Requirements: Python 3.11+, plus Tesseract OCR and Poppler on the system PATH. On Windows you can point to them with the `TESSERACT_CMD` and `POPPLER_PATH` environment variables.

```bash
pip install -e ".[dev]"
pytest          # 29 passed
```

The tests cover field patterns (including OCR noise and missing fields), file naming, the never-overwrite rule, the review folder, preprocessing and the OCR flow. OCR calls are mocked, so the suite runs in under a second.

## Limitations

- The renamer's crop area matches one form layout. A different form needs new values in `renamer.py`.
- Report extraction expects English labels (`Patient:`, `Date:`) and ISO dates.
- OCR can misread characters. Low-quality scans end up in the review folder.

All sample documents are generated for testing and do not belong to any real patient.

## Stack

Python 3.11 · Tesseract OCR (pytesseract) · pdf2image · Pillow · pytest
