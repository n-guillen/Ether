"""
invoke_model.py

This module defines logic for invoking a model.
"""

# Imports
from ...entities.tools import *
from ...entities.tools.tool_registry import tool_registry
from ...entities.llm.content import *
from ...entities.llm.context.context import Context
from .parse_response import parse_response
import anthropic

# The logic for invoking a model
def invoke_model(window: list[Context], system: str = None) -> Context:
    """Invoke a chat model and returns its response context.
    
    Args:
        window (list): The context window for a chat model to process a response for.
        system (str): The system prompt for the model to follow."""
    response = anthropic.Anthropic().messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        system=system or "",
        messages=[context.to_dict() for context in window],
        tools= [tool.to_dict() for tool in tool_registry.values()]
    )
    return parse_response(response)
