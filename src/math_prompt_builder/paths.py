"""
Application path definitions.

All project paths originate here.
"""

from pathlib import Path

PACKAGE_DIRECTORY = Path(__file__).resolve().parent

SOURCE_DIRECTORY = PACKAGE_DIRECTORY.parent

PROJECT_ROOT = SOURCE_DIRECTORY.parent

INPUT_DIRECTORY = PROJECT_ROOT / "input"

OUTPUT_DIRECTORY = PROJECT_ROOT / "output"

LOG_DIRECTORY = PROJECT_ROOT / "logs"

TEMPLATE_DIRECTORY = PROJECT_ROOT / "templates"

DOCUMENTATION_DIRECTORY = PROJECT_ROOT / "docs"