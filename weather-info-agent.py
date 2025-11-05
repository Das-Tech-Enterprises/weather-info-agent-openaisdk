import os
from dotenv import load_dotenv
from agents import Agent, Runner
import asyncio

# Load env variables from the .env file
load_dotenv()

# Access your API Key

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in environment variables.")

basic_agent = Agent(
    name="weather-info-agent",
    instructions="""You are a professional, concise assistant who always provides
   accurate information. When you don't know something, clearly state that.
   Focus on giving actionable insights when answering questions.""",
    model="gpt-4o-mini"
)

async def main():
    result = await Runner.run(
        basic_agent, "Can you find the recent market trends for NIFTY stocks and suggest short term investment strategies in NIFTY50 futures?")
    print(result)

asyncio.run(main())