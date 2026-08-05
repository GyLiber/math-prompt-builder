"""
PDF page specification parsing.
"""

from math_prompt_builder.exceptions import (
    ValidationError,
)


def parse_page_specification(
    specification: str |None,
) -> list[int] | None:
    """
    Parse a user page specification.

    Examples
    --------
    5

    5-10

    5,8,12

    5-10,15,20-25

    Returns
    -------
    None
        Entire PDF.

    list[int]
        Sorted page numbers (1-based).

    Raises
    ------
    ValidationError
        Invalid page specification.
    """

    if specification is None:
        return None

    specification = specification.strip()

    if not specification:
        raise ValidationError(
            "Page specification cannot be empty."
        )

    pages = set()

    try:

        for part in specification.split(","):

            part = part.strip()

            if not part:
                raise ValidationError(
                    "Invalid page specification."
                )

            if "-" in part:

                start_text, end_text = part.split(
                    "-",
                    maxsplit=1,
                )

                start = int(start_text)
                end = int(end_text)

                if start < 1:
                    raise ValidationError(
                        "Page numbers start at 1."
                    )

                if end < 1:
                    raise ValidationError(
                        "Page numbers start at 1."
                    )

                if start > end:
                    raise ValidationError(
                        "Page ranges must be ascending."
                    )

                pages.update(
                    range(
                        start,
                        end + 1,
                    )
                )

            else:

                page = int(part)

                if page < 1:
                    raise ValidationError(
                        "Page numbers start at 1."
                    )

                pages.add(page)

    except ValueError as error:

        raise ValidationError(
            f"Invalid page specification: {specification}"
        ) from error

    return sorted(pages)