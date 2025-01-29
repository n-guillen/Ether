from src.domain.entities.llm.content import *
from src.domain.entities.llm.context.context import Context, ContextType
from src.domain.services.llm.invoke_model import invoke_model
from src.domain.services.llm.tool_actuator import tool_actuator
from src.infrastructure.dependencies import tool_repository
import os, platform, getpass, datetime

#
# Flow of business logic (application layer testing)
#

system_prompt = f"""You are designed to assist the user with what they request. Please respond to the user simply, and if the user requests assistance with performing something use the best choice tool you have access to.

This machine is running {platform.system()} {platform.version()}, the username is {getpass.getuser()}, the user directory is {os.path.expanduser('~')}. The current date and time is {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}."""

window: list[Context] = []


def query_input(input: str):
    # Print the user's query
    print("|u| " + input + "\n")

    # Create the user context and add it to the context window
    input_context = Context([TextContent(input)], ContextType.user)
    window.append(input_context)
    
    query() # Then query the model

def query():
    # Invoke the model for a response with system prompt and all the tools
    response = invoke_model(window, system_prompt, tool_repository)
    window.append(response)

    # Handle the model's response and add it to the context window
    collected_result_content = []
    for content in response.content:
        # Print the text response
        if content.type == ContentType.text:
            print("[-] " + content.text)

        # Actuate their tool use
        if content.type == ContentType.tool_use:
            tool_use_content: ToolUseContent = content

            # Actuate the tool use, create content for it, and then add it to the result content collection list
            result_content = tool_actuator(tool_use_content, tool_repository)
            collected_result_content.append(result_content)

            if (True):
                print("[>] Performed " + tool_use_content.name + "() tool use with success status: " + str(result_content.tool_result.success))

    print("\n")

    # If there are results to return context for then add them to the context window
    if len(collected_result_content) > 0:
        result_context = Context(collected_result_content, ContextType.user)
        window.append(result_context)
        query() # Query the model again to get it's insight on what it has done

#
# Testing
#

# query_input("I would like to test your tooling capability. Can you please create three text files on my desktop with random names?")
# query_input("Great, now can you please create another file called experiment01.txt using the write_file tool and then at the same time use a powershell script to add random text into that file. And after you have completed doing that, can you please tell me what WIFI my computer is connected to along with other technical details? Do that only AFTER you've finished the first one.")
# query_input("Can you please check what the current terms are? It is in the TermCalendar table, with the columns StartDate and EndDate defining the dates.")
while (True):
    query_input(input())
