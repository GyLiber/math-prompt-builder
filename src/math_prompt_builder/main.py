"""
Application entry point.
"""

from pathlib import Path

from math_prompt_builder.cli import create_parser
from math_prompt_builder.extractor import extract_text
from math_prompt_builder.logger import setup_logger
from math_prompt_builder.normalizer import normalize_text
from math_prompt_builder.chunker import chunk_text


def main() -> int:
    """
    Execute the application.
    """

    logger = setup_logger()

    parser = create_parser()
    args = parser.parse_args()

    pdf_path = Path(args.pdf)

    logger.info("Reading PDF: %s", pdf_path)

    text = extract_text(pdf_path)
    text = normalize_text(text)

    logger.info(
    "Text normalization completed."
    )

    logger.info(
        "Extraction completed (%d characters).",
        len(text)
    )

    print(text)
    chunks = chunk_text(text)

    logger.info(
    "Generated %d prompt chunk(s).",
    len(chunks)
    )

    for index, chunk in enumerate(chunks, start=1):
        print(f"\n----- Chunk {index} -----\n")
        print(chunk)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())