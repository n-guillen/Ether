"""
query_response_use_case.py

This module defines the logic that handles querying a model for a response and raising respective events.
"""

# Imports
from datetime import datetime, timezone
from ...events import *
from ....domain.services.llm.invoke_model import invoke_model
from ....domain.entities.llm.context import *
from ....domain.entities.llm.content import *
from ....domain.entities.llm.conversation.conversation import Conversation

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
    response = window.query()

    # 3.) Raise a new message event for the model's response
    event_data = {
            "id": datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")[:-3],
            "type": response.type.value,
            "content": [content.to_dict() for content in response.content],
            "timestamp": datetime.now(timezone.utc).isoformat(timespec="milliseconds")
            + "Z",
        }
    publish(
        Event.new_message,
        event_data,
    )

    publish(Event.processing_response, {"processing": False}) # Communicate that we are finished processing a response
