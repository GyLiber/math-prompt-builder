"""
Prompt file generation.
"""

from pathlib import Path


def write_prompts(
    prompts: list[str],
    output_directory: Path,
) -> None:
    """
    Write generated prompts to disk.

    Parameters
    ----------
    prompts : list[str]
        Completed prompts.

    output_directory : Path
        Directory where prompt files
        will be written.
    """

    output_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    for index, prompt in enumerate(
        prompts,
        start=1,
    ):

        filename = (
            output_directory
            / f"prompt_{index:03d}.txt"
        )

        filename.write_text(
            prompt,
            encoding="utf-8",
        )