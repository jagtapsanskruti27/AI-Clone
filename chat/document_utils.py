
from pathlib import Path

import pymupdf


MAX_DOCUMENT_SIZE = 5 * 1024 * 1024  # 5 MB


def validate_document(uploaded_file):
    filename = uploaded_file.name.lower()
    extension = Path(filename).suffix

    if extension not in {".pdf", ".txt"}:
        raise ValueError("Only PDF and TXT files are supported.")

    if uploaded_file.size > MAX_DOCUMENT_SIZE:
        raise ValueError("The file must be 5 MB or smaller.")

    # Check the PDF signature instead of trusting the filename.
    if extension == ".pdf":
        uploaded_file.seek(0)
        signature = uploaded_file.read(5)
        uploaded_file.seek(0)

        if signature != b"%PDF-":
            raise ValueError("This file does not appear to be a valid PDF.")

    return extension



def extract_document_text(uploaded_file, extension):
    """Extract readable text from a PDF or TXT upload."""

    uploaded_file.seek(0)

    if extension == ".txt":
        try:
            text = uploaded_file.read().decode("utf-8-sig")
        except UnicodeDecodeError:
            raise ValueError(
                "This TXT file must use UTF-8 text encoding."
            )

    elif extension == ".pdf":
        try:
            with pymupdf.open(
                stream=uploaded_file.read(),
                filetype="pdf",
            ) as pdf:
                if pdf.page_count > 100:
                    raise ValueError(
                        "PDFs must contain 100 pages or fewer."
                    )

                text = "\n".join(
                    page.get_text()
                    for page in pdf
                )
        except ValueError:
            raise
        except Exception:
            raise ValueError(
                "Could not read this PDF. Please upload a valid PDF."
            )

    else:
        raise ValueError("Unsupported document type.")

    text = text.strip()

    if not text:
        raise ValueError(
            "No readable text was found. "
            "Scanned PDFs may require OCR."
        )

    # Keep a reasonable limit for our first version.
    if len(text) > 100_000:
        raise ValueError(
            "Extracted text is too long. "
            "Please upload a shorter document."
        )

    return text
