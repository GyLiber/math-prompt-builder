"""CLI and template separation regression tests."""

import logging
import sys

import pytest

from math_prompt_builder import main as application
from math_prompt_builder.cli import create_parser


def test_list_templates_without_input(monkeypatch, tmp_path, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "argv", ["math-prompt-builder", "--list-templates"])
    assert application.main() == 0
    output = capsys.readouterr().out
    assert "mathematics" in output and "computer-science" in output


def test_direct_pdf_two_templates_do_not_collide(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    pdf = tmp_path / "exam.pdf"
    pdf.touch()
    monkeypatch.setattr(application, "extract_text", lambda *args: "Test material.")
    monkeypatch.setattr(application, "setup_logger",
                        lambda: logging.getLogger("test_cli"))
    for template in ("mathematics", "computer-science"):
        monkeypatch.setattr(
            sys, "argv", ["math-prompt-builder", str(pdf), "--template", template]
        )
        assert application.main() == 0
        path = tmp_path / "output" / f"exam_{template}_prompt_001.txt"
        assert path.exists()
        assert "Test material." in path.read_text(encoding="utf-8")


def test_unknown_template_fails_cleanly(monkeypatch, tmp_path, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(
        sys, "argv", ["math-prompt-builder", "exam.pdf", "--template", "missing"]
    )
    assert application.main() == 1
    assert "Unknown template" in capsys.readouterr().err


def test_input_is_required_except_for_listing(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "argv", ["math-prompt-builder"])
    with pytest.raises(SystemExit) as error:
        application.main()
    assert error.value.code == 2


def test_option_parsing():
    args = create_parser().parse_args([
        "file.pdf", "--pages", "1,3-5", "--output", "out",
        "--template", "mathematics"
    ])
    assert (args.pages, args.output, args.template) == (
        "1,3-5", "out", "mathematics"
    )
