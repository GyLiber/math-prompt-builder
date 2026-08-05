"""
PDF text extraction.
"""

from pathlib import Path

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

    with fitz.open(pdf_path) as document:
        pages = []

        for page in document:
            pages.append(page.get_text())

    return "\n".join(pages)