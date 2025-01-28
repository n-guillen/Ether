"""
tool_actuator.py

This module defines logic to actuating tool uses.
"""

# Import
from ...entities.llm.content import *
from ...entities.llm.context.context import *
from ...entities.tools.tool_result import ToolResult
from ...services.tools import *

# Logic to execute the requested tool and return tool result content
def tool_actuator(tool: ToolUseContent) -> Context:
    """Actuate (execute) a tool from a tool use content then return the tool result.
    
    Args:
        tool (ToolUseContent): The tool use content to actuate."""
    try:
        result: ToolResult = globals()[tool.name](**tool.input)
    except Exception as e:
        result: ToolResult = ToolResult(False, f"Failed to actuate tool: {e}")

    result_content = ToolResultContent(tool.id, result.to_dict())
    return Context([result_content], ContextType.user)
