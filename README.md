# Axiom Experiments

Jupyter notebooks and scripts for experimenting with LLM models, embeddings, and RAG strategies before building the production API.

## Philosophy

**Test everything here first, then build in axiom-core.**

```
Experiment → Validate → Decide → Implement
```

## Setup

### 1. Create Virtual Environment

```bash
cd axiom-experiments
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Keys

```bash
cp .env.example .env
# Edit .env and add your API keys
```

### 4. (Optional) Install Ollama for Local Models

```bash
# macOS/Linux
curl -fsSL https://ollama.com/install.sh | sh

# Pull models
ollama pull llama3.2
ollama pull qwen2.5
```

### 5. Start Jupyter

```bash
jupyter lab
```

## Notebooks

Run these in order for best understanding:

| # | Notebook | Description | Status |
|---|----------|-------------|--------|
| 1 | `01_model_testing.ipynb` | Test LLM providers (OpenAI, Anthropic, Ollama) | 🔄 |
| 2 | `02_embedding_comparison.ipynb` | Compare embedding models | 🔲 |
| 3 | `03_chunking_experiments.ipynb` | Test document chunking strategies | 🔲 |
| 4 | `04_retrieval_strategies.ipynb` | Compare semantic, keyword, hybrid | 🔲 |
| 5 | `05_rag_pipeline.ipynb` | Full RAG implementation | 🔲 |
| 6 | `06_mcp_integration.ipynb` | Integrate with MCP filesystem server | 🔲 |

## What Each Notebook Covers

### 01_model_testing.ipynb
- Direct API calls to OpenAI, Anthropic, Ollama
- LangChain wrappers for unified interface
- Measure: latency, token usage, cost
- Test streaming responses
- Compare output quality

### 02_embedding_comparison.ipynb
- OpenAI embeddings (text-embedding-3-small/large)
- Sentence-transformers (local, free)
- Similarity calculations
- Performance benchmarks

### 03_chunking_experiments.ipynb
- Fixed-size chunking
- Recursive character splitting
- Semantic chunking (by meaning)
- Code-aware chunking (for source files)
- Impact on retrieval quality

### 04_retrieval_strategies.ipynb
- Pure semantic search (vector similarity)
- BM25 keyword search
- Hybrid search (combining both)
- Evaluation metrics

### 05_rag_pipeline.ipynb
- End-to-end RAG with ChromaDB
- Prompt templates
- Context window management
- Source citation

### 06_mcp_integration.ipynb
- Connect to filesystem MCP server
- Index local files
- RAG over your codebase

## Scripts

| Script | Description |
|--------|-------------|
| `compare_models.py` | CLI for quick model comparison |
| `index_documents.py` | Bulk document indexing |
| `cost_analysis.py` | Analyze experiment costs |

## Project Structure

```
axiom-experiments/
├── notebooks/
│   ├── 01_model_testing.ipynb
│   ├── 02_embedding_comparison.ipynb
│   ├── 03_chunking_experiments.ipynb
│   ├── 04_retrieval_strategies.ipynb
│   ├── 05_rag_pipeline.ipynb
│   └── 06_mcp_integration.ipynb
│
├── scripts/
│   ├── compare_models.py
│   ├── index_documents.py
│   └── cost_analysis.py
│
├── data/
│   └── sample_docs/          # Test documents
│
├── results/                  # Experiment outputs
│
├── requirements.txt
├── .env.example
└── README.md
```

## Decision Log

Track your decisions as you experiment:

| Decision | Options Tested | Winner | Reason |
|----------|---------------|--------|--------|
| LLM Provider | | | |
| Embedding Model | | | |
| Chunking Strategy | | | |
| Retrieval Method | | | |

## Moving to axiom-core

When ready to build the production API, you should have:

1. **Chosen LLM model(s)** - Primary + fallback
2. **Chosen embedding model** - Balance of quality/cost
3. **Decided chunking strategy** - Based on your content type
4. **Validated retrieval approach** - Semantic, hybrid, or keyword
5. **Tested full RAG pipeline** - End-to-end working
6. **Understood costs** - Per-query cost estimates

## Tips

- Start with small test sets before scaling
- Save experiment results to `results/` for comparison
- Use `rich` for pretty console output
- Track token usage to estimate costs
- Test with realistic queries from your use case
