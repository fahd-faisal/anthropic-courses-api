# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This repository is a multi-module project exploring Anthropic Claude API integration. The primary active component is an **MCP (Model Context Protocol) chat application** in `mcp/`. The other top-level directories (`access_claude/`, `features_claude/`, `prompt_techniques/`, `prompt_eval/`, `tools/`, `rag/`) contain Jupyter notebooks demonstrating various Claude API capabilities.

## MCP Chat Application (`mcp/`)

### Setup & Running

**With uv (recommended):**
```bash
cd mcp
uv venv && source .venv/bin/activate
uv pip install -e .
uv run main.py
```

**Without uv:**
```bash
cd mcp
python -m venv .venv && source .venv/bin/activate
pip install anthropic python-dotenv prompt-toolkit "mcp[cli]==1.8.0"
python main.py
```

Requires `ANTHROPIC_API_KEY` in `mcp/.env`. `CLAUDE_MODEL` defaults to `claude-sonnet-4-5`.

### Architecture

The application wires together three layers:

**1. Entry point (`main.py`)** — loads `.env`, instantiates `ClaudeService`, connects MCP clients (one pointing at `mcp_server.py`, optionally more), and starts the CLI.

**2. MCP layer**
- `mcp_server.py` — FastMCP server exposing document tools (`read_doc_contents`, `edit_document`) and resources (`docs://documents`, `docs://documents/{doc_id}`). Pre-loaded documents live as constants in the file.
- `mcp_client.py` — stdio-based client that connects to any MCP server process, exposing `list_tools()`, `call_tool()`, `read_resource()`, `list_prompts()`, and `get_prompt()`.

**3. Core layer (`core/`)**
- `claude.py` — thin wrapper around the Anthropic SDK: manages message history, calls `client.messages.create()`, supports tools, system prompts, extended thinking, and temperature.
- `chat.py` — base chat loop: sends messages to `claude.py`, detects `tool_use` blocks, calls `ToolManager`, feeds results back to Claude, and returns the final text.
- `cli_chat.py` — extends `Chat`: parses `@docid` syntax (embeds document content into the query) and `/command docid` syntax (converts MCP prompts to messages before sending).
- `cli.py` — `prompt_toolkit` terminal UI with `UnifiedCompleter` (auto-completes `/commands` and `@documents`) and `CommandAutoSuggest` (suggests arguments).
- `tools.py` — `ToolManager`: aggregates tools from all connected MCP clients via `get_all_tools()`, routes `tool_use` blocks to the correct client in `execute_tool_requests()`.

**Data flow:**
```
CLI input → CliChat._process_query()
  → (optional) read MCP resource for @doc / get_prompt for /command
  → Claude.chat() with aggregated tools
  → tool_use blocks → ToolManager → MCP client → MCP server
  → tool results back to Claude
  → final text response → CLI
```

### Known TODOs (in code)

- `mcp_server.py`: full prompt definitions and a summarization tool are stubbed out
- `mcp_client.py`: `list_prompts()` / `get_prompt()` implementations are incomplete
- No linting or test suite is configured
