"""
tool_registry.py

This module defines the single tool registry dictionary that can be used across the entire domain.
"""

# Imports
from . import *

# The single tool registry
tool_registry = {
    WriteFileTool.name: WriteFileTool,
    ExecutePowerShellTool.name: ExecutePowerShellTool,
    ExecuteSQLTool.name: ExecuteSQLTool,
    
}