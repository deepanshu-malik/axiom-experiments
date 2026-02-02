"""Compare multiple LLM models on the same query.

This script will be fully implemented in Phase 5.

Usage:
    python compare_models.py
"""

import asyncio
import json
import time
from pathlib import Path


async def compare_models_on_query(query: str):
    """Compare multiple models on the same query."""
    print(f"Query: {query}")
    print("-" * 50)
    print("Model comparison will be implemented in Phase 5")
    print("")
    print("Planned features:")
    print("  - Compare 4+ models (GPT-4o, GPT-4o-mini, Claude Sonnet, Claude Haiku)")
    print("  - Track latency, tokens, and cost")
    print("  - Display rich comparison table")
    print("  - Save results to JSON")


async def main():
    """Main entry point."""
    query = input("Enter query (or press Enter for default): ").strip()
    if not query:
        query = "What is FastAPI and how does it compare to Flask?"

    await compare_models_on_query(query)


if __name__ == "__main__":
    asyncio.run(main())
