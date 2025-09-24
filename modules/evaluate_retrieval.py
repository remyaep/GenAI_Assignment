"""
Module: evaluate_retrieval.py
Evaluates retrieval using Recall@10 and MRR@10 for 30+ queries.
"""
import os
import json
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from tqdm import tqdm

EMBEDDINGS_PATH = os.path.join(os.path.dirname(__file__), '..', 'embeddings', 'faiss.index')
META_PATH = os.path.join(os.path.dirname(__file__), '..', 'embeddings', 'meta.json')
MODEL_NAME = 'sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'

QUERIES_PATH = os.path.join(os.path.dirname(__file__), '..', 'evaluation', 'queries.json')

# Example query format: [{"query": "...", "expected_ids": ["12", "45"]}, ...]
def load_queries(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)

def recall_at_k(retrieved, expected, k=10):
    return int(any(r in expected for r in retrieved[:k]))

def mrr_at_k(retrieved, expected, k=10):
    for i, r in enumerate(retrieved[:k]):
        if r in expected:
            return 1.0 / (i + 1)
    return 0.0

def main():
    queries = load_queries(QUERIES_PATH)
    meta = json.load(open(META_PATH, encoding='utf-8'))
    index = faiss.read_index(EMBEDDINGS_PATH)
    model = SentenceTransformer(MODEL_NAME)
    vectors = model.encode([q['query'] for q in queries], show_progress_bar=True, batch_size=8, convert_to_numpy=True)
    all_ids = [str(m['id']) for m in meta]
    all_texts = [m['text'] for m in meta]
    all_langs = [m['lang'] for m in meta]
    results = []
    for i, q in enumerate(queries):
        D, I = index.search(np.expand_dims(vectors[i], 0), 10)
        retrieved_ids = [all_ids[j] for j in I[0]]
        recall = recall_at_k(retrieved_ids, q['expected_ids'])
        mrr = mrr_at_k(retrieved_ids, q['expected_ids'])
        results.append({'query': q['query'], 'recall@10': recall, 'mrr@10': mrr, 'retrieved': retrieved_ids})
    recall = np.mean([r['recall@10'] for r in results])
    mrr = np.mean([r['mrr@10'] for r in results])
    print(f"Recall@10: {recall:.3f}, MRR@10: {mrr:.3f}")
    with open(os.path.join(os.path.dirname(QUERIES_PATH), 'eval_results.json'), 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f"Saved detailed results to eval_results.json")

if __name__ == "__main__":
    main()
