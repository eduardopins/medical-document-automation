# medical-document-automation

OCR-based document processing and file automation built with Python.

## Requirements

- Python 3.11 or later
- Tesseract OCR installed and available in the system PATH
- Poppler installed and available in the system PATH

## Current capabilities

- Extract text from image files with Tesseract OCR
- Process scanned PDF documents by converting pages to images
- Preprocess images with grayscale conversion, automatic contrast, and binarization
- Apply the same preprocessing pipeline to image and PDF OCR
- Extract structured fields from OCR text
- Extract document ID, patient, date, diagnosis, and status
- Process image and PDF documents through a unified processing layer
- Run automated tests with pytest
