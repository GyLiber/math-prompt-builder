"""
PDF text extraction.
"""

from pathlib import Path

from math_prompt_builder.exceptions import (
    PdfExtractionError,
)

import fitz


def extract_text(pdf_path: Path) -> str:
    """
    Extract text from a PDF document.

    Parameters
    ----------
    pdf_path : Path
        Path to the PDF document.

    Returns
    -------
    str
        Extracted PDF text.
    """

    try:
        document = fitz.open(pdf_path)

    except Exception as error:
        raise PdfExtractionError(
            f"Unable to open PDF: {pdf_path}"
        ) from error

    with document:

        pages = []

        for page in document:
            pages.append(
                page.get_text()
            )

    return "\n".join(pages)