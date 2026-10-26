"""Discovery, selection, validation, and rendering of prompt templates."""

import sys
from pathlib import Path

from math_prompt_builder.config import PROMPT_PLACEHOLDER
from math_prompt_builder.exceptions import TemplateError
from math_prompt_builder.paths import PACKAGE_DIRECTORY, TEMPLATE_DIRECTORY


def discover_templates(extra_directory: Path | None = None) -> dict[str, Path]:
    """Discover packaged templates and user templates (user files take priority)."""
    directories = [PACKAGE_DIRECTORY / "templates", TEMPLATE_DIRECTORY]

    if extra_directory is not None:
        if not extra_directory.is_dir():
            raise TemplateError(f"Template directory not found: {extra_directory}")
        directories.append(extra_directory)

    templates: dict[str, Path] = {}
    for directory in directories:
        if not directory.is_dir():
            continue
        for path in sorted(directory.iterdir()):
            if path.is_file() and path.suffix.lower() in {".md", ".txt"}:
                templates[path.stem] = path

    if not templates:
        raise TemplateError(
            "No templates found. Add a .md template to ./templates/."
        )
    return dict(sorted(templates.items()))


def select_template(templates: dict[str, Path]) -> str | None:
    """Choose a template in a terminal. None denotes cancellation."""
    if len(templates) == 1:
        return next(iter(templates))

    if not sys.stdin.isatty():
        raise TemplateError(
            "Template selection requires a terminal; use --template NAME "
            "(see --list-templates)."
        )

    names = list(templates)
    print("Select a prompt template:")
    for index, name in enumerate(names, start=1):
        print(f"  {index}. {name}")
    print("  q. Cancel")

    while True:
        try:
            answer = input("Template number: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return None

        if answer.lower() == "q":
            return None
        if answer.isdecimal() and 1 <= int(answer) <= len(names):
            return names[int(answer) - 1]
        print("Enter a listed number or q to cancel.")


def load_template(name: str = "mathematics",
                  templates: dict[str, Path] | None = None) -> str:
    """Load and validate exactly one insertion placeholder."""
    registry = templates if templates is not None else discover_templates()
    if name not in registry:
        choices = ", ".join(registry)
        raise TemplateError(f"Unknown template {name!r}. Available: {choices}")

    path = registry[name]
    try:
        template = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        raise TemplateError(f"Cannot read template: {path}") from error

    count = template.count(PROMPT_PLACEHOLDER)
    if count != 1:
        raise TemplateError(
            f"Template {name!r} must contain exactly one "
            f"{PROMPT_PLACEHOLDER} placeholder (found {count})."
        )
    return template


def build_prompt(template: str, text: str) -> str:
    """Insert source text into a validated template."""
    return template.replace(PROMPT_PLACEHOLDER, text)


def available_text_space(template: str, maximum_prompt_size: int) -> int:
    """Compute the usable text budget, rejecting oversized templates."""
    space = maximum_prompt_size - len(template) + len(PROMPT_PLACEHOLDER)
    if space <= 0:
        raise TemplateError(
            "Template leaves no room for PDF text at the configured prompt limit."
        )
    return space
