"""
tool_actuator.py

This module defines logic to actuating tool uses.
"""

# Import
from ...entities.llm.content import *
from ...entities.llm.context.context import *
from ...entities.tools.tool_result import ToolResult
from ...repositories.tool_repository import ToolRepositoryInterface

# Logic to execute the requested tool and return tool result content
def tool_actuator(tool: ToolUseContent, tool_repository: ToolRepositoryInterface) -> ToolResultContent:
    """Actuate (execute) a tool from a tool use content then return the tool result.
    
    Args:
        tool (ToolUseContent): The tool use content to actuate.
        tool_repository (ToolRepositoryInterface): The tool repository to search from."""
    
    try:
        # Find the tool within the repository and execute it
        tool_result: ToolResult = tool_repository.get_tool_by_name(tool.name).execute(**tool.input)
    except Exception as e:
        tool_result: ToolResult = ToolResult(False, tool.input, f"Failed to actuate tool: {e}")

    result_content = ToolResultContent(tool_result, tool.id)
    return result_content
