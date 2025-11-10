from google.adk.runners import InMemoryRunner
from sample_agent.agent import root_agent
from sample_agent.research_summarize import research_summarize_agent
from sample_agent.blog_post import blog_post_agent
from sample_agent.multi_topic import multi_topic_agent
from sample_agent.loop_workflow import loop_workflow_agent
from dotenv import load_dotenv
import asyncio

# load environment variables from .env file
load_dotenv()

async def main():
    runner1 = InMemoryRunner(agent=root_agent)
    runner1_1 = InMemoryRunner(agent=research_summarize_agent)
    runner1_2 = InMemoryRunner(agent=blog_post_agent)
    runner1_3 = InMemoryRunner(agent=multi_topic_agent)
    runner1_4 = InMemoryRunner(agent=loop_workflow_agent)
    print("✅ Runners created.")
    
    # LAB 1: Simple agent
    # response = await runner1.run_debug("When will it stop raining in Tokyo?")
    # response = await runner1.run_debug("What is your name?")

    # LAB 2: 
    # - Sub-agents with Dynamic orchestration
    # response = await runner1_1.run_debug("What are the latest advancements in quantum computing and what do they mean for AI?")
    # - Sequential execution of sub-agents
    # response = await runner1_2.run_debug("Write a blog post about the latest advancements in quantum computing and what do they mean for AI.")
    # - Parallel execution of sub-agents
    # response = await runner1_3.run_debug("Run the daily executive briefing on Tech, Health, and Finance")
    # - Loop execution of sub-agents
    response = await runner1_4.run_debug("Write a short story about a cat that can talk.")

    print(response)    
    print("✅ Main function executed.")

if __name__ == "__main__":
    asyncio.run(main())
