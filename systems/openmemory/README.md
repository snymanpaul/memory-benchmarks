# OpenMemory Reference

**Actual Repo Location**: `~/Documents/Code/openmemory/`

## Quick Reference

- **Port**: 8080
- **Health Check**: `curl http://localhost:8080/health`
- **Version**: 2.0-hsg-tiered (CaviraOSS)

## Start/Stop

```bash
cd ~/Documents/Code/openmemory
docker compose up -d      # Start
docker compose down       # Stop
docker compose logs -f    # View logs
```

## Key Configuration

Located at `~/Documents/Code/openmemory/.env`:

```
OM_PORT=8080
OM_TIER=deep
OM_EMBEDDINGS=openai
OM_OPENAI_BASE_URL=http://host.docker.internal:4000/v1
```

## API Quick Reference

| Endpoint | Purpose |
|----------|---------|
| `POST /memory/add` | Store memory (use `user_id` for project isolation) |
| `POST /memory/query` | Query memories (use `filters.user_id` for scoping) |
| `GET /memory/all?user_id=X` | List project memories |

## Architecture

- **5 Memory Sectors**: episodic, semantic, procedural, emotional, reflective
- **Hybrid Retrieval**: FAISS vectors + BM25 lexical
- **Project Isolation**: `user_id` parameter

See `docs/OPENMEMORY_RESEARCH.md` for full architecture details.
