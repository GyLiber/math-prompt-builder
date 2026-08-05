"""
PDF text extraction.
"""

from pathlib import Path

import fitz

from math_prompt_builder.exceptions import (
    PdfExtractionError,
    ValidationError,
)


def extract_text(
    pdf_path: Path,
    pages: list[int] | None = None,
) -> str:
    """
    Extract text from a PDF document.

    Parameters
    ----------
    pdf_path : Path
        Path to the PDF document.

    pages : list[int] | None
        Selected page numbers (1-based).
        None extracts the entire PDF.

    Returns
    -------
    str
        Extracted PDF text.

    Raises
    ------
    PdfExtractionError
        PDF cannot be opened.

    ValidationError
        Requested page does not exist.
    """

    try:

        document = fitz.open(pdf_path)

    except Exception as error:

        raise PdfExtractionError(
            f"Unable to open PDF: {pdf_path}"
        ) from error

    with document:

        total_pages = len(document)

        if pages is None:

            selected_pages = range(
                total_pages
            )

        else:

            for page in pages:

                if page > total_pages:
                    raise ValidationError(
                        f"PDF contains only "
                        f"{total_pages} pages. "
                        f"Requested page {page}."
                    )

            selected_pages = (
                page - 1
                for page in pages
            )

        extracted_pages = []

        for page_number in selected_pages:

            page = document.load_page(
                page_number
            )

            extracted_pages.append(
                page.get_text()
            )

    return "\n".join(extracted_pages)