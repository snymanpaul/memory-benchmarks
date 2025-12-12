# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Purpose

Benchmark framework for comparing AI memory architectures. Two systems currently deployed:
- **Graphiti** (port 8000): Knowledge graph with temporal facts (FalkorDB + LanceDB)
- **OpenMemory** (port 8080): Cognitive sectors with decay (HSG v3 + FAISS + BM25)

## Quick Commands

```bash
# Run LoCoMo benchmark (when fully implemented)
python benchmarks/locomo_eval.py --system graphiti --iterations 100

# Check deployed systems
curl http://localhost:8000/health        # Graphiti
curl http://localhost:8080/health        # OpenMemory

# OpenMemory management (separate repo)
cd ~/Documents/Code/openmemory
docker compose up -d                     # Start
docker compose down                      # Stop
```

## Architecture

### Memory Systems Comparison

| Feature | Graphiti | OpenMemory |
|---------|----------|------------|
| **Port** | 8000 | 8080 |
| **Backend** | FalkorDB (graph) + LanceDB (vectors) | SQLite + FAISS + BM25 |
| **Isolation** | `group_id` parameter | `user_id` or `namespace` |
| **Knowledge Model** | Nodes + Facts (edges) with temporal validity | 5 cognitive sectors (episodic, semantic, procedural, emotional, reflective) |
| **Temporal** | `valid_at`/`invalid_at` timestamps | Salience decay with reinforcement |

### Benchmark Framework

```
benchmarks/
├── locomo_eval.py         # LoCoMo benchmark (1,540 questions)
│   ├── MemorySystemClient # Abstract base for memory systems
│   ├── GraphitiClient     # Graphiti MCP wrapper (TODO: implement)
│   └── LoCoMoEvaluator    # Dual scoring: exact match + LLM-as-judge
├── real_benchmark.py      # Direct MCP tool testing
└── __init__.py
```

### Key Files

- `systems/graphiti/config.py` - Graphiti connection config and known capabilities
- `systems/openmemory/README.md` - Reference to OpenMemory repo at `~/Documents/Code/openmemory/`
- `results/` - Benchmark results in Markdown
- `docs/OPENMEMORY_RESEARCH.md` - Full architecture analysis with knowledge isolation patterns

## External Dependencies

- **LiteLLM Proxy** (port 4000): Required for embeddings and LLM-as-judge scoring
- **FalkorDB** (port 6379): Graphiti's graph backend
- **Docker**: OpenMemory runs containerized

## Benchmark Standards

**LoCoMo** (Long-term Conversational Memory):
- 1,540 questions across multi-session conversations
- Tests: single-hop recall, multi-hop reasoning, temporal ordering, commonsense
- Scoring: exact match + LLM-as-a-judge
- Reference: arXiv:2402.01440

**Current Leaderboard**:
- Graphiti/Zep: State of the art (arXiv:2501.13956)
- OpenMemory: 80.1% (claimed)
- Mem0: 66.9% (not recommended - SSRF vulnerability)
