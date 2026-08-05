"""
Application entry point.
"""

from math_prompt_builder.cli import create_parser


def main() -> int:
    """
    Execute the application.
    """

    parser = create_parser()
    parser.parse_args()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())