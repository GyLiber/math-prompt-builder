"""
Terminal user interface for selecting a PDF file.
"""

import curses
from pathlib import Path


def select_pdf(directory: Path) -> Path | None:
    """
    Display PDF files in a directory and return the selected file.

    Returns None when the user exits without making a selection.
    """

    pdf_files = sorted(
        path
        for path in directory.iterdir()
        if path.is_file()
        and path.suffix.lower() == ".pdf"
    )

    if not pdf_files:
        return None

    selected_index = 0

    def interface(stdscr):
        nonlocal selected_index

        curses.curs_set(0)

        while True:
            stdscr.clear()

            stdscr.addstr(
                0,
                0,
                "Select a PDF — ↑/↓ to move, Enter to select, q to quit",
            )

            for index, pdf_file in enumerate(pdf_files):
                marker = ">" if index == selected_index else " "

                stdscr.addstr(
                    index + 2,
                    0,
                    f"{marker} {pdf_file.name}",
                )

            stdscr.refresh()

            key = stdscr.getch()

            if key in (curses.KEY_UP, ord("k")):
                selected_index = max(0, selected_index - 1)

            elif key in (curses.KEY_DOWN, ord("j")):
                selected_index = min(
                    len(pdf_files) - 1,
                    selected_index + 1,
                )

            elif key in (curses.KEY_ENTER, 10, 13):
                return pdf_files[selected_index]

            elif key in (ord("q"), 27):
                return None

    return curses.wrapper(interface)
