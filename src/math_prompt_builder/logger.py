"""
Application logging configuration.
"""

import logging
from pathlib import Path

from math_prompt_builder.config import LOG_DIRECTORY


def setup_logger() -> logging.Logger:
    """
    Configure and return the application logger.
    """

    log_directory = Path(LOG_DIRECTORY)
    log_directory.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("math_prompt_builder")

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s %(levelname)s %(message)s"
    )

    file_handler = logging.FileHandler(
        log_directory / "application.log"
    )

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger