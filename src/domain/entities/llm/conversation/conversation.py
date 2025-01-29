"""
conversation.py

This module defines the conversation class.
"""

# Imports
from ..context import *
from ..content import *
from ....repositories.tool_repository import ToolRepositoryInterface
from ....services.llm.invoke_model import invoke_model

# The conversation class
class Conversation():
    def __init__(self, window: list[Context] = None, system: str = None):
        """The container for a context window.
        
        Args:
            system (list): (Optional) The system prompt for the conversation to follow.
            window (list): (Optional) A window of context."""
        self.system: str = system or None
        self.window: list[Context] = window or []

    def query(self, tool_repository: ToolRepositoryInterface = None) -> Context: #TODO: Should the tool repository be something that is passed into the class itself or only this function?
        """Invoke a model with the current context window, add the response to the window, then return the response.
        
        Args:
            tool_repository (ToolRepositoryInterface): (Optional) The tool repository to pass to the model."""
        response = invoke_model(self.window, self.system, tool_repository)
        self.window.append(response)

        return response
    
    def query_context(self, context: Context) -> Context:
        """Add context to the context window, invoke a model, add the response to the window, then return the response.
        
        Args:
            context (Context): The context to add to the window before invoking a response."""
        self.window.append(context)
        return self.query()
    
    def query_user_input(self, input: str) -> Context:
        """Add user text context to the window, invoke a model, add the response to the window, then return the response.
        
        Args:
            input (str): The user text input to add to the window before invoking a response."""
        user_context = Context([TextContent(input)], ContextType.user)
        return self.query_context(user_context)
