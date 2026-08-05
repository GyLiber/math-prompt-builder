"""
Input validation.
"""

from pathlib import Path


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
        raise FileNotFoundError(
            f"PDF not found: {pdf_path}"
        )

    if not pdf_path.is_file():
        raise ValueError(
            f"Not a file: {pdf_path}"
        )

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError(
            "Input must be a PDF file."
        )

    if not pdf_path.stat():
        raise PermissionError(
            f"Cannot access: {pdf_path}"
        )