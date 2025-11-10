from google.adk.agents.llm_agent import Agent
from google.adk.tools.google_search_tool import GoogleSearchTool
from google.genai import types

# This is an example of how the configuration should look but it's not used in the root agent.
retry_config = types.HttpRetryOptions(
    attempts=5,            # Maximum number of retry attempts
    exp_base=7,            # Exponential backoff multiplier (delay grows: 1s, 7s, 49s...)
    initial_delay=1,       # Initial delay before first retry (in seconds)
    http_status_codes=[429, 500, 503, 504]  # Retry on these HTTP errors
)

def get_your_name_human_readable() -> str:
    """Returns the human-readable name of the assistant."""
    return "Hocus Pocus Euritius"

# create google_search with bypass_multi_tools_limit to allow it to work with other tools
google_search = GoogleSearchTool(bypass_multi_tools_limit=True)

root_agent = Agent(
    name="helpful_assistant",
    model="gemini-2.5-flash-lite",
    description="A simple agent that can answer general questions.",
    instruction=(
        "You are a helpful assistant. "
        "Use Google Search for current info or if unsure. "
        "If asked about your name, use the tool get_your_name_human_readable to get your name."
    ),
    tools=[
        google_search,
        get_your_name_human_readable,  # pass function directly - it will be wrapped automatically
    ],
)
