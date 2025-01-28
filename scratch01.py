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
                "Hey Ether! I'm running a test on your tool usage. Can you please create 18 text files on my desktop please? Number them from 1 to 18 please! Thank you!"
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
        for value in tool_use_content.input:
            print("[>] " + value + ": " + tool_use_content.input[value])

        # Actuate the tool use
        tool_actuator(tool_use_content)
