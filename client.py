from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import asyncio
import os

# Load environment variables
load_dotenv()

# Set GROQ API key
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")


async def main():

    # MCP client connecting to multiple servers
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python3",
                "args": ["math_server.py"],  # ensure correct path
                "transport": "stdio",
            },
            "weather": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable-http",
            },
        }
    )

    # Load tools from MCP servers
    tools = await client.get_tools()

    # Define model
    model = ChatGroq(model="llama-3.3-70b-versatile")

    # Create agent
    agent = create_agent(model, tools)

    # Invoke agent
    math_response = await agent.ainvoke(
    {
        "messages": [
            (
                "user",
                "First add 3 and 5. Then multiply the result by 12."
            )
        ]
    }
)
    
    weather_response = await agent.ainvoke(
    {
        "messages": [
            (
                "user",
                "What is weather in California?"
            )
        ]
    }
)
    


    # Print response
    print("Math response:", math_response["messages"][-1].content)
    print("Weather response:", weather_response["messages"][-1].content)

# Run async program
asyncio.run(main())
