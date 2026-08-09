"""
Application configuration.
"""

from math_prompt_builder.paths import (
    OUTPUT_DIRECTORY,
    LOG_DIRECTORY,
    TEMPLATE_DIRECTORY,
)

MAX_PROMPT_SIZE = 30000

PROMPT_PLACEHOLDER = "{TEXT}"

TEMPLATE_PATH = (
    TEMPLATE_DIRECTORY
    / "prompt.md"
)