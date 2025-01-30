"""
conversation.py

This module defines the conversation class.
"""

# Imports
from ..context import *
from ..content import *
from ...tools.tool import BaseTool, ToolResult
from ....repositories.tool_repository import ToolRepositoryInterface
from ....services.llm.invoke_model import invoke_model
from ....services.llm.tool_actuator import tool_actuator

# The conversation class
class Conversation():
    def __init__(self, window: list[Context] = None, system: str = None, tool_repository: ToolRepositoryInterface = None):
        """The container for a context window.

        Args:
            system (list): (Optional) The system prompt for the conversation to follow.
            window (list): (Optional) A window of context.
            tool_repository (ToolRepositoryInterface): (Optional) The tool repository for the conversation to have access to."""
        self.system: str = system or None
        self.window: list[Context] = window or []
        self.tool_repository: ToolRepositoryInterface = tool_repository or None

    def add_context(self, context: Context):
        """Adds context to the context window.
        
        Args:
            context (Context): The context to be added."""
        self.window.append(context)

    def query(self) -> Context:
        """Invoke a model with the current context window, add the response to the window, then return the response."""
        response = invoke_model(self.window, self.system, self.tool_repository)
        self.window.append(response)

        return response

    def query_context(self, context: Context) -> Context:
        """Add context to the context window, invoke a model, add the response to the window, then return the response.
        
        Args:
            context (Context): The context to add to the window before invoking a response."""
        self.add_context(context)
        return self.query()

    def query_user_input(self, input: str) -> Context:
        """Add user text context to the window, invoke a model, add the response to the window, then return the response.
        
        Args:
            input (str): The user text input to add to the window before invoking a response."""
        user_context = Context([TextContent(input)], ContextType.user)
        return self.query_context(user_context)

    def use_tools(self, tool_uses: list[ToolUseContent]) -> list[ToolResult]:
        """Uses all the requested tools, adds the tool result contexts to the context window, and then returns the tool results.
        
        Args:
            tool_uses (list[ToolUseContent]): The tool use contents that are requesting to use a tool."""
        # Create a list of empty result contents
        result_contents: list[ToolResultContent] = []
        for tool in tool_uses: # Iterate through every tool
            tool_result_content = tool_actuator(tool, self.tool_repository) # Use the tool
            result_contents.append(tool_result_content) # Add the result content to the list

        # Create the main result context with the list of tool result contents
        tool_result_context = Context(result_contents, ContextType.user)
        self.add_context(tool_result_context)

        # Return the list of tool results
        return [result.tool_result for result in result_contents]