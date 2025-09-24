
# GenAI Assignment

This repository contains a modular pipeline for multilingual data processing, embedding, and retrieval evaluation.

## Structure
- `data/raw/` - Raw datasets in various formats
- `data/processed/` - Cleaned and chunked data in JSONL
- `modules/` - Python modules for each pipeline stage
- `embeddings/` - Vector stores (FAISS/Qdrant)
- `evaluation/` - Query sets and evaluation scripts
- `notebooks/` - Experiments and analysis

## Assignment Steps
1. Data generation
2. Save in multiple formats
3. Load & clean
4. Pipeline script
5. Embedding & indexing
6. Evaluation

---

## Sample of Processed Data (`data/processed/clean.jsonl`)
```
{"id": 1, "lang": "hi", "text": "यहाँ आओ, बैठो। यहाँ आओ, बैठो। यहाँ आओ, बैठो। यहाँ आओ, बैठो। यहाँ आओ, बैठो। यहाँ आओ, बैठो। यहाँ आओ, बैठो।"}
{"id": 2, "lang": "en", "text": "The weather is nice today. The weather is nice today."}
{"id": 3, "lang": "en", "text": "The weather is nice today."}
```

## Vector Count
- FAISS index contains **85** vectors (one per chunk).

## Pipeline Run Confirmation
- All scripts executed successfully: data generated, saved in all formats, loaded, cleaned, chunked, embedded, indexed, and evaluated.

## Evaluation Summary
- See `evaluation/eval_results.json` for full details.
- Example:
	- Query: `The weather is nice today.`
	- Recall@10: 1
	- MRR@10: 1.0
- Some queries have Recall@10 = 1, others = 0. Average metrics printed after evaluation script.

---

## How to Run
1. Install requirements: `pip install -r requirements.txt` (see module docstrings for dependencies)
2. Run each module in order:
	- `python modules/data_generation.py`
	- `python modules/save_all_formats.py`
	- `python modules/pipeline.py`
	- `python modules/embed_and_index.py`
	- `python modules/evaluate_retrieval.py`

---

## GitHub Repo
This repo is ready for push to GitHub. All deliverables are included.
