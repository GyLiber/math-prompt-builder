"""
Prompt file generation.
"""

import re
from pathlib import Path


def _safe_pdf_name(pdf_path: Path) -> str:
    """
    Return a filesystem-safe name derived from the PDF filename.
    """

    name = pdf_path.stem

    safe_name = re.sub(
        r"[^A-Za-z0-9._-]+",
        "_",
        name,
    )

    return safe_name.strip("._-") or "pdf"


def write_prompts(
    prompts: list[str],
    output_directory: Path,
    pdf_path: Path,
) -> None:
    """
    Write generated prompts to disk.
    """

    output_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    pdf_name = _safe_pdf_name(pdf_path)

    for index, prompt in enumerate(
        prompts,
        start=1,
    ):
        filename = (
            output_directory
            / f"{pdf_name}_prompt_{index:03d}.txt"
        )

        filename.write_text(
            prompt,
            encoding="utf-8",
        )
