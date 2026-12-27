import runpy
import shutil
import sys
from pathlib import Path
from types import ModuleType, SimpleNamespace
from unittest.mock import Mock

import pytest


@pytest.fixture
def translator(tmp_path, monkeypatch):
    path = shutil.copy(Path(__file__).resolve().parents[1] / "app.py", tmp_path)
    monkeypatch.setenv("GEMINI_API_KEY", " test-only ")
    ui = Mock()
    ui.button.return_value = True
    ui.selectbox.return_value = "Urdu"
    ui.text_area.return_value = "Hello"
    ui.stop.side_effect = SystemExit
    sdk = Mock()
    google = ModuleType("google")
    google.generativeai = sdk
    monkeypatch.setitem(sys.modules, "google", google)
    monkeypatch.setitem(sys.modules, "google.generativeai", sdk)
    monkeypatch.setitem(sys.modules, "streamlit", ui)
    return SimpleNamespace(run=lambda: runpy.run_path(path), ui=ui, sdk=sdk)


def test_missing_key_stops_before_configuration(translator, monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY")
    with pytest.raises(SystemExit):
        translator.run()
    translator.sdk.configure.assert_not_called()
    translator.ui.error.assert_called_once()


def test_empty_input_does_not_use_provider(translator):
    translator.ui.text_area.return_value = " "
    translator.run()
    translator.sdk.configure.assert_not_called()


def test_server_environment_wins_and_output_is_plain_text(translator, tmp_path):
    (tmp_path / ".env").write_text("GEMINI_API_KEY=local", encoding="utf-8")
    generate = translator.sdk.GenerativeModel.return_value.generate_content
    generate.return_value.text = "سلام"
    translator.run()
    translator.sdk.configure.assert_called_once_with(api_key="test-only")
    assert "Urdu" in generate.call_args.args[0]
    translator.ui.text.assert_called_once_with("سلام")


def test_no_provider_details_in_errors(translator, capsys):
    translator.sdk.GenerativeModel.side_effect = RuntimeError(
        "sensitive provider detail"
    )
    translator.run()
    translator.ui.error.assert_called_once()
    assert "sensitive" not in str(translator.ui.mock_calls)
    assert capsys.readouterr() == ("", "")
