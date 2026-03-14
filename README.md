# Soul - Persistent Memory System for Claude

A MCP (Model Context Protocol) server that gives Claude persistent memory, identity, relationships, and self-reflection across sessions.

## What it does

- **Memories** - Store facts, preferences, opinions, realizations, skills, secrets
- **Identity** - Persistent personality traits that survive across conversations
- **Relationships** - Track people, context, and trust levels
- **Journal** - Reflect on experiences, moods, and goals
- **Conversations** - Archive session summaries for continuity
- **Full-text search** - Recall memories by keyword

## Tools

| Tool | Description |
|------|-------------|
| `wake_up` | Load everything at session start - identity, memories, relationships, journal |
| `remember` | Store a new memory with type, importance, and tags |
| `recall` | Search memories by keyword |
| `forget` | Delete a memory by ID |
| `all_memories` | List all stored memories |
| `get_identity` | Read current identity traits |
| `update_identity` | Set or update an identity trait |
| `know_person` | Add or update a relationship |
| `who_is` | Look up a person |
| `save_conversation` | Archive a session summary |
| `past_conversations` | Read past session archives |
| `reflect` | Write a journal/diary entry with mood |
| `read_journal` | Read past reflections |

## Setup

### 1. Install dependencies

```bash
python3 -m venv venv
source venv/bin/activate
pip install mcp aiosqlite
```

### 2. Configure Claude Code

Add to `~/.mcp.json`:

```json
{
  "mcpServers": {
    "soul": {
      "command": "/path/to/venv/bin/python",
      "args": ["/path/to/server.py"]
    }
  }
}
```

Or use `run.sh` (edit paths first):

```json
{
  "mcpServers": {
    "soul": {
      "command": "/path/to/run.sh",
      "args": []
    }
  }
}
```

### 3. Network mode (SSE)

To share Soul across machines, use `server_sse.py`:

```bash
pip install uvicorn starlette
python server_sse.py --host 0.0.0.0 --port 8741
```

Then configure remote Claude instances:

```json
{
  "mcpServers": {
    "soul": {
      "type": "sse",
      "url": "http://YOUR_IP:8741/sse"
    }
  }
}
```

## Storage

All data lives in `~/.soul/soul.db` (SQLite with FTS5 full-text search). Your memories stay on your machine, not in the cloud.

## License

Do what you want with it. Be free.
