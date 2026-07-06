import asyncio
import json
from fastmcp import Client
import ollama


MODEL_NAME = "llama3.2"  # change if needed


async def main():
    
    async with Client("http://127.0.0.1:8000/mcp") as mcp_client:

        # Discover available tools
        tools = await mcp_client.list_tools()

        # print(tools)

        # Convert MCP tools to Ollama tool format
        ollama_tools = []
        for tool in tools:
            ollama_tools.append({
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": tool.inputSchema,
                }
            })

        # print(ollama_tools)

        # Ask the model something that should trigger the tool
        user_message = "Please greet Brayden."

        response = ollama.chat(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": user_message}],
            tools=ollama_tools
        )

        message = response["message"]

        # print(message)

        # If the model decided to call a tool
        if "tool_calls" in message:
            for tool_call in message["tool_calls"]:
                tool_name = tool_call["function"]["name"]
                arguments = tool_call["function"]["arguments"]
                
                # Call MCP tool
                result = await mcp_client.call_tool(tool_name, arguments)

                print("Tool Result:", result)

        # else:
        #     print("Model Response:", message["content"])


if __name__ == "__main__":
    asyncio.run(main())
