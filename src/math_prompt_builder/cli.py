"""
Command-line interface handling.
"""

import argparse


def create_parser() -> argparse.ArgumentParser:
    """
    Create and return the command-line argument parser.
    """

    parser = argparse.ArgumentParser(
        description="Generate ChatGPT-ready prompts from PDF documents."
    )

    parser.add_argument(
        "pdf",
        help="Path to the input PDF file."
    )

    return parser