"""
Prompt chunk generation.
"""


def chunk_text(
    text: str,
    maximum_text_size: int,
) -> list[str]:
    """
    Split text into prompt-sized chunks.

    Parameters
    ----------
    text : str
        Normalized text.

    maximum_text_size : int
        Maximum number of characters allowed
        in each text chunk.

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

        if len(candidate) <= maximum_text_size:
            current_chunk = candidate
        else:
            if current_chunk:
                chunks.append(current_chunk)

            current_chunk = paragraph

    if current_chunk:
        chunks.append(current_chunk)

    return chunks