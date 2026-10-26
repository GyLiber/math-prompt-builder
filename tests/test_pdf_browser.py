"""Terminal-size and navigation regression tests for the PDF selector."""

import curses
from unittest.mock import patch

from math_prompt_builder.tui import pdf_browser


class FakeScreen:
    def __init__(self, height, width, keys):
        self.height = height
        self.width = width
        self.keys = iter(keys)
        self.frames = []
        self.lines = []

    def keypad(self, enabled):
        assert enabled

    def getmaxyx(self):
        return self.height, self.width

    def erase(self):
        self.lines = []

    def addnstr(self, row, column, text, count):
        assert 0 <= row < self.height
        assert column == 0
        assert count >= 0
        assert count <= self.width - (row == self.height - 1)
        self.lines.append((row, text[:count]))

    def refresh(self):
        self.frames.append(self.lines[:])

    def getch(self):
        return next(self.keys)


def browse(directory, screen):
    with (
        patch.object(
            pdf_browser.curses,
            "wrapper",
            side_effect=lambda callback: callback(screen),
        ),
        patch.object(pdf_browser.curses, "curs_set"),
    ):
        return pdf_browser.select_pdf(directory)


def test_long_filename_fits_narrow_screen(tmp_path):
    path = tmp_path / ("a" * 120 + ".pdf")
    path.touch()
    screen = FakeScreen(4, 12, [10])

    assert browse(tmp_path, screen) == path
    assert any(text.startswith("> ") for row, text in screen.frames[0] if row == 2)


def test_many_pdfs_scroll_and_can_select_last_file(tmp_path):
    for index in range(15):
        (tmp_path / f"{index:02d}.pdf").touch()
    screen = FakeScreen(4, 25, [curses.KEY_DOWN] * 14 + [10])

    assert browse(tmp_path, screen).name == "14.pdf"
    assert (3, "> 14.pdf") in screen.frames[-1]


def test_navigation_up_and_quit(tmp_path):
    for name in ("a.pdf", "b.pdf", "c.pdf"):
        (tmp_path / name).touch()
    screen = FakeScreen(3, 20, [ord("j"), ord("k"), 10])

    assert browse(tmp_path, screen).name == "a.pdf"
    assert browse(tmp_path, FakeScreen(3, 20, [ord("q")])) is None


def test_tiny_screen_never_draws_outside_window(tmp_path):
    path = tmp_path / "example.pdf"
    path.touch()

    assert browse(tmp_path, FakeScreen(1, 1, [10])) == path
    assert browse(tmp_path, FakeScreen(2, 2, [10])) == path


def test_empty_directory_does_not_start_curses(tmp_path):
    with patch.object(pdf_browser.curses, "wrapper") as wrapper:
        assert pdf_browser.select_pdf(tmp_path) is None
    wrapper.assert_not_called()


def test_unrenderable_character_does_not_interrupt_selection(tmp_path):
    path = tmp_path / "example.pdf"
    path.touch()
    screen = FakeScreen(4, 20, [10])

    with patch.object(screen, "addnstr", side_effect=curses.error):
        assert browse(tmp_path, screen) == path
