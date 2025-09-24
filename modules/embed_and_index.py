"""
Module: embed_and_index.py
Embeds text chunks using a multilingual model and stores vectors in FAISS with metadata.
"""
import os
import json
import numpy as np
import faiss
from tqdm import tqdm

try:
    from sentence_transformers import SentenceTransformer
except ImportError:
    SentenceTransformer = None

PROCESSED_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed', 'clean.jsonl')
INDEX_PATH = os.path.join(os.path.dirname(__file__), '..', 'embeddings', 'faiss.index')
META_PATH = os.path.join(os.path.dirname(__file__), '..', 'embeddings', 'meta.json')

MODEL_NAME = 'sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'


def load_chunks(path):
    with open(path, encoding='utf-8') as f:
        return [json.loads(line) for line in f]

def main():
    if SentenceTransformer is None:
        print('Please install sentence-transformers to run embedding.')
        return
    chunks = load_chunks(PROCESSED_PATH)
    print(f"Loaded {len(chunks)} chunks. Embedding...")
    model = SentenceTransformer(MODEL_NAME)
    embeddings = model.encode([c['text'] for c in tqdm(chunks)], show_progress_bar=True, batch_size=32, convert_to_numpy=True)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)
    os.makedirs(os.path.dirname(INDEX_PATH), exist_ok=True)
    faiss.write_index(index, INDEX_PATH)
    # Save metadata for lookup
    with open(META_PATH, 'w', encoding='utf-8') as f:
        json.dump(chunks, f, ensure_ascii=False, indent=2)
    print(f"Saved FAISS index and metadata. Vector count: {len(chunks)}")

if __name__ == "__main__":
    main()
