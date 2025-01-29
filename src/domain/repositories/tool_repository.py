"""
tool_repository.py

This module defines the repositories for tools.
"""

# Imports
from abc import ABC, abstractmethod
from typing import List
from ..entities.tools.tool import Tool

# The tool repository interface
class ToolRepository(ABC):
    @abstractmethod
    def add_tool(self, tool: Tool) -> None:
        """Adds a tool to the repository.

        Args:
            tool (Tool): The tool to add to the repository"""
        pass

    @abstractmethod
    def get_all_tools(self) -> List[Tool]:
        """Returns all of the tools in the repository."""
        pass
