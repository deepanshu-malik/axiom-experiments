# Axiom Experiments

Jupyter notebooks and scripts for experimenting with Axiom's RAG system and comparing LLM models.

## Setup

```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install axiom-core in editable mode
pip install -e ../axiom-core
```

## Notebooks

| Notebook | Description |
|----------|-------------|
| `01_embedding_comparison.ipynb` | Compare different embedding models |
| `02_retrieval_strategies.ipynb` | Test semantic vs hybrid retrieval |
| `03_model_benchmarking.ipynb` | Compare LLM outputs and costs |
| `04_chunking_experiments.ipynb` | Test different chunking strategies |
| `05_mcp_protocol_exploration.ipynb` | Explore MCP protocol features |

## Scripts

| Script | Description |
|--------|-------------|
| `compare_models.py` | Side-by-side model comparison |
| `evaluate_rag.py` | RAG metrics (precision, recall) |
| `cost_analysis.py` | Token usage and cost tracking |
| `latency_benchmark.py` | Response time profiling |
| `index_documents.py` | Bulk document indexing |

## Usage

```bash
# Start Jupyter Lab
jupyter lab

# Run comparison script
python scripts/compare_models.py
```

## Results

Experiment outputs are saved to the `results/` directory.
