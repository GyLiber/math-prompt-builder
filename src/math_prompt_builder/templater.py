"""
Prompt template processing.
"""

from pathlib import Path

from math_prompt_builder.config import (
    PROMPT_PLACEHOLDER,
    TEMPLATE_PATH,
)


def load_template() -> str:
    """
    Load the prompt template.
    """

    return Path(TEMPLATE_PATH).read_text(
        encoding="utf-8"
    )


def build_prompt(
    template: str,
    text: str,
) -> str:
    """
    Construct a completed prompt.
    """

    return template.replace(
        PROMPT_PLACEHOLDER,
        text,
    )


def available_text_space(
    template: str,
    maximum_prompt_size: int,
) -> int:
    """
    Compute the available space for inserted text.
    """

    return (
        maximum_prompt_size
        - len(template)
        + len(PROMPT_PLACEHOLDER)
    )