"""
tool_result.py

This module defines the result of a tool's execution.
"""

# The tool result class #TODO: Make different kinds of results for presentation.
class ToolResult:
    def __init__(self, success: bool, details: str = None):
        """The result of a tool's execution.
        
        Args:
            success (bool): If the tool's execution was successful.
            details (str): (Optional) Details on the tool's execution."""
        self.success = success
        self.details = details or None

    def to_dict(self):
        if self.details:
            return f"success: {self.success}, details: {self.details}"
        else:
            return f"success: {self.success}"
