from google.adk.runners import InMemoryRunner
from sample_agent.agent import root_agent
from dotenv import load_dotenv
import asyncio

# load environment variables from .env file
load_dotenv()

async def main():
    runner = InMemoryRunner(agent=root_agent)
    print("✅ Runner created.")
    
    # response = await runner.run_debug("When will it stop raining in Tokyo?")
    response = await runner.run_debug("What is your name?")
    print(response)
    print("✅ Main function executed.")

if __name__ == "__main__":
    asyncio.run(main())
