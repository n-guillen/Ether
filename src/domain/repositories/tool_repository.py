"""
tool_repository.py

This module defines the repositories for tools.
"""

# Imports
from abc import ABC, abstractmethod
from typing import List
from ..entities.tools.tool import BaseTool

# The tool repository interface
class ToolRepositoryInterface(ABC):
    @abstractmethod
    def add_tool(self, tool: BaseTool) -> None:
        """Adds a tool to the repository.

        Args:
            tool (Tool): The tool to add to the repository"""
        pass

    @abstractmethod
    def get_all_tools(self) -> List[BaseTool]:
        """Returns all of the tools in the repository."""
        pass

    @abstractmethod
    def get_tool_by_name(self, name: str) -> BaseTool:
        """Returns a tool by searching for the name.
        
        Args:
            name (str): The name of the tool to search for."""
        pass
