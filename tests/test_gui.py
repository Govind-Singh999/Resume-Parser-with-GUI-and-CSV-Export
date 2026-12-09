import importlib
import sys
from types import SimpleNamespace
from unittest.mock import Mock, patch

import pandas as pd
import tkinter

with patch.object(tkinter, "Tk", side_effect=AssertionError("GUI opened on import")):
    import run_parser_gui as app


def test_headless_import():
    with patch.object(tkinter, "Tk", side_effect=AssertionError("GUI opened on import")):
        importlib.reload(app)


def test_cancel_does_not_parse(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    with patch.object(app.filedialog, "askopenfilename", return_value=""), patch.object(app, "parse_resume") as parse:
        app.select_and_parse()
        parse.assert_not_called()
    assert not (tmp_path / "results.csv").exists()


def test_backend_boundary():
    factory = Mock()
    factory.return_value.get_extracted_data.return_value = {"name": "Synthetic Person"}
    with patch.dict(sys.modules, {"pyresparser": SimpleNamespace(ResumeParser=factory)}):
        assert app.parse_resume("fictional.pdf") == {"name": "Synthetic Person"}
    factory.assert_called_once_with("fictional.pdf")
    factory.return_value.get_extracted_data.assert_called_once_with()


def test_selection_and_csv(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    source = str(tmp_path / "fictional.docx")
    data = {"name": "Synthetic Person", "skills": "Python, SQL"}
    with patch.object(app.filedialog, "askopenfilename", return_value=source), patch.object(app, "parse_resume", return_value=data) as parse, patch.object(app.messagebox, "showinfo") as notice:
        app.select_and_parse()
        parse.assert_called_once_with(source)
        notice.assert_called_once()
    assert pd.read_csv(tmp_path / "results.csv").to_dict("records") == [data]


def test_main_launch():
    with patch.object(app.tk, "Tk") as factory, patch.object(app.tk, "Button") as button:
        app.main()
        factory.assert_called_once_with()
        factory.return_value.mainloop.assert_called_once_with()
        assert button.call_args.kwargs["command"] is app.select_and_parse
