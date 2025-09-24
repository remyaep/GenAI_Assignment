"""
Script: pipeline.py
Loads raw data from any format, cleans, chunks, and saves unified clean.jsonl in data/processed/.
"""
import os
import json
from load_and_clean import load_json, load_csv, load_txt, load_docx, load_pdf, clean_and_chunk

RAW_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
PROCESSED_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed')

# Try all loaders
LOADERS = [
    ('generated.json', load_json),
    ('generated.csv', load_csv),
    ('generated.txt', load_txt),
    ('generated.docx', load_docx),
    ('generated.pdf', load_pdf),
]

def main():
    data = None
    for fname, loader in LOADERS:
        path = os.path.join(RAW_DIR, fname)
        if os.path.exists(path):
            print(f"Loading: {fname}")
            data = loader(path)
            break
    if not data:
        print("No raw data found.")
        return
    print(f"Loaded {len(data)} records. Cleaning and chunking...")
    processed = clean_and_chunk(data)
    os.makedirs(PROCESSED_DIR, exist_ok=True)
    out_path = os.path.join(PROCESSED_DIR, 'clean.jsonl')
    with open(out_path, 'w', encoding='utf-8') as f:
        for rec in processed:
            f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    print(f"Saved {len(processed)} cleaned/chunked records to {out_path}")

if __name__ == "__main__":
    main()
