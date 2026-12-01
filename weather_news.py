import asyncio
from ddgs import DDGS
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.ui import Console
load_dotenv()
def search_weather_news(city: str) -> str:
    """Search for weather news in the specified city."""
    ddgs = DDGS()
    results = ddgs.text(query=f"{city} weather today", max_results=5)
    if not results:
        return f"No weather news found for {city}."
    return "\n\n".join(
    f"{result.get('title', 'Weather result')}\n"
    f"{result.get('body', 'No summary available.')}\n"
    f"Source: {result.get('href', '')}"
    for result in results
)
city = input("Which city? ")
model_client = OpenAIChatCompletionClient(model="gpt-4o-mini")
agent = AssistantAgent(name="weather_news", model_client=model_client,
tools=[search_weather_news], system_message="You are a helpful assistant that provides today's weather concise summary for a specified city. Use the provided tool to search for the latest weather news.",
reflect_on_tool_use=True)
results = asyncio.run(agent.run(task=f"what is the weather update summary today in {city}? write a concise summary of the weather news in 3 sentences give points like (1.), (2.), (3.)."))
print(results.messages[-1].content)