import csv
from unittest.mock import patch

import pytest
import run_parser_gui as app


@pytest.mark.parametrize('value', ['=1+1', '+1+1', '-1+1', '@SUM(1)', '  =1+1', '\tname', '\rname', '\nname'])
def test_untrusted_resume_text_is_literal(tmp_path, monkeypatch, value):
    monkeypatch.chdir(tmp_path)
    with patch.object(app.filedialog, 'askopenfilename', return_value='synthetic.pdf'), patch.object(app, 'parse_resume', return_value={'name': value, 'skills': 'Python, SQL'}), patch.object(app.messagebox, 'showinfo'):
        app.select_and_parse()
    with (tmp_path / 'results.csv').open(newline='', encoding='utf-8') as stream:
        row = next(csv.DictReader(stream))
    assert row['name'] == "'" + value
    assert row['skills'] == 'Python, SQL'
