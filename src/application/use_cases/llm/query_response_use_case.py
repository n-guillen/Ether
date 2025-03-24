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

def query_response(user_context: Context):
    publish(Event.processing_response, {"processing": True}) # Communicate that we are beginning to process a response

    # 2.) Query the model with the deserialized context
    window.add_context(user_context)
    working: bool = True
    
    while (working):
        future = executor.submit(window.query)
        response = future.result()  # This call blocks only this thread.

        publish(Event.new_message, response)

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
                        "id": tool_result_content.use_id,
                        "successful": tool_result_content.tool_result.success,
                        "details": tool_result_content.tool_result.details
                    },
                )
        else: working = False # The model is no longer needing to process results, so end the loop

    publish(Event.processing_response, {"processing": False}) # Communicate that we are finished processing a response