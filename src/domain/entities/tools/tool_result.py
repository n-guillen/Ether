"""
tool_result.py

This module defines the result of a tool's execution.
"""

# The tool result class #TODO: Make different kinds of results for presentation.
class ToolResult:
    def __init__(self, name: str, input, success: bool, details: str = None):
        """The result of a tool's execution.

        Args:
            name (str): The name of the tool that was executed.
            input: The input provided from the tool use.
            success (bool): If the tool's execution was successful.
            details (str): (Optional) Details on the tool's execution."""
        self.name = name
        self.success = success
        self.input = input
        self.details = details or None

    def to_dict(self):
        if self.details:
            return f"success: {self.success}, details: {self.details}"
        else:
            return f"success: {self.success}"
