# axiom-experiments

Jupyter notebooks for validating RAG design decisions before they are built into `axiom-core`.

---

## Notebook Index

| # | Notebook | What it answers | Status |
|---|----------|-----------------|--------|
| 00 | `00_ollama_local_models.ipynb` | Can Ollama run local models well enough? | ✅ Complete |
| 01 | `01_model_testing.ipynb` | Which LLM provider gives the best results for Axiom? | ✅ Complete |
| 02 | `02_embedding_comparison.ipynb` | Which embedding model to use for ChromaDB? | ✅ Complete |
| 03 | `03_chunking_experiments.ipynb` | What chunk size and overlap work best? | ✅ Complete |
| 04 | `04_retrieval_strategies.ipynb` | Semantic vs keyword vs hybrid — which retriever wins? | ✅ Complete |
| 05 | `05_rag_pipeline.ipynb` | Does the end-to-end pipeline produce accurate answers? | ✅ Complete |
| 06 | `06_mcp_integration.ipynb` | Can we call MCP tools from within the RAG pipeline? | ✅ Complete |

Detailed per-notebook guides: [Notebooks Reference](notebooks.md)

---

## Repository Structure

```
axiom-experiments/
├── notebooks/
│   ├── 00_ollama_local_models.ipynb
│   ├── 01_model_testing.ipynb
│   ├── 02_embedding_comparison.ipynb
│   ├── 03_chunking_experiments.ipynb
│   ├── 04_retrieval_strategies.ipynb
│   ├── 05_rag_pipeline.ipynb
│   └── 06_mcp_integration.ipynb
├── scripts/
│   └── index_documents.py     ← indexes a directory into ChromaDB
├── shared/                    ← utility code shared across notebooks
├── docs/                      ← You are here
├── .env.example
└── pyproject.toml
```

---

## Quick Start

```bash
cd axiom-experiments
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

cp .env.example .env
# Add OPENAI_API_KEY (and optionally ANTHROPIC_API_KEY)

jupyter lab
```

Open any notebook in `notebooks/` and run all cells.

---

## Experiments → Core Mapping

Each notebook produces a decision that drives a specific module in `axiom-core`:

| Notebook | Decision | axiom-core module |
|----------|----------|-------------------|
| `01_model_testing` | Default provider + model | `models/router.py` |
| `02_embedding_comparison` | Embedding model name | `config/settings.py` → `EMBEDDING_MODEL` |
| `03_chunking_experiments` | `CHUNK_SIZE`, `CHUNK_OVERLAP` | `config/settings.py`, `vectorstore/indexer.py` |
| `04_retrieval_strategies` | Retriever type, hybrid alpha | `rag/retrievers/hybrid.py` |
| `05_rag_pipeline` | Prompt template | `rag/engine.py` |
| `06_mcp_integration` | MCP tool-calling pattern | `mcp/manager.py` |

When a notebook produces a clear result, move the validated logic to `axiom-core` and mark the phase complete.

---

## Running the Indexing Script

```bash
# Index your axiom workspace into ChromaDB
python scripts/index_documents.py ~/axiom

# Re-index after changes (clears first)
python scripts/index_documents.py ~/axiom --clear
```

---

## Related Project Docs

- [Experiments Overview](../../axiom-core/docs/experiments/overview.md)
- [Notebook Guides](../../axiom-core/docs/experiments/notebooks.md)
- [RAG Pipeline](../../axiom-core/docs/rag/pipeline.md)
- [axiom-core](../../axiom-core/docs/index.md)
