# Experiments Overview

Axiom follows an **experiments-first** development philosophy: nothing gets built into `axiom-core` without first being validated in `axiom-experiments`.

---

## The Philosophy

Building RAG systems involves many decisions with non-obvious tradeoffs:

- Which chunking strategy produces the best retrieval?
- Does `text-embedding-3-large` actually outperform `text-embedding-3-small` for code?
- Is hybrid retrieval worth the added complexity over pure semantic search?
- Does `gpt-4o-mini` answer as well as `gpt-4o` for 10× less cost?

Without experiments, you're guessing. With them, you have data.

---

## Experiments → Core

```
axiom-experiments                    axiom-core
─────────────────                    ──────────
01_model_testing.ipynb           →   models/openai_models.py
                                     models/anthropic_models.py

02_embedding_comparison.ipynb    →   vectorstore/chroma.py
                                     (embedding model selection)

03_chunking_experiments.ipynb    →   vectorstore/indexer.py
                                     (chunk_size, chunk_overlap, strategy)

04_retrieval_strategies.ipynb    →   rag/retrievers/
                                     (semantic.py, hybrid.py, keyword.py)

05_rag_pipeline.ipynb            →   rag/engine.py
                                     (prompt template, top_k, reranking)

06_mcp_integration.ipynb         →   mcp/manager.py
                                     (MCP client + RAG integration)
```

Each notebook answers a specific question. Each answer becomes a production implementation decision.

---

## When to Move to axiom-core

Move to implementing a component in `axiom-core` when you can answer **YES** to all of these:

| Question | Check |
|----------|-------|
| Have you tested all viable options? | e.g. all three chunking strategies |
| Do you have data supporting your choice? | Not just "it felt better" |
| Do you understand the cost implications? | Per-query and per-indexing-run |
| Have you identified edge cases? | Empty results, very long files, binary files |
| Are you happy with the quality? | Measured on test queries, not just one example |

---

## The Experiments Environment

`axiom-experiments` is intentionally **isolated from `axiom-core`**. It has its own:
- Virtual environment (`.venv`)
- Dependencies (`requirements.txt`)
- Environment variables (`.env`)

This means experiments run independently — you don't need `axiom-core` to be working to run notebooks. It also means experiments can use different package versions without affecting the production code.

---

## Results and Reproducibility

Every experiment notebook saves results to `axiom-experiments/results/`:

```
results/
├── model_comparison_20250201.json
├── embedding_comparison_20250202.json
├── chunking_strategies_20250203.json
└── retrieval_benchmark_20250204.json
```

These files are gitignored (they contain API responses) but document your decisions. When someone asks "why did you choose hybrid retrieval?", point to the JSON.

---

## Running Without API Keys

Not all notebooks require API keys:

| Notebook | OpenAI key | Anthropic key | Ollama |
|----------|-----------|---------------|--------|
| `00_ollama_local_models` | ❌ | ❌ | ✅ required |
| `01_model_testing` | ✅ | ✅ optional | ❌ |
| `02_embedding_comparison` | ✅ for OpenAI | ❌ | ❌ |
| `03_chunking_experiments` | ✅ for embeddings | ❌ | ❌ |
| `04_retrieval_strategies` | ✅ | ❌ | ❌ |
| `05_rag_pipeline` | ✅ | ❌ | ❌ |
| `06_mcp_integration` | ✅ | ❌ | ❌ |

Start with `00_ollama_local_models` if you want to experiment without any API costs.

---

→ **Next:** [Notebooks Guide](notebooks.md)

**Related:** [Architecture Overview](../../axiom-core/docs/architecture/overview.md) · [Model Layer Overview](../../axiom-core/docs/models/overview.md) · [Chunking Strategies](../../axiom-core/docs/rag/chunking.md)
