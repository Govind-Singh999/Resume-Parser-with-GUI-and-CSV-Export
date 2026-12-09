# Resume Parser | Python NLP, PDF/DOCX GUI & CSV Export

**GOVIND AI LABS — Govind Singh Kushwah**

[Explore the public project directory](https://github.com/Govind-Singh999/AgentForge-AI/blob/main/PORTFOLIO.md)


A Python/Tkinter recruitment utility enhanced by Govind Singh Kushwah, using the third-party pyresparser NLP library to extract structured information from resumes.

## Features
- PDF and DOCX selection via Tkinter.
- NLP extraction of available contact, skills, education and experience fields via pyresparser.
- pandas DataFrame conversion and local CSV export.

## Architecture

```mermaid
flowchart LR
 A[PDF or DOCX] --> B[File picker]
 B --> C[pyresparser NLP]
 C --> D[pandas DataFrame]
 D --> E[results.csv]
```

## Getting started

Use an isolated Python environment with Tkinter. Legacy pyresparser may require compatible spaCy versions and models. This is indicative setup, not a verified lockfile:

```sh
python -m pip install pyresparser pandas
python -m nltk.downloader words stopwords
python -m spacy download en_core_web_sm
python run_parser_gui.py
```

Select a synthetic resume and inspect results.csv in the working directory. Each run overwrites this file. Previously documented requirements.txt and packaged executable are not present in the inspected root directory.

## Limitations and privacy

Extraction quality depends on format and dependencies. Scanned PDFs are not guaranteed to work. Batch parsing, OCR, candidate scoring and autonomous decisions are not implemented. Keep real resumes and generated CSVs private; use synthetic fixtures and human review. Respect upstream library rights.

## Validation roadmap

Source inspected; no fresh runtime or accuracy test performed. Next steps: pin compatible dependencies, add error handling and synthetic fixtures, and measure field-level extraction accuracy.

## Related work

Resume parsing, recruitment data extraction and local CSV export using pyresparser, pandas and Tkinter. Compatibility and extraction accuracy remain unverified. See the [GOVIND AI LABS portfolio](https://github.com/Govind-Singh999/AgentForge-AI/blob/main/PORTFOLIO.md) for related projects, reproducible examples and documented limitations.

## Automated regression tests

The GUI now starts only when launched explicitly. The legacy NLP dependency is loaded when a resume is selected. CI tests the wrapper, cancellation, parser interface with a synthetic substitute, and actual pandas CSV export. It does not install or validate pyresparser's NLP stack, parse a real resume, or test an actual desktop display. Run `python -m pip install pandas==2.2.3 pytest` followed by `python -m pytest -q tests` with Python 3.13 and Tkinter available.
