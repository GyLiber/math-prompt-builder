"""
Application entry point.
"""

from pathlib import Path

from math_prompt_builder.cli import create_parser
from math_prompt_builder.extractor import extract_text
from math_prompt_builder.logger import setup_logger
from math_prompt_builder.normalizer import normalize_text
from math_prompt_builder.chunker import chunk_text
from math_prompt_builder.config import (
    MAX_PROMPT_SIZE,
    OUTPUT_DIRECTORY,
)
from math_prompt_builder.normalizer import normalize_text
from math_prompt_builder.templater import (
    available_text_space,
    build_prompt,
    load_template,
)
from math_prompt_builder.writer import write_prompts
from math_prompt_builder.validator import validate_pdf
from math_prompt_builder.exceptions import (
    MathPromptBuilderError,
)
from math_prompt_builder.pages import (
    parse_page_specification,
)
from math_prompt_builder.tui.pdf_browser import (
    select_pdf,
)


def main() -> int:
    """
    Execute the application.
    """

    logger = setup_logger()
    try:
        parser = create_parser()
        args = parser.parse_args()

        input_path = Path(args.input)
        
        if input_path.is_dir():
        
            pdf_path = select_pdf(input_path)
        
            if pdf_path is None:
                print("No PDF selected.")
                return 0
        
        else:
        
            pdf_path = input_path

        page_selection = parse_page_specification(
            args.pages
        )

        validate_pdf(pdf_path)

        logger.info(
            "Input validation successful."
        )

        logger.info("Reading PDF: %s", pdf_path)

        text = extract_text(
            pdf_path,
            page_selection,
        )
        
        text = normalize_text(text)

        logger.info(
        "Text normalization completed."
        )

        template = load_template()
        
        maximum_text_size = available_text_space(
            template,
            MAX_PROMPT_SIZE,
        )

        logger.info(
            "Maximum text size per prompt: %d",
            maximum_text_size,
        )

        chunks = chunk_text(
            text,
            maximum_text_size,
        )

        logger.info(
            "Generated %d prompt chunk(s).",
            len(chunks),
        )

        prompts = [
            build_prompt(template, chunk)
            for chunk in chunks
        ]

        output_directory = OUTPUT_DIRECTORY

        write_prompts(
            prompts,
            output_directory,
        )

        logger.info(
            "Generated prompt files written successfully."
        )

        print(
            f"Successfully generated {len(prompts)} prompt file(s)."
        )

        return 0
    
    except MathPromptBuilderError as error:

        logger.exception(
            "Application terminated."
        )

        print(
            f"Error: {error}"
        )
    except Exception:
        logger.exception(
            "Unexpected application failure."
        )
        
        raise

    return 1

if __name__ == "__main__":
    raise SystemExit(main())