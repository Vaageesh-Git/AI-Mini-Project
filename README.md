# Cold Case Detective — Evidence‑Grounded Q&A with RAG

This project is a **hands-on implementation of Retrieval Augmented Generation (RAG)** built to answer questions strictly from provided evidence files and **explicitly cite where each fact comes from**.

The idea is simple: treat the LLM like a careful detective, not a storyteller. Every answer must be backed by evidence, and every claim must point to a source file.

This repository focuses on **clarity over abstraction** — no heavy frameworks, no hidden magic — so the full RAG pipeline is easy to understand and explain.

---

## Why this project exists

Large Language Models are powerful, but by default they:

* Don’t know where facts come from
* Don’t distinguish evidence from guesses
* Can sound confident while being wrong

This project solves that by combining:

* Semantic retrieval (vector search)
* Explicit source tracking
* Strict prompt constraints

The result is a system that answers **only what the evidence supports**.

---

## What the system does

At a high level, the pipeline looks like this:

```
Evidence files → Structured documents → Vector search → Evidence‑aware prompt → LLM → Cited answer
```

Concretely, the system:

1. Loads multiple evidence files (witness statements, forensic reports, police logs)
2. Stores their content along with source metadata
3. Converts text into embeddings and indexes them using FAISS
4. Retrieves the most relevant evidence for a given question
5. Injects that evidence (with file names) into the LLM prompt
6. Generates an answer that explicitly cites the source files

---

## Project structure

```
cold_case/
│
├── evidence/                   # Raw case evidence (ground truth)
│   ├── witness_A.txt
│   ├── witness_B.txt
│   ├── forensics_report.txt
│   └── police_log.txt
│
├── src/
│   ├── ingest.py               # Phase 1: Load files + attach metadata
│   ├── vector_store.py         # Phase 2: Embeddings + FAISS similarity search
│   └── rag_pipeline.py         # Phase 3: LLM reasoning + citations
│
├── requirements.txt            # Project dependencies
├── .env                        # API keys (not committed)
├── .gitignore
└── README.md
```

---

## Setup

### 1. Create and activate a virtual environment

```bash
python3.10 -m venv venv
source venv/bin/activate
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Set your API key

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
```

The `.env` file is ignored by git to avoid leaking credentials.

---

## Running the project

### Phase 1 — Evidence ingestion

```bash
python src/ingest.py
```

This step loads the evidence files and converts each one into a structured object containing:

* `content` — the actual text
* `source` — the filename it came from

---

### Phase 2 — Vector search (no LLM involved)

```bash
python src/vector_store.py
```

This step verifies that semantic retrieval works correctly by returning the most relevant evidence for a query.

---

### Phase 3 — Full RAG pipeline (LLM + citations)

```bash
python src/rag_pipeline.py
```

Example output:

```
The car involved in the incident was red.
Source: witness_A.txt
Source: forensics_report.txt

The incident occurred at approximately 9:00 PM.
Source: witness_B.txt

Every statement in the answer is backed by one or more source files.

---

## Design choices

* **No LangChain or orchestration frameworks** — core logic implemented manually
* **FAISS** used for local, fast vector similarity search
* **Sentence‑Transformers** for embeddings
* **Groq LLM API** for low‑latency inference
* **Temperature set to 0** to reduce hallucinations
* Source metadata preserved through every stage of the pipeline

These choices make the system easy to debug, extend, and explain.

---

## Example questions

* What color was the car and how do we know?
* When did the incident occur?
* Which evidence supports the witness account?
* Is the witness testimony consistent with forensic findings?

---

## Key takeaway

This project demonstrates how to build a **trustworthy, evidence‑grounded RAG system** where answers are not just fluent, but verifiable.

---

## License

Built as a hands‑on exercise to deeply understand Retrieval Augmented Generation and source‑aware AI systems.
