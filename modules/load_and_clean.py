"""
Module: load_and_clean.py
Loaders for CSV, TXT, DOCX, PDF, JSON. Cleans text: dedupe, normalize, language detect, chunk.
"""
import os
import csv
import json
from docx import Document
from fpdf import FPDF
from typing import List, Dict
from collections import OrderedDict
import re

try:
    import langdetect
except ImportError:
    langdetect = None

# --- Loaders ---
def load_json(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)

def load_csv(path):
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f))

def load_txt(path):
    data = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split('\t')
            if len(parts) == 3:
                data.append({'id': parts[0], 'lang': parts[1], 'text': parts[2]})
    return data

def load_docx(path):
    doc = Document(path)
    data = []
    for para in doc.paragraphs:
        parts = para.text.split('|')
        if len(parts) == 3:
            data.append({'id': parts[0].strip(), 'lang': parts[1].strip(), 'text': parts[2].strip()})
    return data

def load_pdf(path):
    try:
        from PyPDF2 import PdfReader
    except ImportError:
        print('PyPDF2 not installed. PDF loading will not work.')
        return []
    reader = PdfReader(path)
    data = []
    for page in reader.pages:
        lines = page.extract_text().split('\n')
        for line in lines:
            parts = line.split('|')
            if len(parts) == 3:
                data.append({'id': parts[0].strip(), 'lang': parts[1].strip(), 'text': parts[2].strip()})
    return data

# --- Cleaning ---
def normalize_text(text):
    text = text.strip()
    text = re.sub(r'\s+', ' ', text)
    return text

def dedupe(data: List[Dict]) -> List[Dict]:
    seen = set()
    out = []
    for rec in data:
        key = normalize_text(rec['text'])
        if key not in seen:
            seen.add(key)
            out.append(rec)
    return out

def detect_language(text):
    if langdetect:
        try:
            return langdetect.detect(text)
        except:
            return 'unknown'
    return 'unknown'

def chunk_text(text, max_tokens=400, min_tokens=250):
    # Simple whitespace chunking (not true tokens)
    words = text.split()
    chunks = []
    i = 0
    while i < len(words):
        chunk = words[i:i+max_tokens]
        if len(chunk) >= min_tokens or i+max_tokens >= len(words):
            chunks.append(' '.join(chunk))
        i += max_tokens
    return chunks

def clean_and_chunk(data: List[Dict]) -> List[Dict]:
    cleaned = dedupe(data)
    out = []
    for rec in cleaned:
        text = normalize_text(rec['text'])
        lang = rec.get('lang') or detect_language(text)
        for chunk in chunk_text(text):
            out.append({'id': rec['id'], 'lang': lang, 'text': chunk})
    return out
