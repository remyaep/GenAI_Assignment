"""
Module: save_formats.py
Saves dataset in CSV, TXT, DOCX, PDF, and JSON formats.
"""
import csv
import json
import os
from docx import Document
from fpdf import FPDF

def save_csv(data, path):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['id', 'text', 'lang'])
        writer.writeheader()
        writer.writerows(data)

def save_txt(data, path):
    with open(path, 'w', encoding='utf-8') as f:
        for rec in data:
            f.write(f"{rec['id']}\t{rec['lang']}\t{rec['text']}\n")

def save_docx(data, path):
    doc = Document()
    for rec in data:
        doc.add_paragraph(f"{rec['id']} | {rec['lang']} | {rec['text']}")
    doc.save(path)

def save_pdf(data, path):
    pdf = FPDF()
    pdf.add_page()
    # Add a Unicode font (FreeSerif or DejaVu). User must have the TTF file in the workspace.
    font_path = os.path.join(os.path.dirname(__file__), 'FreeSerif.ttf')
    if not os.path.exists(font_path):
        print('WARNING: FreeSerif.ttf not found. Please add it to the modules/ directory for full Unicode support.')
        pdf.set_font("Arial", size=12)
    else:
        pdf.add_font('FreeSerif', '', font_path, uni=True)
        pdf.set_font('FreeSerif', '', 12)
    for rec in data:
        pdf.cell(0, 10, f"{rec['id']} | {rec['lang']} | {rec['text']}", ln=True)
    pdf.output(path)

def save_json(data, path):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
