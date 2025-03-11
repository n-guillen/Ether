"""
conversation.py

This module defines the conversation class.
"""

# Imports
from ..context import *
from ..content import *
from ...tools import *
from ....services.llm.invoke_model import invoke_model
from ....services.llm.tool_actuator import tool_actuator

# The conversation class
class Conversation():
    def __init__(self, window: list[Context] = None, system: str = None, additional_tool_registry: dict = None):
        """The container for a context window.

        Args:
            window (list): (Optional) A window of context.
            system (list): (Optional) The system prompt for the conversation to follow.
            additional_tool_registry (dict): (Optional) Dictionary of additional tools to merge with the global registry."""
        self.window: list[Context] = window or []
        self.system: str = system or None
        self.additional_tool_registry = additional_tool_registry or None

    def add_context(self, context: Context):
        """Adds context to the context window.
        
        Args:
            context (Context): The context to be added."""
        self.window.append(context)

    def query(self) -> Context:
        """Invoke a model with the current context window, add the response to the window, then return the response."""
        response = invoke_model(self.window, self.system, self.additional_tool_registry)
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

    def use_tool(self, tool_use: ToolUseContent) -> ToolResultContent:
        """Uses the requested tool, add the tool result context to the context window, and then returns the tool result.
        
        Args:
            tool_use (ToolUseContent): The tool use content that is requesting to use a tool."""
        tool_result_content = tool_actuator(tool_use) # Use the tool

        # Create the main result context with the single tool result content
        tool_result_context = Context([tool_result_content], ContextType.user)
        self.add_context(tool_result_context)

        # Return the tool result content
        return tool_result_content

    def use_tools(self, tool_uses: list[ToolUseContent], additional_results: list[ToolResultContent] = None) -> Context:
        """Uses all the requested tools, adds the tool result contexts to the context window, and then returns the tool results.
        
        Args:
            tool_uses (list[ToolUseContent]): The tool use contents that are requesting to use a tool.
            additional_results (list[ToolResultContent]): (Optional) Additional pre-processed tool results to add along with the given tool use requests."""
        # Create a list of empty result contents
        result_contents: list[ToolResultContent] = []
        if additional_results: result_contents.extend(additional_results)

        for tool in tool_uses: # Iterate through every tool
            tool_result_content = tool_actuator(tool) # Use the tool
            result_contents.append(tool_result_content) # Add the result content to the list

        # Create the main result context with the list of tool result contents
        tool_result_context = Context(result_contents, ContextType.user)
        self.add_context(tool_result_context)

        # Return the main results context
        return tool_result_context
