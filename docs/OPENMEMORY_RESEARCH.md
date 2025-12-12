# OpenMemory Deep Research

**Date**: 2025-12-11
**Updated**: 2025-12-12
**Status**: ✅ DEPLOYED - Running on port 8080 alongside Graphiti

## Summary: Two Different "OpenMemory" Projects

| Project | LoCoMo Score | Architecture | Status |
|---------|--------------|--------------|--------|
| **CaviraOSS/OpenMemory** | **80.1%** | HSG v3 + FAISS + BM25 + MCA | Production-ready |
| **Mem0's OpenMemory** | Not published | Postgres + Qdrant | MCP server only |

---

## CaviraOSS/OpenMemory (The 80.1% System)

**GitHub**: [CaviraOSS/OpenMemory](https://github.com/CaviraOSS/OpenMemory)
**HN Discussion**: [Show HN: Memory System Hitting 80.1% Accuracy](https://news.ycombinator.com/item?id=46048170)
**License**: Apache 2.0

### Architecture: Hierarchical Semantic Graph (HSG) v3

```
Input → Sectorization → Per-Sector Embeddings → Vector Search
                                                      ↓
                         Waypoint Graph Expansion ← BM25 Lexical Match
                                                      ↓
                         Composite Ranking (similarity + salience + recency + weight)
                                                      ↓
                         Temporal Adjustment → Explainable Recall Traces
```

**Core Components**:
- **FAISS**: Vector similarity search
- **BM25**: Lexical/keyword matching
- **MCA**: Symbolic ranking layer (Multi-Criteria Aggregation)
- **GPT-4o-mini**: Answer generation (temperature 0 for determinism)

### 5 Memory Sectors

| Sector | Purpose |
|--------|---------|
| **Episodic** | Time-bound events |
| **Semantic** | Timeless facts/knowledge |
| **Procedural** | Skills and action patterns |
| **Emotional** | Sentiment and affective states |
| **Reflective** | Meta-cognitive insights |

### Verified Benchmarks

| Metric | Value | Notes |
|--------|-------|-------|
| **LoCoMo Accuracy** | **80.1%** | 10 runs × 10 conversations, isolated |
| Recall Latency | 115ms avg | @ 100k nodes |
| Throughput | 338 QPS | 8 workers, P95: 103ms |
| Scoring Speed | 7.9ms/item | @ 10k+ entries |
| Recall@5 | 95% | Top-5 retrieval accuracy |

**LoCoMo Test Details**:
- 1,540 questions total
- Full isolation (no cross-contamination between runs)
- GPT-4o-mini at temperature 0
- Deterministic, reproducible results

### Installation Options

**1. Python SDK**:
```bash
pip install openmemory-py
```

**2. JavaScript SDK**:
```bash
npm install openmemory-js
```

**3. Docker Deployment**:
```bash
git clone https://github.com/caviraoss/openmemory.git
cd openmemory
docker compose up --build -d
# Server runs on port 8080
```

**4. Source (Development)**:
```bash
git clone https://github.com/caviraoss/openmemory.git
cd backend && npm install && npm run dev
```

### MCP Integration

Tools available:
- `openmemory_query` - Search memory
- `openmemory_store` - Store memory
- Plus CLI tool (`opm`) and VS Code extension

### Database Support

- **SQLite** (default, local storage)
- **PostgreSQL** (multi-user deployments)
- Temporal graph tables for fact/edge storage with `valid_from`/`valid_to`

### Migration Support

Can import from:
- Mem0
- Zep
- Supermemory

---

## Mem0's OpenMemory (Different Project)

**Docs**: [docs.mem0.ai/openmemory](https://docs.mem0.ai/openmemory/overview)
**License**: Mem0's license

### Architecture

- **Postgres**: Relational metadata
- **Qdrant**: Vector search
- Local-first, privacy-focused

### MCP Tools

- `add_memories`
- `search_memory`
- `list_memories`
- `delete_all_memories`

### Installation

```bash
curl -sL https://raw.githubusercontent.com/mem0ai/mem0/main/openmemory/run.sh | OPENAI_API_KEY=your_key bash
```

- Server: http://localhost:8765
- UI: http://localhost:3000

### No Published Benchmarks

---

## LoCoMo Benchmark Explained

**Source**: [snap-research.github.io/locomo](https://snap-research.github.io/locomo/)

### What It Tests

| Task | Description |
|------|-------------|
| **Question Answering** | Single-hop, multi-hop, temporal, commonsense, adversarial |
| **Event Graph Summarization** | Causal/temporal connections |
| **Multimodal Dialog Generation** | Responses with visual content |

### Dataset Structure

- **300 turns** per conversation (average)
- **9,000 tokens** per conversation
- Up to **35 sessions** per dialogue
- Personas + temporal event graphs
- Multimodal elements (images)
- Human-annotated

### Scoring

- QA tasks: F1-score
- Multimodal: MM-Relevance
- Human performance = ceiling

### Key Finding

> "Long-context LLMs and RAG methods improve memory performance (22-66% gains) but lag significantly behind humans (56% gap), particularly on temporal reasoning (73% gap)."

---

## Comparison Matrix

| Dimension | CaviraOSS/OpenMemory | Graphiti | Mem0 |
|-----------|---------------------|----------|------|
| **LoCoMo Score** | **80.1%** | Unknown | 66.9% |
| **Architecture** | HSG v3 + FAISS + BM25 | FalkorDB + LanceDB | Vector + Graph |
| **Latency** | 115ms (100k nodes) | 3-6ms (actual test) | 250ms |
| **Docker** | ✅ Yes | ✅ Yes | ❌ No guide |
| **Python SDK** | ✅ openmemory-py | ✅ graphiti-core | ✅ mem0ai |
| **MCP Server** | ✅ Yes | ✅ Yes | ✅ Limited |
| **Memory Sectors** | 5 (episodic, semantic, etc.) | Nodes + Facts | 4 types |
| **Temporal** | ✅ valid_from/valid_to | ✅ valid_at/invalid_at | ✅ Decay |
| **License** | Apache 2.0 | Apache 2.0 | Mixed |

---

## Recommendation

**Deploy CaviraOSS/OpenMemory for side-by-side comparison**:

1. It has **verified 80.1% LoCoMo** (vs your Graphiti which is untested)
2. Docker deployment available
3. Python SDK for benchmarking
4. MCP integration for Claude Code
5. Apache 2.0 license

### Proposed Test

```bash
# Deploy OpenMemory alongside Graphiti
cd ~/Documents/Code/memory-benchmarks/systems/openmemory
git clone https://github.com/caviraoss/openmemory.git .
docker compose up --build -d

# Run same queries against both systems
# Compare accuracy and latency
```

---

## Knowledge Organization Architecture (NEW)

OpenMemory supports **two complementary isolation models** for organizing knowledge across projects:

### Isolation Model 1: `user_id` (Standard API)

```
POST /memory/add
{
    "content": "AWS Bedrock supports Claude 3.5 Sonnet...",
    "user_id": "aws-agent-one",    ← PROJECT ISOLATION
    "tags": ["aws", "bedrock"]
}

POST /memory/query
{
    "query": "What LLMs does Bedrock support?",
    "filters": { "user_id": "aws-agent-one" }  ← SCOPED SEARCH
}
```

### Isolation Model 2: `namespace` + `graph_id` (LangGraph API)

```
POST /lgm/store
{
    "content": "Flowwise nodes can be chained...",
    "namespace": "flowwise-labs",      ← PROJECT ISOLATION
    "graph_id": "research-phase-1",    ← OPTIONAL SUB-GROUP
    "node": "knowledge"
}
```

### Memory Sectors (Orthogonal to Projects)

Within each project, memories are auto-classified into **5 cognitive sectors**:

| Sector | Purpose | Decay Rate | Example |
|--------|---------|------------|---------|
| **Semantic** | Facts, concepts | 0.005/day | "Bedrock supports Claude 3.5" |
| **Episodic** | Events, experiences | 0.015/day | "On Dec 11, I tested the API..." |
| **Procedural** | How-to, processes | 0.008/day | "To deploy: run `cdk deploy`" |
| **Emotional** | Preferences, sentiments | 0.02/day | "This approach feels cleaner" |
| **Reflective** | Meta-insights | 0.001/day | "Pattern: always version APIs" |

### Database Schema

```sql
CREATE TABLE openmemory_memories (
    id UUID PRIMARY KEY,
    user_id TEXT,              -- ← PROJECT ISOLATION
    primary_sector TEXT,       -- semantic/episodic/procedural/emotional/reflective
    content TEXT,
    meta TEXT,                 -- JSON with lgm.namespace, lgm.graph_id
    salience REAL,             -- importance score (decays over time)
    decay_lambda REAL          -- sector-specific decay rate
);

CREATE INDEX idx_memories_user ON openmemory_memories(user_id);
```

### Comparison with Graphiti

| Feature | OpenMemory | Graphiti |
|---------|------------|----------|
| **Project Isolation** | `user_id` or `namespace` | `group_id` |
| **Knowledge Types** | 5 cognitive sectors | Nodes + Facts (graph) |
| **Temporal** | Decay (salience fades) | valid_at/invalid_at |
| **Query** | Vector + BM25 hybrid | Graph traversal + vector |

---

## Sources

- [CaviraOSS/OpenMemory GitHub](https://github.com/CaviraOSS/OpenMemory)
- [HN: Memory System Hitting 80.1%](https://news.ycombinator.com/item?id=46048170)
- [LoCoMo Benchmark](https://snap-research.github.io/locomo/)
- [Mem0 OpenMemory Docs](https://docs.mem0.ai/openmemory/overview)
- [AIMultiple Memory MCP Benchmark](https://research.aimultiple.com/memory-mcp/)
