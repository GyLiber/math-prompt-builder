"""Write prompts to UTF-8 files."""

import re
from pathlib import Path

from math_prompt_builder.exceptions import OutputError


def _safe_name(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", name).strip("._-") or "item"


def write_prompts(
    prompts: list[str],
    output_directory: Path,
    pdf_path: Path,
    template_name: str = "mathematics",
) -> None:
    """Include template and source names to avoid cross-template collisions."""
    try:
        output_directory.mkdir(parents=True, exist_ok=True)
        prefix = f"{_safe_name(pdf_path.stem)}_{_safe_name(template_name)}"
        for index, prompt in enumerate(prompts, start=1):
            path = output_directory / f"{prefix}_prompt_{index:03d}.txt"
            path.write_text(prompt, encoding="utf-8")
    except OSError as error:
        raise OutputError(f"Cannot write prompts to {output_directory}") from error
