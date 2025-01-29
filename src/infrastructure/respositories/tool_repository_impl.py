"""
tool_repository_impl.py

This module defines the implementation of the tool repository interface.
"""

# Imports
from ...domain.entities.tools.tool import Tool
from ...domain.repositories.tool_repository import ToolRepository
from typing import List

# The tool repository interface implementation
class ToolRepositoryImpl(ToolRepository):
    def __init__(self):
        self.tools: List[Tool] = []

    def add_tool(self, tool: Tool) -> None:
        self.tools.append(tool)

    def get_all_tools(self) -> List[Tool]:
        return self.tools