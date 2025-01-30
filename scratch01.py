from src.domain.entities.llm.content import *
from src.domain.entities.llm.context.context import Context, ContextType
from src.domain.services.llm.invoke_model import invoke_model
from src.domain.services.llm.tool_actuator import tool_actuator
from src.domain.entities.llm.conversation.conversation import Conversation
from src.infrastructure.dependencies import tool_repository
import os, platform, getpass, datetime

#
# Flow of business logic (application layer testing)
#

system_prompt = f"""You are designed to assist the user with what they request. Please respond to the user simply, and if the user requests assistance with performing something use the best choice tool you have access to.

This machine is running {platform.system()} {platform.version()}, the username is {getpass.getuser()}, the user directory is {os.path.expanduser('~')}. The current date and time is {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}."""

window = Conversation(None, system_prompt, tool_repository)

def query_and_handle_response():
    # Invoke the model for a response
    response = window.query()

    # Handle the model's responses according to this flow of business logic
    tool_use_requests: list[ToolUseContent] = []
    for content in response.content:
        # Print the text response
        if content.type == ContentType.text:
            print("[-] " + content.text)

        # Collect the tool requests
        if content.type == ContentType.tool_use:
            tool_use_requests.append(content)

    # If any tools were requested to be used then use them, and print to console for this flow of business logic
    if len(tool_use_requests) > 0:
        tool_results = window.use_tools(tool_use_requests) # Use all of the requested tools

        if (True):
            for result in tool_results:
                if (result.success):
                    print("[>] Successfully executed [" + result.name + "] tool.") 
                else:
                    print("[x] Failure when executing [" + result.name + "] tool.")
                    print("[x] Error details: " + result.details)

        query_and_handle_response() # Force query the model again to get it's insight on what it has done

    print("\n")

def query_input(input: str):
    # Print the user's query
    print("|u| " + input + "\n")

    # Create the user context and add it to the context window
    input_context = Context([TextContent(input)], ContextType.user)
    window.add_context(input_context)

    # Then query the model and handle it's response
    query_and_handle_response()  

#
# Testing
#

# query_input("I would like to test your tooling capability. Can you please create one text file on my desktop with the name flowers.txt?")
# query_input("I would like to test your tooling capability. Can you please create three text files on my desktop with random names?")
# query_input("Great, now can you please create another file called experiment01.txt using the write_file tool and then at the same time use a powershell script to add random text into that file. And after you have completed doing that, can you please tell me what WIFI my computer is connected to along with other technical details? Do that only AFTER you've finished the first one.")
# query_input("Can you please check what the current terms are? It is in the TermCalendar table, with the columns StartDate and EndDate defining the dates.")
while (True):
    query_input(input())
