# AI Memory Architecture Research Summary

**Date**: 2025-12-11
**Updated**: 2025-12-12
**Goal**: Evaluate memory systems for potential deployment alongside Graphiti
**Outcome**: ✅ **OpenMemory deployed** for side-by-side comparison

## Executive Summary

Research revealed two key insights:
1. **Graphiti IS Zep's open-source memory engine** - your deployment uses state-of-the-art technology
2. **OpenMemory (CaviraOSS)** is now deployed on port 8080 for comparison - different architecture (cognitive sectors vs knowledge graph)

## Research Findings

### 1. Graphiti = Zep's Core Technology

| Aspect | Zep Cloud | Graphiti OSS |
|--------|-----------|--------------|
| **What it is** | Managed platform | Open-source engine |
| **Architecture** | Temporal knowledge graph | Same |
| **Performance** | Sub-200ms production | Configurable |
| **Paper** | arXiv:2501.13956 | Same |
| **You have** | ❌ | ✅ Already deployed |

**Source**: Graphiti README explicitly states "Graphiti is the open-source knowledge graph framework that powers Zep."

### 2. Benchmark Landscape

| System | LoCoMo Score | Status | Recommendation |
|--------|-------------|--------|----------------|
| **Graphiti/Zep** | State of Art | ✅ Port 8000 | Keep (baseline) |
| **OpenMemory** | 80.1% (claimed) | ✅ Port 8080 | Deployed for comparison |
| Mem0 | 66.9% | ⚠️ Pre-1.0 | Skip (SSRF vuln) |

**Update 2025-12-12**: OpenMemory (CaviraOSS) is now deployed and benchmarked. Both systems achieved 100% on simple query tests.

### 3. Mem0 Evaluation

**Verdict**: Not recommended for deployment

| Criterion | Finding |
|-----------|---------|
| Version | v0.1.101 (pre-1.0) |
| Security | Active SSRF vulnerability (#3823) |
| Accuracy | 66.9% LoCoMo (lowest verified) |
| Docker | No official deployment guide |
| MCP Server | Coding preferences only |

### 4. Your Current Stack

```
PaulOS Memory Architecture (Production)
├── graphiti-memory MCP (http://localhost:8000/mcp)
│   ├── 8 tools: add_memory, search_memory_facts, search_nodes, etc.
│   └── Temporal validity: valid_at/invalid_at tracking
├── FalkorDB (port 6379)
│   └── 496x faster than Neo4j, sub-millisecond queries
├── LanceDB (embedded vectors)
└── LiteLLM Proxy (port 4000)
    ├── gpt-5-nano (extraction)
    └── text-embedding-3-small (embeddings)
```

**Known Performance**: 0.49-0.85ms graph query latency (validated)

## Recommendations

### Current State (2025-12-12)

Two memory systems are now running side-by-side:

| System | Port | Architecture | Use For |
|--------|------|--------------|---------|
| **Graphiti** | 8000 | Knowledge graph (nodes + facts) | Long-term knowledge, relationships |
| **OpenMemory** | 8080 | Cognitive sectors (5 types) | Session memory, research collection |

### Next Steps

1. **Run full LoCoMo benchmark** on both systems for official comparison
2. **Test multi-project isolation** with real research data
3. **Evaluate which architecture suits which use case**:
   - Graphiti: Better for entity relationships (who works where, who knows whom)
   - OpenMemory: Better for categorized knowledge (facts vs events vs procedures)

## Research Sources

| Report | Location |
|--------|----------|
| Mem0 Analysis | `PaulOS/docs/work/research/reports/2025-12-11_mem0-ai-memory-layer-comprehensive-analysis.md` |
| OpenMemory/Benchmarking | `PaulOS/docs/work/research/reports/2025-12-11_openmemory-ai-memory-benchmarking.md` |
| Graphiti README | `~/Documents/Code/graphiti-mcp/README.md` |

## Cost Summary

| Research Phase | Cost |
|----------------|------|
| Mem0 Deep Dive | $0.08 |
| OpenMemory/Benchmarking | $0.24 |
| Zep/Graphiti Analysis | $0.00 (used existing docs) |
| VAC Memory | $0.00 (script not executed) |
| **Total** | **$0.32** |

## Conclusion

The research journey led to valuable insights:

1. **Graphiti is state-of-the-art** - it's the engine behind Zep's production platform
2. **OpenMemory offers a different paradigm** - cognitive memory sectors vs knowledge graphs
3. **Both are now deployed** for side-by-side comparison

Having two complementary systems provides:
- **Graphiti**: Best for relational knowledge (entity graphs, temporal facts)
- **OpenMemory**: Best for categorized knowledge (episodic vs semantic vs procedural)

See `results/2025-12-11_openmemory_vs_graphiti.md` for detailed benchmark comparison.
