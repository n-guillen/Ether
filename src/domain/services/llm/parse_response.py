"""
parse_response.py

This module defines logic for parsing the model's response into context.
"""

# Imports
import anthropic
from ...entities.tools.tool import BaseTool
from ...entities.llm.content import *
from ...entities.llm.context.context import Context, ContextType

# Parsing the model's response
def parse_response(response: anthropic.types.message.Message) -> Context:
    """Parses the model's response into a context object.
    
    Args:
        response (Message): The model's response to be parsed."""
    # Collect all of the content from the response
    response_content = []
    for content in response.content:
        if content.type == "text": # If the content is just text
            response_content.append(TextContent(content.text))
        if content.type == "tool_use": # If the content is a tool_use
            response_content.append(ToolUseContent(content.id, content.name, content.input))
    
    # Create the context with the collected content
    response_context = Context(response_content, ContextType.assistant)

    return response_context