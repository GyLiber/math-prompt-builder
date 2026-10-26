"""Split PDF text without exceeding the available prompt space."""


def _split_long_paragraph(paragraph: str, limit: int) -> list[str]:
    parts = []
    rest = paragraph
    while len(rest) > limit:
        window = rest[:limit + 1]
        boundary = max(window.rfind(" "), window.rfind("\n"))
        if boundary < 1:
            boundary = limit
        parts.append(rest[:boundary].rstrip())
        rest = rest[boundary:].lstrip()
    if rest:
        parts.append(rest)
    return parts


def chunk_text(text: str, maximum_text_size: int) -> list[str]:
    if maximum_text_size < 1:
        raise ValueError("Maximum text size must be positive")
    chunks: list[str] = []
    current = ""
    for paragraph in text.split("\n\n"):
        paragraph = paragraph.strip()
        if not paragraph:
            continue
        for part in _split_long_paragraph(paragraph, maximum_text_size):
            candidate = f"{current}\n\n{part}" if current else part
            if len(candidate) <= maximum_text_size:
                current = candidate
            else:
                if current:
                    chunks.append(current)
                current = part
    if current:
        chunks.append(current)
    return chunks
