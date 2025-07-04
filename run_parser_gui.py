import tkinter as tk
from tkinter import filedialog, messagebox
from pyresparser import ResumeParser
import pandas as pd
import os

def select_and_parse():
    file = filedialog.askopenfilename(title="Select Resume",
                                      filetypes=[("PDF files","*.pdf"),("DOCX files","*.docx")])
    if not file:
        return
    data = ResumeParser(file).get_extracted_data()
    df = pd.DataFrame([data])
    out = os.path.join(os.getcwd(), "results.csv")
    df.to_csv(out, index=False)
    messagebox.showinfo("Done", f"Extracted data saved to:\n{out}")

root = tk.Tk()
root.title("Resume Parser")
tk.Button(root, text="Parse Resume", command=select_and_parse, width=40, height=2).pack(padx=20, pady=20)
root.mainloop()
