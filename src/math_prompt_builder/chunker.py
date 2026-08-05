"""
Prompt chunk generation.
"""

from math_prompt_builder.config import MAX_CHUNK_SIZE


def chunk_text(text: str) -> list[str]:
    """
    Split text into prompt-sized chunks.

    Parameters
    ----------
    text : str
        Normalized text.

    Returns
    -------
    list[str]
        Ordered list of text chunks.
    """

    paragraphs = text.split("\n\n")

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:

        paragraph = paragraph.strip()

        if not paragraph:
            continue

        candidate = (
            paragraph
            if not current_chunk
            else current_chunk + "\n\n" + paragraph
        )

        if len(candidate) <= MAX_CHUNK_SIZE:
            current_chunk = candidate
        else:
            if current_chunk:
                chunks.append(current_chunk)
            current_chunk = paragraph

    if current_chunk:
        chunks.append(current_chunk)

    return chunks