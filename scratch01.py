from src.domain.entities.llm.content import *
from src.domain.entities.llm.context.context import Context, ContextType
from src.domain.services.llm.invoke_model import invoke_model
from src.domain.services.llm.tool_actuator import tool_actuator
from src.domain.repositories.tool_repository import tool_repository
import os, platform, getpass, datetime

system_prompt = f"""You are designed to assist the user with what they request. Please respond to the user simply, and if the user requests assistance with performing something use the best choice tool you have access to.

This machine is running {platform.system()} {platform.version()}, the username is {getpass.getuser()}, the user directory is {os.path.expanduser('~')}. The current date and time is {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}."""

window = [
    Context(
        [
            TextContent(
                "Hey Ether! Could you please create a text file for me on my desktop named flowers?"
            )
        ],
        ContextType.user,
    )
]

response = invoke_model(window, system_prompt, tool_repository)
# print(response.to_dict())

for content in response.content:
    # Print the text response
    if content.type == ContentType.text:
        print("[-] " + content.text + "\n")

    # Actuate their tool use
    if content.type == ContentType.tool_use:
        tool_use_content: ToolUseContent = content
        print("[>] Performing " + tool_use_content.name + " with parameters:")

        print(tool_actuator(tool_use_content).to_dict())
