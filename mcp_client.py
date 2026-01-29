from openai import AzureOpenAI
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio
import json
from config import (
    AZURE_OPENAI_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_API_VERSION,
    AZURE_OPENAI_DEPLOYMENT,
    SYSTEM_PROMPT
)

client = AzureOpenAI(
    api_key=AZURE_OPENAI_KEY,
    api_version=AZURE_OPENAI_API_VERSION,
    azure_endpoint=AZURE_OPENAI_ENDPOINT
)

async def get_mcp_tools(session: ClientSession):
    tools_list = await session.list_tools()
    
    openai_tools = []
    for tool in tools_list.tools:
        openai_tool = {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or "",
                "parameters": tool.inputSchema
            }
        }
        openai_tools.append(openai_tool)
    
    return openai_tools

async def call_mcp_tool(session: ClientSession, tool_name: str, arguments: dict):
    result = await session.call_tool(tool_name, arguments)
    return result.content[0].text

async def process_query(user_id: str, query: str):
    server_params = StdioServerParameters(
        command="python",
        args=["mcp_server.py"],
        env=None
    )
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            tools = await get_mcp_tools(session)
            
            messages = [
                {"role": "system", "content": f"{SYSTEM_PROMPT}\n\nCurrent user_id: {user_id}"},
                {"role": "user", "content": query}
            ]
            
            response = client.chat.completions.create(
                model=AZURE_OPENAI_DEPLOYMENT,
                messages=messages,
                tools=tools,
                tool_choice="auto"
            )
            
            message = response.choices[0].message
            
            if message.tool_calls:
                messages.append({
                    "role": "assistant",
                    "content": message.content,
                    "tool_calls": [
                        {
                            "id": tc.id,
                            "type": "function",
                            "function": {
                                "name": tc.function.name,
                                "arguments": tc.function.arguments
                            }
                        } for tc in message.tool_calls
                    ]
                })
                
                for tool_call in message.tool_calls:
                    tool_name = tool_call.function.name
                    arguments = json.loads(tool_call.function.arguments)
                    
                    if "user_id" in arguments or tool_name in ["book_cab", "get_user_bookings", "cancel_booking"]:
                        if "user_id" not in arguments:
                            arguments["user_id"] = user_id
                    
                    result = await call_mcp_tool(session, tool_name, arguments)
                    
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": result
                    })
                
                final_response = client.chat.completions.create(
                    model=AZURE_OPENAI_DEPLOYMENT,
                    messages=messages
                )
                
                return final_response.choices[0].message.content
            
            return message.content

async def main():
    print("Cab Booking Assistant")
    print("=" * 50)
    
    user_id = input("Enter your user ID: ").strip()
    
    while True:
        print("\n" + "-" * 50)
        query = input("\nYou: ").strip()
        
        if query.lower() in ["exit", "quit", "bye"]:
            print("Goodbye!")
            break
        
        if not query:
            continue
        
        print("\nAssistant: ", end="", flush=True)
        response = await process_query(user_id, query)
        print(response)

if __name__ == "__main__":
    asyncio.run(main())
