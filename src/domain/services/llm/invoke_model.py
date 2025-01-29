"""
invoke_model.py

This module defines logic for invoking a model.
"""

# Imports
import anthropic
from ...entities.tools.tool import BaseTool
from ...entities.llm.content import *
from ...entities.llm.context.context import Context, ContextType
from ...repositories.tool_repository import ToolRepositoryInterface
from .parse_response import parse_response

# The logic for invoking a model
def invoke_model(window: list[Context], system: str = None, tools: ToolRepositoryInterface = None) -> Context:
    """Invoke a chat model and returns its response context.
    
    Args:
        window (list): The context window for a chat model to process a response for.
        system (str): The system prompt for the model to follow.
        tools (ToolRepositoryInterface): (Optional) The tool repository for the model to access."""
    # Construct the invoke values dynamically for tools
    kwargs = {
        "model": "claude-3-5-sonnet-20241022",
        "max_tokens": 1024,
        "system": system or "",
        "messages": [context.to_dict() for context in window]
    }
    if tools:
        kwargs["tools"] = [tool.to_dict() for tool in tools.get_all_tools()]

    response = anthropic.Anthropic().messages.create(**kwargs)
    return parse_response(response)
