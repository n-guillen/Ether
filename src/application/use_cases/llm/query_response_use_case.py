"""
query_response_use_case.py

This module defines the logic that handles querying a model for a response and raising respective events.
"""

# Imports
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from ...events import *
from ....domain.services.llm.invoke_model import invoke_model
from ....domain.entities.llm.context import *
from ....domain.entities.llm.content import *
from ....domain.entities.llm.conversation.conversation import Conversation

# Use a ThreadPoolExecutor to run blocking calls in a separate thread.
executor = ThreadPoolExecutor(max_workers=1)
window = Conversation()

def query_response(data):
    publish(Event.processing_response, {"processing": True}) # Communicate that we are beginning to process a response

    # Query the model for a response
    # 1.) Parse the DTO into a domain model

    user_content = []
    for content in data['content']: # Iterate through all of the sent content to collect
        if content['type'] == 'text':
            mapped_content = TextContent(content['text'])
            user_content.append(mapped_content)
    user_context = Context(user_content, ContextType.user) # Create user context to process

    # 2.) Query the model with the deserialized context
    window.add_context(user_context)
    working: bool = True
    
    while (working):
        future = executor.submit(window.query)
        response = future.result()  # This call blocks only this thread.

        # 3.) Raise a new message event for the model's response
        def content_to_dto(content):
            if content.type == ContentType.text:
                return content.to_dict()
            elif content.type == ContentType.tool_use:
                tool_use_content: ToolUseContent = content
                return_data = {
                    "type": "tool",
                    "tool-id": tool_use_content.id,
                    "title": tool_use_content.name,
                    "finished": False,
                    "successful": False,
                    "input": tool_use_content.input,
                    }
                return return_data
            else:
                return content.to_dict()
        event_data = {
            "id": datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")[:-3],
            "type": response.type.value,
            "content": [content_to_dto(content) for content in response.content],
            "timestamp": datetime.now(timezone.utc).isoformat(timespec="milliseconds")
            + "Z",
        }
        publish(
            Event.new_message,
            event_data,
        )

        # 4.) If the model called a tool, execute it and raise the results
        tool_uses = []
        for content in response.content:
            if content.type == ContentType.tool_use:
                tool_use_content: ToolUseContent = content
                tool_uses.append(tool_use_content) # Add it to the list

        if len(tool_uses) > 0:
            tool_results: Context = window.use_tools(tool_uses)

            for tool_result_content in tool_results.content:
                publish( # Raise an event with the results of the tool use
                    Event.tool_result,
                    {
                        "tool-id": tool_result_content.use_id,
                        "successful": tool_result_content.tool_result.success,
                        "details": tool_result_content.tool_result.details
                    },
                )
        else: working = False # The model is no longer needing to process results, so end the loop

    publish(Event.processing_response, {"processing": False}) # Communicate that we are finished processing a response