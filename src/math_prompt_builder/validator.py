"""
Input validation.
"""

from pathlib import Path

from math_prompt_builder.exceptions import (
    ValidationError,
)


def validate_pdf(pdf_path: Path) -> None:
    """
    Validate the supplied PDF.

    Parameters
    ----------
    pdf_path : Path
        PDF path supplied by the user.

    Raises
    ------
    FileNotFoundError
        PDF does not exist.

    ValueError
        Path is not a PDF.

    PermissionError
        PDF cannot be read.
    """

    if not pdf_path.exists():
        raise ValidationError(
            f"PDF not found: {pdf_path}"
        )

    if not pdf_path.is_file():
        raise ValidationError(
            f"Not a file: {pdf_path}"
        )

    if pdf_path.suffix.lower() != ".pdf":
        raise ValidationError(
            "Input must be a PDF file."
        )

    try:
        with pdf_path.open("rb"):
            pass
    except OSError as error:
        raise ValidationError(
            f"Cannot read PDF: {pdf_path}"
        ) from error
