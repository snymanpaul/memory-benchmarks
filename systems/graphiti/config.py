# Graphiti configuration for benchmarking
"""
Connects to existing PaulOS Graphiti deployment.

Deployment Details:
- MCP Server: graphiti-memory (HTTP/SSE)
- Port: 8000
- Backend: FalkorDB (6379) + LanceDB
- LLM: LiteLLM proxy (4000)
"""

GRAPHITI_CONFIG = {
    "name": "graphiti",
    "display_name": "Graphiti (FalkorDB + LanceDB)",
    "mcp_url": "http://localhost:8000/mcp",
    "falkordb_port": 6379,
    "litellm_port": 4000,

    # Known capabilities
    "tools": [
        "add_memory",
        "search_memory_facts",
        "search_nodes",
        "get_episodes",
        "delete_episode",
        "get_entity_edge",
        "delete_entity_edge",
        "get_status",
        "clear_graph",
    ],

    # Performance baselines (from production)
    "known_latency_ms": {
        "graph_query": 0.49,  # Sub-millisecond validated
        "graph_query_max": 0.85,
    },

    # Benchmark status
    "locomo_score": None,  # TBD - needs benchmarking
    "longmemeval_score": None,  # TBD
}
