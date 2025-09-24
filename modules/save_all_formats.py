"""
Script: save_all_formats.py
Loads generated.json and saves it as CSV, TXT, DOCX, PDF, and JSON in data/raw/.
"""
import json
import os
from save_formats import save_csv, save_txt, save_docx, save_pdf, save_json

data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw', 'generated.json')
with open(data_path, encoding='utf-8') as f:
    data = json.load(f)

out_dir = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
save_csv(data, os.path.join(out_dir, 'generated.csv'))
save_txt(data, os.path.join(out_dir, 'generated.txt'))
save_docx(data, os.path.join(out_dir, 'generated.docx'))
save_pdf(data, os.path.join(out_dir, 'generated.pdf'))
save_json(data, os.path.join(out_dir, 'generated_copy.json'))

print("Saved all formats in data/raw/")
