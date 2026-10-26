"""Application entry point."""

import sys
from pathlib import Path

from math_prompt_builder.chunker import chunk_text
from math_prompt_builder.cli import create_parser
from math_prompt_builder.config import MAX_PROMPT_SIZE
from math_prompt_builder.exceptions import MathPromptBuilderError, ValidationError
from math_prompt_builder.extractor import extract_text
from math_prompt_builder.logger import setup_logger
from math_prompt_builder.normalizer import normalize_text
from math_prompt_builder.pages import parse_page_specification
from math_prompt_builder.templater import (
    available_text_space,
    build_prompt,
    discover_templates,
    load_template,
    select_template,
)
from math_prompt_builder.tui.pdf_browser import select_pdf
from math_prompt_builder.validator import validate_pdf
from math_prompt_builder.writer import write_prompts


def main() -> int:
    """Generate prompts for a PDF with the selected template."""
    parser = create_parser()
    args = parser.parse_args()
    logger = None
    try:
        directory = Path(args.template_dir) if args.template_dir else None
        templates = discover_templates(directory)
        if args.list_templates:
            print("Available templates:")
            for name in templates:
                print(f"  {name}")
            return 0
        if args.input is None:
            parser.error("an input PDF file or directory is required")

        name = args.template if args.template else select_template(templates)
        if name is None:
            print("No template selected.")
            return 0
        template = load_template(name, templates)
        budget = available_text_space(template, MAX_PROMPT_SIZE)

        source = Path(args.input)
        pdf = select_pdf(source) if source.is_dir() else source
        if pdf is None:
            print("No PDF selected.")
            return 0
        pages = parse_page_specification(args.pages)
        validate_pdf(pdf)
        logger = setup_logger()
        logger.info("Reading PDF %s with template %s", pdf, name)
        text = normalize_text(extract_text(pdf, pages))
        if not text.strip():
            raise ValidationError("PDF contains no extractable text.")
        prompts = [build_prompt(template, part) for part in chunk_text(text, budget)]
        output = Path(args.output) if args.output else Path.cwd() / "output"
        write_prompts(prompts, output, pdf, template_name=name)
        logger.info("Generated %d prompts in %s", len(prompts), output)
        print(f"Successfully generated {len(prompts)} prompt file(s) in {output}.")
        return 0
    except MathPromptBuilderError as error:
        if logger is not None:
            logger.error("Application error: %s", error)
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
