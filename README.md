# Agent with ADK

A collection of AI agents built with Google ADK (Agent Development Kit) for learning and experimentation.

## Project Structure

Agents are organized in the `agents/` directory. Each agent has its own subdirectory, prefixed with the day it was built (e.g., `day1_simple`, `day2_mcp`).

```
agents/
├── day1_simple/
│   ├── __init__.py
│   └── agent.py
├── day1_research/
│   ├── __init__.py
│   └── agent.py
├── day2_currency/
│   ├── __init__.py
│   └── agent.py
└── ... (and so on for every agent)
```

Each agent directory contains:
- `agent.py` - The agent definition and `App` instance (exported as `app`)
- `__init__.py` - Exports the `app` for `adk web` compatibility

## Usage

### Interactive Testing with `adk web`

Use `adk web` for interactive testing and debugging of agents through a web interface.

**Basic usage:**
```bash
# Start the web interface with all available agents
uv run adk web agents
```

**Available agents:**
- `day1_simple` - Simple helpful assistant with Google Search
- `day1_research` - Research and summarize agent
- `day1_blog` - Blog post writing agent
- `day1_multi` - Multi-topic research agent
- `day1_loop` - Loop workflow agent for iterative refinement
- `day2_currency` - Currency conversion agent
- `day2_mcp` - MCP image generation agent

**Example:**
```bash
# Start the web interface
uv run adk web agents
```

The web interface will be available at `http://127.0.0.1:8000` (or the port shown in the terminal). You can select which agent to use from the web interface.

### Command-Line Execution with `main.py`

Use `main.py` for programmatic execution of agents from the command line.

**Basic usage:**
```bash
uv run python main.py <agent_name> "<prompt>"
```

**Options:**
- `--verbose` - Enable verbose output for debugging

**Available agents:** Same as above (day1_simple, day1_research, day1_blog, day1_multi, day1_loop, day2_currency, day2_mcp)

**Examples:**
```bash
# Run the simple agent
uv run python main.py day1_simple "What is your name?"

# Run the currency agent with verbose output
uv run python main.py day2_currency "I want to convert 500 US Dollars to Euros using my Platinum Credit Card. How much will I receive?" --verbose

# Run the research agent
uv run python main.py day1_research "What are the latest advancements in quantum computing?"

# List all available agents (via help)
uv run python main.py --help
```

The CLI automatically discovers all available agents in the `agents/` directory, so new agents will be available without modifying `main.py`.

## Environment Setup

Make sure you have:
- Python 3.14+
- `uv` package manager
- Environment variables configured (e.g., `.env` file with API key)

