"""
tool_actuator.py

This module defines logic to actuating tool uses.
"""

# Import
from ...entities.llm.content import *
from ...entities.llm.context.context import *
from ...entities.tools import *
from ...entities.tools.tool_registry import tool_registry

# Logic to execute the requested tool and return tool result content
def tool_actuator(tool: ToolUseContent) -> ToolResultContent:
    """Actuate (execute) a tool from a tool use content then return the tool result.
    
    Args:
        tool (ToolUseContent): The tool use content to actuate."""

    try:
        # Find the tool within the tool registry and execute it
        tool_result: ToolResult = tool_registry.get(tool.name).execute(**tool.input)
    except Exception as e:
        tool_result: ToolResult = ToolResult(False, tool.input, f"Failed to actuate [{tool.name}] tool: {e}")

    result_content = ToolResultContent(tool_result, tool.id)
    return result_content
