from src.domain.entities.llm.content import *
from src.domain.entities.llm.context.context import Context, ContextType
from src.domain.services.llm.invoke_model import invoke_model
from src.domain.services.llm.tool_actuator import tool_actuator
from src.domain.repositories.tool_repository import tool_repository
import os, platform, getpass, datetime

#
# Flow of business logic (application layer testing)
#

system_prompt = f"""You are designed to assist the user with what they request. Please respond to the user simply, and if the user requests assistance with performing something use the best choice tool you have access to.

This machine is running {platform.system()} {platform.version()}, the username is {getpass.getuser()}, the user directory is {os.path.expanduser('~')}. The current date and time is {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}."""

window: list[Context] = []

def query(input: str):
    # Print the user's query
    print("|u| " + input + "\n")

    # Create the user context and add it to the context window
    input_context = Context([TextContent(input)], ContextType.user)
    window.append(input_context)

    # Invoke the model for a response with system prompt and all the tools
    response = invoke_model(window, system_prompt, tool_repository)
    window.append(response)

    # Handle the model's response and add it to the context window
    for content in response.content:
        # Print the text response
        if content.type == ContentType.text:
            print("[-] " + content.text)

        # Actuate their tool use
        if content.type == ContentType.tool_use:
            tool_use_content: ToolUseContent = content

            # Actuate the tool use, create context for it, and then add it to the context window
            result_content = tool_actuator(tool_use_content)
            result_context = Context([result_content], ContextType.user)
            window.append(result_context)

            print("[>] Performed tool use with success status: " + str(result_content.tool_result.success))
        
        print("\n")

#
# Testing
#

# query("Hey Ether! I'm running a test on your tool usage. Can you please create 18 text files on my desktop please? Number them from 1 to 18 please! Thank you!")
query("Can you please create a text file on my desktop named flowers01?")
query("How did the file creation go?")
while (True):
    query(input())