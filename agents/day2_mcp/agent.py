import sys
import os

# Add project root to path for retry_config import
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from google.adk.agents.llm_agent import Agent
from google.adk.models.google_llm import Gemini
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters
from google.adk.apps.app import App
from google.adk.tools import AgentTool
from retry_config import retry_config

mcp_image_server = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="npx",  # Run MCP server via npx
            args=[
                "-y",  # Argument for npx to auto-confirm install
                "@modelcontextprotocol/server-everything",
            ],
            tool_filter=["getTinyImage"],
        ),
        timeout=30,
    )
)

# Task: Create an image agent that uses the MCP Tool to generate images for user queries
image_gen_agent = Agent(
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    name="image_gen_agent",
    instruction="Use the MCP Tool to generate images for user queries",
    tools=[mcp_image_server],
)

# Task: Handle errors gracefully and provide user-friendly feedback
image_agent = Agent(
	model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
	name="image_agent",
	instruction="You're the middlemen between the user and the image_gen_agent."
	"You will handle the user's request and pass it to the image_gen_agent."
	"In case of an error, you will try to fix it once and if not successful, you will inform the user and stop the conversation."
	
	"E.g. Scenario: User ask for a specific image, but image_gen_agent cannot generate it. The user will eventually receive something, but it is not what they asked for."
	"interaction between image_agent and image_gen_agent when user asks for a cat image:" 
	"image_gen_agent to image: 'I cannot generate images myself, but I can provide you with a tiny image. Would you like to see it?'"
	"image_agent to image_gen_agent: 'Yes. Provide what you have."
	"image_agent to user: 'Here is a tiny image I can provide you with. It is not what you asked for, but it is all I can do.'"

	"E.g. Scenario: User ask for a specific image, but image_gen_agent cannot generate it due to a technical error. The user will be informed and the conversation will stop."
	"interaction between image_agent and image_gen_agent when user asks for a cat image:" 
	"image_gen_agent to image: 'Error, cannot generate image. Please try again later.'"
	"image_agent to image_gen_agent: 'Try again, harder."
	"image_gen_agent to image: 'Error, cannot generate image. Please try again later.' (2nd time)"
	"image_agent to user: 'The system is not working properly. Please try again later.'",
	tools=[ AgentTool(image_gen_agent) ],
)

# create app instance for adk web
app = App(
    root_agent=image_agent,
    name="day2_mcp"
)

