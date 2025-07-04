# Resume-Parser-with-GUI-and-CSV-Export
Resume Parser  user-friendly GUI and automatic CSV export. This tool extracts structured information from resumes (PDF or DOCX), such as name, contact details, education, experience, and skills.  ✅ Features 🔍 Resume Parsing using NLP (via pyresparser)  🖱️ Simple GUI for selecting files (Tkinter-based)   Technologies Used Python 
Resume Parser with GUI and CSV Export
A modified version of pyresparser — enhanced with a user-friendly GUI and automatic CSV export. This tool extracts structured information from resumes (PDF or DOCX), such as name, contact details, education, experience, and skills.

✅ Features
🔍 Resume Parsing using NLP (via pyresparser)

🖱️ Simple GUI for selecting files (Tkinter-based)

📁 Support for PDF and DOCX

📊 Exports parsed data to results.csv

🖥️ One-click .exe file available (no Python installation required)

🧠 Technologies Used
Python 3

pyresparser (NLP resume extraction)

Tkinter (GUI)

pandas (CSV export)

spaCy & NLTK (NLP models)

🚀 How It Works
Launch the app (.py or .exe)

Click "Parse Resume"

Select a resume file

Extracted details are shown and saved to a results.csv file

📦 Getting Started (for source users)
bash
Copy
Edit
pip install -r requirements.txt
python -m nltk.downloader words stopwords
python -m spacy download en_core_web_sm
python run_parser_gui.py
📁 File Structure
bash
Copy
Edit
ResumeParser-GUI/
├── run_parser_gui.py       # Main GUI script
├── requirements.txt        # Dependencies
├── dist/                   # Contains built .exe file
└── results.csv             # Output after parsing
