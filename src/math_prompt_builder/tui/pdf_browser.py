"""
Terminal user interface for selecting a PDF file.
"""

import curses
from pathlib import Path


def _draw_line(stdscr, row: int, text: str, height: int, width: int) -> None:
    """Draw within the window, avoiding the bottom-right terminal cell."""
    if row >= height:
        return

    # Writing to the bottom-right cell can raise curses.error even when it fits.
    columns = width - (1 if row == height - 1 else 0)
    if columns <= 0:
        return

    try:
        stdscr.addnstr(row, 0, text, columns)
    except curses.error:
        # A resize between getmaxyx() and addnstr(), or an unsupported
        # character, must not prevent the user from selecting a PDF.
        pass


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
        scroll_offset = 0

        stdscr.keypad(True)
        try:
            curses.curs_set(0)
        except curses.error:
            pass

        while True:
            height, width = stdscr.getmaxyx()
            stdscr.erase()

            if height >= 3:
                _draw_line(
                    stdscr,
                    0,
                    "Select a PDF - Up/Down or j/k, Enter to select, q to quit",
                    height,
                    width,
                )
                first_row = 2
            elif height == 2:
                _draw_line(stdscr, 0, "Select PDF (Enter/q)", height, width)
                first_row = 1
            else:
                first_row = 0

            visible_rows = max(0, height - first_row)
            if visible_rows:
                if selected_index < scroll_offset:
                    scroll_offset = selected_index
                elif selected_index >= scroll_offset + visible_rows:
                    scroll_offset = selected_index - visible_rows + 1

                for index in range(
                    scroll_offset,
                    min(len(pdf_files), scroll_offset + visible_rows),
                ):
                    marker = ">" if index == selected_index else " "
                    _draw_line(
                        stdscr,
                        first_row + index - scroll_offset,
                        f"{marker} {pdf_files[index].name}",
                        height,
                        width,
                    )

            stdscr.refresh()
            key = stdscr.getch()

            if key in (curses.KEY_UP, ord("k")):
                selected_index = max(0, selected_index - 1)
            elif key in (curses.KEY_DOWN, ord("j")):
                selected_index = min(len(pdf_files) - 1, selected_index + 1)
            elif key in (curses.KEY_ENTER, 10, 13):
                return pdf_files[selected_index]
            elif key in (ord("q"), 27):
                return None

    return curses.wrapper(interface)
