"""Template discovery, selection and rendering regression tests."""

from unittest.mock import patch

import pytest

from math_prompt_builder.exceptions import TemplateError
from math_prompt_builder.templater import (
    available_text_space,
    build_prompt,
    discover_templates,
    load_template,
    select_template,
)


def test_packaged_templates_are_available_outside_repository(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    registry = discover_templates()
    assert {"mathematics", "computer-science"} <= set(registry)
    for name in ("mathematics", "computer-science"):
        template = load_template(name, registry)
        assert template.count("{TEXT}") == 1
        assert "PDF source here" in build_prompt(template, "PDF source here")


def test_user_custom_template_overrides_builtin(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    custom = tmp_path / "templates"
    custom.mkdir()
    (custom / "mathematics.md").write_text("CUSTOM: {TEXT}", encoding="utf-8")
    (custom / "prompt.md").write_text("LEGACY: {TEXT}", encoding="utf-8")
    registry = discover_templates()
    assert load_template("mathematics", registry) == "CUSTOM: {TEXT}"
    assert load_template("prompt", registry) == "LEGACY: {TEXT}"


def test_explicit_template_directory_is_supported(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    extra = tmp_path / "other"
    extra.mkdir()
    (extra / "networks.txt").write_text("{TEXT}", encoding="utf-8")
    assert "networks" in discover_templates(extra)
    with pytest.raises(TemplateError, match="Template directory"):
        discover_templates(tmp_path / "missing")


@pytest.mark.parametrize("contents", ["missing", "{TEXT} twice {TEXT}"])
def test_invalid_template_is_rejected(tmp_path, contents):
    path = tmp_path / "bad.md"
    path.write_text(contents, encoding="utf-8")
    with pytest.raises(TemplateError, match="exactly one"):
        load_template("bad", {"bad": path})


def test_unknown_template_is_rejected(tmp_path):
    with pytest.raises(TemplateError, match="Unknown template"):
        load_template("missing", {"ok": tmp_path / "ok.md"})


def test_budget_rejects_oversized_template():
    assert available_text_space("hello {TEXT}", 30) == 24
    with pytest.raises(TemplateError, match="no room"):
        available_text_space("hello {TEXT}", 5)


def test_interactive_selection_and_cancellation():
    registry = {"computer-science": object(), "mathematics": object()}
    with (
        patch("math_prompt_builder.templater.sys.stdin.isatty", return_value=True),
        patch("builtins.input", side_effect=["bad", "2"]),
    ):
        assert select_template(registry) == "mathematics"

    with (
        patch("math_prompt_builder.templater.sys.stdin.isatty", return_value=True),
        patch("builtins.input", return_value="q"),
    ):
        assert select_template(registry) is None


def test_noninteractive_selection_requires_explicit_name():
    with patch("math_prompt_builder.templater.sys.stdin.isatty", return_value=False):
        with pytest.raises(TemplateError, match="--template"):
            select_template({"one": object(), "two": object()})


def test_single_template_selection_needs_no_terminal():
    assert select_template({"only": object()}) == "only"
