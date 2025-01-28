"""
tool_result_content.py

This modules defines the tool result content derived from the base content that the model requires to interpret a tool use result.
"""
# Imports
from .content import Content, ContentType

# The tool result content class derived from the base content class
class ToolResultContent(Content):
    def __init__(self, use_id: str, content: str):
        """The tool result that a model will interpret from calling a provided tool.
        
        Args:
            use_id (str): The tool use id.
            content (str): The result content to display back to the model."""
        super().__init__(ContentType.tool_result)
        self.use_id = use_id
        self.content = content
    def to_dict(self):
        content_dict = super().to_dict()
        content_dict.update(
            {
                "tool_use_id": self.use_id,
                "content": self.content
            }
        )
        return content_dict
