import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import os


def parse_resume(file):
    from pyresparser import ResumeParser
    return ResumeParser(file).get_extracted_data()


def select_and_parse():
    file = filedialog.askopenfilename(title="Select Resume",
                                      filetypes=[("PDF files","*.pdf"),("DOCX files","*.docx")])
    if not file:
        return
    data = parse_resume(file)
    df = pd.DataFrame([data])
    out = os.path.join(os.getcwd(), "results.csv")
    df.to_csv(out, index=False)
    messagebox.showinfo("Done", f"Extracted data saved to:\n{out}")


def main():
    root = tk.Tk()
    root.title("Resume Parser")
    tk.Button(root, text="Parse Resume", command=select_and_parse, width=40, height=2).pack(padx=20, pady=20)
    root.mainloop()


if __name__ == "__main__":
    main()
