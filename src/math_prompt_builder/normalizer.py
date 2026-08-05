"""
Text normalization.
"""

import re


def normalize_text(text: str) -> str:
    """
    Normalize extracted PDF text.

    Parameters
    ----------
    text : str
        Raw extracted text.

    Returns
    -------
    str
        Normalized text.
    """

    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()