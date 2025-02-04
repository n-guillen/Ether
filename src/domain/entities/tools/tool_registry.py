"""
tool_registry.py

This module defines the single tool registry dictionary that can be used across the entire domain.
"""

# Imports
from .base_tools import *
from .agent_tools import *

# The single tool registry
tool_registry = {
    # WriteFileTool.name: WriteFileTool,
    ExecutePowerShellTool.name: ExecutePowerShellTool,
    ExecuteSQLTool.name: ExecuteSQLTool,
}

agent_tool_registry = {
    UpdateStepTool.name: UpdateStepTool,
    UpdateTaskTool.name: UpdateTaskTool,
}