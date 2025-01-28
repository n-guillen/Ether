"""
tool_result_content.py

This modules defines the tool result content derived from the base content that the model requires to interpret a tool use result.
"""
# Imports
from .content import Content, ContentType
from ....entities.tools.tool_result import ToolResult

# The tool result content class derived from the base content class
class ToolResultContent(Content):
    def __init__(self, tool_result: ToolResult, use_id: str):
        """The tool result that a model will interpret from calling a provided tool.

        Args:
            tool_result (ToolResult): The tool result object.
            use_id (str): The tool use id."""
        super().__init__(ContentType.tool_result)
        self.tool_result = tool_result
        self.use_id = use_id
    def to_dict(self):
        content_dict = super().to_dict()
        content_dict.update(
            {
                "tool_use_id": self.use_id,
                "content": self.tool_result.to_dict()
            }
        )
        return content_dict
