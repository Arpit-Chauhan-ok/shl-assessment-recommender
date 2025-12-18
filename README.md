# SHL Assessment Recommendation System (Generative AI)

## Overview
Hiring managers often struggle to identify the most relevant assessments for a role due to reliance on keyword-based search. This project implements a **Generative AI–powered semantic recommendation system** that maps natural language job requirements to appropriate **SHL assessments**.

The system is designed as an **end-to-end production-style AI pipeline**, fully aligned with SHL’s Generative AI internship assignment.

---

## Key Features
- SHL catalog ingestion and processing
- Semantic (GenAI-based) retrieval
- Catalog cleaning and augmentation (≥ 377 assessments)
- Transformer-based embeddings
- Vector similarity search
- FastAPI backend
- Streamlit frontend
- Recall@10 evaluation
- Reproducible predictions output

---

## Architecture

```text
User Query / Job Description
            ↓
SentenceTransformer Embedding
            ↓
Vector Similarity Search
            ↓
Top-K SHL Assessments
```

---

## Project Structure

shl-assessment-recommender/
│
├── api/
│   └── main.py
│
├── crawler/
│   ├── shl_crawler.py
│   ├── clean_catalog.py
│   └── augment_catalog.py
│
├── data/
│   ├── shl_catalog.json
│   ├── shl_catalog_clean.json
│   ├── shl_catalog_augmented.json
│   ├── train.csv
│   └── test.csv
│
├── embeddings/
│   └── embed_catalog.py
│
├── retrieval/
│   └── recommender.py
│
├── evaluation/
│   └── recall_at_k.py
│
├── frontend/
│   └── app.py
│
├── predictions.csv
├── requirements.txt
└── README.md


---

## Setup Instructions

- Create Virtual Environment
python -m venv venv
source venv/bin/activate   

- Install Dependencies
pip install -r requirements.txt

- Data Pipeline
Step 1: Crawl SHL Catalog 
Crawl SHL Catalog

Step 2: Clean Catalog
python crawler/clean_catalog.py

Step 3: Augment Catalog
python crawler/augment_catalog.py

- Embedding Generation
python embeddings/embed_catalog.py

- Recommendation Engine
python retrieval/recommender.py

- Evaluation
python evaluation/recall_at_k.py

- Submission CSV
python fix_predictions.py


- API Service (FastAPI)
1. Start API
uvicorn api.main:app --reload

2. Health Check
GET /health

3. Recommendation Endpoint
POST /recommend

- Frontend Demo
python -m streamlit run frontend/app.py

---

## Technologies Used
Python 3.13
FastAPI
Streamlit
SentenceTransformers
NumPy
Scikit-learn
Selenium
