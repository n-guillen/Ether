"""
tool_repository_impl.py

This module defines the implementation of the tool repository interface.
"""

# Imports
from ...domain.entities.tools.tool import BaseTool
from ...domain.repositories.tool_repository import ToolRepositoryInterface
from typing import List

# The tool repository interface implementation
class ToolRepositoryImpl(ToolRepositoryInterface):
    def __init__(self):
        self.tools: List[BaseTool] = []

    def add_tool(self, tool: BaseTool) -> None:
        self.tools.append(tool)

    def get_all_tools(self) -> List[BaseTool]:
        return self.tools
    
    def get_tool_by_name(self, name) -> BaseTool:
        for tool in self.tools:
            if tool.name == name:
                return tool