"""Rename scanned patient visit forms (FA) to PATIENT_NAME_FA_DD_MM_YY.pdf.

Reads the header of each scanned form, finds "Nome de Registro" (patient name)
and "Data Atendimento" (visit date), and moves the PDF to the output folder
with its new name. A file whose fields cannot be read safely goes untouched to
the REVISAR_MANUALMENTE folder: a wrong name is worse than no name.

Usage:
    fa-renamer <input_folder> <output_folder>            process once
    fa-renamer <input_folder> <output_folder> --watch    keep watching the folder
"""

import os
import re
import shutil
import sys
import time
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

import pytesseract
from pdf2image import convert_from_path

DPI = 600
HEADER_TOP = 0.09  # header strip, as a fraction of the page height
HEADER_BOTTOM = 0.20
OCR_LANG = "eng"
OCR_CONFIG = "--psm 6"
REVIEW_FOLDER = "REVISAR_MANUALMENTE"

POPPLER_PATH = os.environ.get("POPPLER_PATH")
if os.environ.get("TESSERACT_CMD"):
    pytesseract.pytesseract.tesseract_cmd = os.environ["TESSERACT_CMD"]

NAME_REGEX = re.compile(r"Nome\s+de\s+Registro[:;\s]+(.{3,90})")
DATE_REGEX = re.compile(r"Data\s+Atendimento[:;\s]+(\d{2}/\d{2}/\d{4})", re.IGNORECASE)


def extract_name_from_line(rest_of_line: str) -> str | None:
    """Keep the upper-case words after the label: the name is always in capitals
    and the next field ("Idade") is not. Matching the next label's exact text
    would break on common OCR swaps such as I/l."""
    parts = []
    for word in rest_of_line.split():
        letters = [c for c in word if c.isalpha()]
        if not letters or not all(c.isupper() for c in letters):
            break
        parts.append(word)
    return " ".join(parts) if len(parts) >= 2 else None


def extract_fa_fields(text: str) -> tuple[str | None, str | None]:
    """Return (patient name, visit date as DD/MM/YYYY) found in OCR text."""
    name_match = NAME_REGEX.search(text)
    date_match = DATE_REGEX.search(text)
    name = extract_name_from_line(name_match.group(1)) if name_match else None
    return name, date_match.group(1) if date_match else None


def clean_name_for_filename(name: str) -> str:
    name = unicodedata.normalize("NFKD", name.strip().upper()).encode("ascii", "ignore").decode("ascii")
    name = re.sub(r"[^A-Z0-9\s]", "", name)
    return re.sub(r"\s+", "_", name).strip("_")


def build_filename(name: str, date_ddmmyyyy: str) -> str:
    dd, mm, yyyy = date_ddmmyyyy.split("/")
    return f"{clean_name_for_filename(name)}_FA_{dd}_{mm}_{yyyy[-2:]}.pdf"


def unique_destination(destination: Path) -> Path:
    """Never overwrite: add _2, _3... when two forms share name and date."""
    candidate, counter = destination, 2
    while candidate.exists():
        candidate = destination.with_name(f"{destination.stem}_{counter}{destination.suffix}")
        counter += 1
    return candidate


def read_fa_fields(pdf_path: Path) -> tuple[str | None, str | None]:
    """OCR the header strip first; fall back to the whole page for any missing field."""
    page = convert_from_path(str(pdf_path), dpi=DPI, first_page=1, last_page=1, poppler_path=POPPLER_PATH)[0]
    width, height = page.size
    header = page.crop((0, int(height * HEADER_TOP), width, int(height * HEADER_BOTTOM)))
    name, date = extract_fa_fields(pytesseract.image_to_string(header, lang=OCR_LANG, config=OCR_CONFIG))
    if not name or not date:
        full_name, full_date = extract_fa_fields(pytesseract.image_to_string(page, lang=OCR_LANG))
        name, date = name or full_name, date or full_date
    return name, date


@dataclass
class RenameReport:
    renamed: list[tuple[str, str]] = field(default_factory=list)
    to_review: list[tuple[str, str]] = field(default_factory=list)


def rename_folder(input_folder: Path, output_folder: Path, read_fields=read_fa_fields) -> RenameReport:
    """Move every PDF in input_folder to output_folder, renamed or set aside for review."""
    report = RenameReport()
    review_folder = output_folder / REVIEW_FOLDER

    for pdf in sorted(input_folder.glob("*.pdf")):
        try:
            name, date = read_fields(pdf)
        except Exception as error:  # one unreadable file must not stop the batch
            name, date, reason = None, None, f"could not process: {error}"
        else:
            missing = [label for label, value in (("name", name), ("date", date)) if not value]
            reason = f"{' and '.join(missing)} not found" if missing else None

        if reason:
            review_folder.mkdir(parents=True, exist_ok=True)
            shutil.move(str(pdf), str(unique_destination(review_folder / pdf.name)))
            report.to_review.append((pdf.name, reason))
            continue

        output_folder.mkdir(parents=True, exist_ok=True)
        destination = unique_destination(output_folder / build_filename(name, date))
        shutil.move(str(pdf), str(destination))
        report.renamed.append((pdf.name, destination.name))

    return report


def print_report(report: RenameReport) -> None:
    for original, new in report.renamed:
        print(f"  renamed   {original}  ->  {new}")
    for original, reason in report.to_review:
        print(f"  review    {original}  ({reason})")
    print(f"\n{len(report.renamed)} renamed, {len(report.to_review)} to review.")


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) not in (2, 3) or (len(args) == 3 and args[2] != "--watch"):
        print(__doc__)
        return 1

    input_folder, output_folder = Path(args[0]), Path(args[1])
    if len(args) == 2:
        print_report(rename_folder(input_folder, output_folder))
        return 0

    print(f"Watching {input_folder} every 15 seconds. Press Ctrl+C to stop.")
    try:
        while True:
            if any(input_folder.glob("*.pdf")):
                print_report(rename_folder(input_folder, output_folder))
            time.sleep(15)
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    sys.exit(main())
