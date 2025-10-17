import asyncio
import os

from fork_neon.fork_neon import fork, ConnectionString
from claude_agent_sdk import (
    query,
    AssistantMessage,
    ClaudeAgentOptions,
    ResultMessage,
    TextBlock,
    ThinkingBlock,
    ToolUseBlock,
    ToolResultBlock,
)

def write_connection_to_env(connection: ConnectionString, env_path: str = ".env"):
    with open(env_path, "w") as f:
        f.write(f"DATABASE={connection.database}\n")
        f.write(f"USER={connection.user}\n")
        f.write(f"PASSWORD={connection.password}\n")
        f.write(f"HOST={connection.host}\n")

async def main(name: str, prompt: str):
    dir = "/Users/shashank/Documents/repos/neon-test/dvd-app"
    # load .env in dvd-app
    # pre agent run 
    connection_string = fork(name)
    if isinstance(connection_string, ConnectionString):
        write_connection_to_env(connection_string, env_path=os.path.join(dir, ".env"))
    else:
        raise ValueError("Connection string not loaded")

    options = ClaudeAgentOptions(
        system_prompt="You are an expert full stack software developer",
        cwd=dir,
        permission_mode="bypassPermissions"
    )

    messages_count = 0
    tool_uses_count = 0
    async for message in query(
        prompt=prompt,
        options=options
    ):
        if isinstance(message, AssistantMessage):
            messages_count += 1
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(
                        f" Claude: {block.text}..."
                    )
                    # Check for API errors in the text block
                    if "API Error" in block.text or "api error" in block.text.lower():
                        error_message = block.text
                elif isinstance(block, ThinkingBlock):
                    print(
                        f"Thinking: {block.thinking}..."
                    )
                elif isinstance(block, ToolUseBlock):
                    tool_uses_count += 1
                    print(
                        f"Tool: {block.name} Input: {block.input}"
                    )
                elif isinstance(block, ToolResultBlock):
                    if block.is_error:
                        print(f"Tool error occurred")
                    print(f"Tool Result Id: {block.tool_use_id}, Content: {block.content}")
        elif isinstance(message, ResultMessage):
            result = message
            print(f"Received result message")
        print(message)
    return result

    # post agent run
    # remove roles
    # promote to default


if __name__=="__main__":
    name = input("Branch Name:\n >")
    prompt = input("What's up?\n> ")
    result = asyncio.run(main(name, prompt))
    print(result)