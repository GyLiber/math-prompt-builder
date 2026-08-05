"""
Prompt file generation.
"""

from pathlib import Path

from math_prompt_builder.config import OUTPUT_DIRECTORY


def write_prompts(prompts: list[str]) -> None:
    """
    Write generated prompts to disk.
    """

    output_directory = Path(OUTPUT_DIRECTORY)

    output_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    for index, prompt in enumerate(prompts, start=1):

        filename = (
            output_directory
            / f"prompt_{index:03d}.txt"
        )

        filename.write_text(
            prompt,
            encoding="utf-8",
        )