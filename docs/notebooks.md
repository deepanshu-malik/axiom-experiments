# Notebooks Reference

Operational guide for each experiment notebook in `axiom-experiments/notebooks/`.

For the philosophy behind experiments-first development, see [Experiments Overview](../../axiom-core/docs/experiments/overview.md).

---

## `00_ollama_local_models.ipynb`

**Question:** Can Ollama run local models well enough to be a useful fallback?

**What it does:**
- Installs and starts an Ollama server locally
- Pulls `llama3.2` and `mistral` models
- Runs 5 sample prompts and compares response quality
- Measures latency and resource usage (CPU/RAM)

**What you learn:**
- Ollama response latency on your hardware (expect 3–15s per query)
- Whether a local model is sufficient for development (avoids API costs)
- How to call Ollama via its REST API and LangChain

**Key decision:**
Use Ollama (`llama3.2:3b`) for local development and offline testing. Use OpenAI `gpt-4o-mini` in production.

**Prerequisites:**
- [Ollama installed](https://ollama.com) and running (`ollama serve`)
- No API keys needed

---

## `01_model_testing.ipynb`

**Question:** Which LLM provider gives the best results for Axiom's RAG use case?

**What it does:**
- Sends a fixed set of 10 test queries to OpenAI, Anthropic, and Ollama
- Measures: answer quality, latency, token count, cost per query
- Builds a comparison table
- Tests streaming responses

**What you learn:**
- Practical cost difference between providers on realistic queries
- Which model handles long-context RAG prompts best
- How `BaseLLM.generate()` is implemented for each provider

**Key decision:**
Default to `gpt-4o-mini` (low cost, good quality). Anthropic `claude-haiku` as an alternative. Ollama for local dev.

**Prerequisites:**
- `OPENAI_API_KEY` in `.env`
- Optionally `ANTHROPIC_API_KEY`
- Ollama running for local model tests

→ Feeds into: `axiom-core/src/axiom/models/` — [Models Reference](../../axiom-core/docs/models.md)

---

## `02_embedding_comparison.ipynb`

**Question:** Which OpenAI embedding model produces the best retrieval quality?

**What it does:**
- Indexes the same 50-document corpus with three embedding models:
  - `text-embedding-ada-002` (legacy)
  - `text-embedding-3-small` (default)
  - `text-embedding-3-large` (high quality)
- Runs 20 test queries and scores top-5 retrieval accuracy
- Compares embedding cost and vector dimensions

**What you learn:**
- `text-embedding-3-small` hits the best cost/quality balance
- Larger dimension vectors don't always outperform smaller ones on this corpus
- Changing embedding models requires re-indexing all documents

**Key decision:**
Use `text-embedding-3-small` (1536 dimensions). Only upgrade to `3-large` if retrieval quality is insufficient.

**Prerequisites:**
- `OPENAI_API_KEY` in `.env`
- ChromaDB: `pip install chromadb`

→ Feeds into: `EMBEDDING_MODEL` in `axiom-core/src/axiom/config/settings.py`

---

## `03_chunking_experiments.ipynb`

**Question:** What chunk size and overlap produce the best retrieval?

**What it does:**
- Indexes the same corpus with 6 different `(chunk_size, overlap)` combinations:
  - `(256, 0)`, `(512, 50)`, `(1000, 200)`, `(1500, 300)`, `(2000, 400)`
- For each configuration, runs 20 retrieval queries and scores precision@5
- Visualises the trade-off: more chunks = more context; fewer chunks = noisier matches

**What you learn:**
- Sweet spot for markdown/code documents: `chunk_size=1000`, `chunk_overlap=200`
- Very small chunks (256) lose context; very large chunks (2000) dilute relevance scores
- `RecursiveCharacterTextSplitter` with `\n\n → \n → ". " → " "` separators preserves structure best

**Key decision:**
Default to `CHUNK_SIZE=1000`, `CHUNK_OVERLAP=200`. These are configurable in `.env`.

**Prerequisites:**
- `OPENAI_API_KEY` in `.env`
- ChromaDB

→ Feeds into: `axiom-core/src/axiom/vectorstore/indexer.py` — [Vector Store Reference](../../axiom-core/docs/vectorstore.md)

---

## `04_retrieval_strategies.ipynb`

**Question:** Semantic search, BM25 keyword search, or hybrid — which retriever gives the best results?

**What it does:**
- Implements all three retrievers from scratch
- Runs a 30-query evaluation suite:
  - Exact keyword queries (e.g. "BM25 Okapi")
  - Semantic / paraphrase queries (e.g. "how does term frequency scoring work")
  - Mixed queries
- Scores each retriever: precision@5, recall@5, MRR
- Tunes hybrid alpha from 0.0 → 1.0 in 0.1 steps

**What you learn:**
- BM25 dominates on exact keyword queries; semantic search dominates on paraphrase queries
- Hybrid with `alpha=0.7` (70% semantic, 30% BM25) beats either strategy alone
- BM25 scores are not normalised — combining with cosine similarity requires care

**Key decision:**
Use `HybridRetriever` with `alpha=0.7` as the default. Expose `RETRIEVER_STRATEGY` and `HYBRID_ALPHA` as env vars.

**Prerequisites:**
- `OPENAI_API_KEY` in `.env`
- `rank_bm25`: `pip install rank-bm25`

→ Feeds into: `axiom-core/src/axiom/rag/retrievers/` — [RAG Engine Reference](../../axiom-core/docs/rag-engine.md)

---

## `05_rag_pipeline.ipynb`

**Question:** Does the full end-to-end RAG pipeline produce accurate answers on our corpus?

**What it does:**
- Wires together: `DocumentIndexer` → `ChromaVectorStore` → `HybridRetriever` → prompt → `OpenAIModel`
- Indexes the `axiom-core/docs/` directory
- Runs 15 questions with known answers
- Evaluates: answer accuracy, source citation quality, latency, cost

**What you learn:**
- The prompt template that produces well-cited, on-topic answers
- How top-k affects answer quality (k=5 is the sweet spot for this corpus)
- How much the RAG pipeline costs per query end-to-end (~$0.001–0.003)

**Key decision:**
Finalised prompt template (verbatim in `rag/engine.py`). Default `top_k=5`.

**Prerequisites:**
- `OPENAI_API_KEY` in `.env`
- ChromaDB, rank-bm25

→ Feeds into: `axiom-core/src/axiom/rag/engine.py` — [RAG Engine Reference](../../axiom-core/docs/rag-engine.md)

---

## `06_mcp_integration.ipynb`

**Question:** Can we call MCP tools (filesystem server) from within the RAG query pipeline?

**What it does:**
- Starts the filesystem MCP server as a subprocess
- Connects via FastMCP's in-process client
- Tests calling `read_file`, `list_directory`, and `search_files` tools programmatically
- Explores augmenting RAG context with live file content from MCP

**What you learn:**
- How to spawn and connect to an MCP server from Python
- FastMCP's `Client` API and how to call tools + read resources
- The latency overhead of MCP tool calls (~50–200ms)
- Pattern for routing queries to MCP vs vector store

**Key decision:**
`MCPManager` wraps `fastmcp.Client` per server. Tool calls are async and short-lived (open → call → close).

**Prerequisites:**
- `axiom-mcp-servers` running (filesystem server)
- `fastmcp`: `pip install fastmcp`

→ Feeds into: `axiom-core/src/axiom/mcp/` — [RAG Engine Reference — MCP](../../axiom-core/docs/rag-engine.md#mcp-client-manager)

---

## Running All Notebooks

```bash
cd axiom-experiments
source .venv/bin/activate

# Run a single notebook non-interactively (CI-friendly)
jupyter nbconvert --to notebook --execute notebooks/01_model_testing.ipynb

# Or open them interactively
jupyter lab
```

---

## Related Docs

- [Experiments Overview](../../axiom-core/docs/experiments/overview.md)
- [axiom-experiments index](index.md)
- [RAG Pipeline](../../axiom-core/docs/rag/pipeline.md)
- [Models Reference](../../axiom-core/docs/models.md)
