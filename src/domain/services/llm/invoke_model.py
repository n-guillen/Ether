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
from ...entities.llm.prompts import *
import anthropic

# The logic for invoking a model
def invoke_model(window: list[Context], system: str = None, additional_tool_registry: dict = None) -> Context:
    """Invoke a chat model and returns its response context.
    
    Args:
        window (list): The context window for a chat model to process a response for.
        system (str): The system prompt for the model to follow.
        additional_tool_registry (dict): (Optional) Dictionary of additional tools to merge with the global registry."""

    combined_registry = tool_registry.copy()
    if additional_tool_registry: combined_registry.update(additional_tool_registry)

    response = anthropic.Anthropic().messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        system=system or ether_prompt,
        messages=[context.to_dict() for context in window],
        tools=[tool.to_dict() for tool in combined_registry.values()],
        # tool_choice={"type": "any"}
    )
    return parse_response(response)
