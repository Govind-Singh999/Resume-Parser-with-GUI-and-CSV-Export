import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import os
import csv
import unicodedata


def parse_resume(file):
    from pyresparser import ResumeParser
    return ResumeParser(file).get_extracted_data()


def csv_text(value):
    """Neutralize formula-like spreadsheet text while preserving normal data."""
    if isinstance(value, str):
        normalized = unicodedata.normalize("NFKC", value)
        if normalized.startswith(("\t", "\r", "\n")) or normalized.lstrip().startswith(("=", "+", "-", "@")):
            return "'" + value
    return value


def select_and_parse():
    file = filedialog.askopenfilename(title="Select Resume",
                                      filetypes=[("PDF files","*.pdf"),("DOCX files","*.docx")])
    if not file:
        return
    data = parse_resume(file)
    df = pd.DataFrame([data]).map(csv_text)
    df.columns = [csv_text(column) for column in df.columns]
    out = os.path.join(os.getcwd(), "results.csv")
    df.to_csv(out, index=False, quoting=csv.QUOTE_ALL)
    messagebox.showinfo("Done", f"Extracted data saved to:\n{out}")


def main():
    root = tk.Tk()
    root.title("Resume Parser")
    tk.Button(root, text="Parse Resume", command=select_and_parse, width=40, height=2).pack(padx=20, pady=20)
    root.mainloop()


if __name__ == "__main__":
    main()
