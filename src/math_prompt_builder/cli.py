"""CLI parsing."""

import argparse


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate study prompts from PDFs using selectable templates."
    )
    parser.add_argument("input", nargs="?", help="PDF file or directory of PDFs")
    parser.add_argument("--pages", metavar="SPEC", help="Pages: 5, 5-12, 5,8,11")
    parser.add_argument("--template", metavar="NAME", help="Choose a template by name")
    parser.add_argument("--list-templates", action="store_true",
                        help="Show available templates")
    parser.add_argument("--template-dir", metavar="DIRECTORY",
                        help="Extra template directory (.md or .txt)")
    parser.add_argument("--output", metavar="DIRECTORY",
                        help="Output directory (default: ./output)")
    return parser
