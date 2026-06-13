# Knowledge Assistant (RAG)

**Skill:** retrieval-augmented generation · **Module 3**

Answers questions like *"what blockers recurred last quarter?"* over your own project docs (charters, retros, risk registers) — grounded in those documents, with citations to the source file. Crucially, it **refuses** questions the docs can't answer instead of hallucinating.

## Why this matters
Off-the-shelf LLMs don't know your private data. RAG is how enterprise AI actually gets used. This shows I understand chunking, retrieval, grounding, citations, and the failure modes — and can speak to RAG-vs-fine-tuning tradeoffs in an interview.

## Run it
```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# add 5-10 of your own docs (.txt or .pdf) to docs/
python ingest.py      # builds the vector store once
python ask.py "what blockers recurred last quarter?"
```

## How it works
- `ingest.py` — loads docs, splits into ~800-char chunks (100 overlap), embeds, stores in a local Chroma DB.
- `ask.py` — embeds the question, retrieves top-k chunks, prompts the model to answer ONLY from that context and cite filenames.
- `RETRIEVAL_LOG.md` — log of cases where the wrong chunk was retrieved. This is your RAG eval set.

> The embedding + LLM wiring has `TODO` markers — fill in the exact lines from the DeepLearning.AI "LangChain: Chat with Your Data" course for your chosen provider, or paste the file to Claude and ask it to complete them.

## Tradeoffs / decisions
- Chunk size 800/overlap 100: balances context vs token cost. Document why you'd change it.
- Local Chroma (not a hosted vector DB): zero cost, runs offline, fine for a portfolio-scale corpus.
- RAG over fine-tuning: data changes often and we need traceable citations — fine-tuning fits neither.

## Definition of done
Real questions return correct, cited answers; out-of-scope questions are refused; `RETRIEVAL_LOG.md` lists retrieval failures with the wrong chunk identified.
