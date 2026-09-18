"""
Command-line interface handling.
"""

import argparse


def create_parser() -> argparse.ArgumentParser:
    """
    Create and return the command-line argument parser.
    """

    parser = argparse.ArgumentParser(
        description=(
            "Generate ChatGPT-ready prompts "
            "from PDF documents."
        )
    )

    parser.add_argument(
        "input",
        help=(
            "Input PDF file or directory containing PDF files."
        ),
    )

    parser.add_argument(
        "--pages",
        metavar="SPECIFICATION",
        help=(
            "Page selection specification. "
            "Examples: "
            "'5', "
            "'5-12', "
            "'5,8,10', "
            "'5-8,12,20-25'. "
            "If omitted, the entire PDF is processed."
        ),
    )

    return parser