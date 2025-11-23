import argparse
import asyncio
import os
import sys
from pathlib import Path
from google.adk.runners import InMemoryRunner
from dotenv import load_dotenv

# load environment variables from .env file
load_dotenv()

def discover_agents():
    """Dynamically discover all agents in the agents/ directory."""
    agents_dir = Path(__file__).parent / "agents"
    agents = {}
    
    if not agents_dir.exists():
        return agents
    
    for item in agents_dir.iterdir():
        if item.is_dir() and not item.name.startswith("__"):
            agent_name = item.name
            # check if the directory has an __init__.py and agent.py
            init_file = item / "__init__.py"
            agent_file = item / "agent.py"
            
            if init_file.exists() and agent_file.exists():
                agents[agent_name] = f"agents.{agent_name}"
    
    return agents

def load_agent(agent_module_path: str):
    """Load an agent app from the given module path."""
    try:
        module = __import__(agent_module_path, fromlist=["app"])
        app = getattr(module, "app")
        return app
    except ImportError as e:
        raise ImportError(f"Failed to import agent '{agent_module_path}': {e}")
    except AttributeError:
        raise AttributeError(f"Agent module '{agent_module_path}' does not export 'app'")

async def main():
    # discover available agents
    available_agents = discover_agents()
    
    if not available_agents:
        print("Error: No agents found in the agents/ directory.")
        sys.exit(1)
    
    parser = argparse.ArgumentParser(
        description="Run ADK agents from command line",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=f"Available agents: {', '.join(sorted(available_agents.keys()))}"
    )
    parser.add_argument(
        "agent",
        choices=available_agents.keys(),
        help="The agent to run"
    )
    parser.add_argument(
        "prompt",
        help="The prompt to send to the agent"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose output for debugging"
    )
    
    args = parser.parse_args()
    
    # load the selected agent
    try:
        agent_module_path = available_agents[args.agent]
        app = load_agent(agent_module_path)
        print(f"✅ Loaded agent: {args.agent} ({app.name})")
    except (ImportError, AttributeError) as e:
        print(f"❌ Error loading agent '{args.agent}': {e}")
        sys.exit(1)
    
    # create runner and execute
    try:
        runner = InMemoryRunner(agent=app.root_agent)
        print(f"✅ Running agent with prompt: {args.prompt}")
        print("-" * 60)
        
        response = await runner.run_debug(args.prompt, verbose=args.verbose)
        
        print("-" * 60)
        print(response)
        print("✅ Execution completed.")
    except Exception as e:
        print(f"❌ Error during execution: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
