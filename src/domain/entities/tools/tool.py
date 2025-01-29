"""
tool.py

This module defines the tool and parameter class.
"""

# Imports
from abc import ABC, abstractmethod
from .tool_result import ToolResult

class Parameter:
    def __init__(
        self,
        name: str,
        type: str,
        description: str,
        required: bool,
        enum: list[str] = None,
    ):
        """The details for a parameter.

        Args:
            name (str): The name of the parameter.
            type (str): The type of parameter this is.
            description (str): The description of the parameter.
            required (bool): If the parameter is required or not.
            enum (list): (Optional) The only possible values acceptable."""
        self.name = name
        self.type = type
        self.description = description
        self.required = required
        self.enum = enum or None

    def to_dict(self):
        if self.enum != None:
            return {
                "type": self.type,
                "enum": self.enum,
                "description": self.description,
            }
        else:
            return {
                "type": self.type,
                "description": self.description,
            }

class BaseTool(ABC):
    def __init__(self, name: str, description: str, parameters: list[Parameter]):
        """A tool describes the details for performing a specific function.

        Args:
            name (str): The name of this tool.
            description (str): The description of this tool and it's purpose.
            parameters (list): The parameters for this function."""
        self.name = name
        self.description = description
        self.parameters = parameters

    @abstractmethod
    def execute(self, **kwargs) -> ToolResult:
        """Executes the tool and returns a tool result."""
        pass

    def to_dict(self):
        return {
            "name": self.name,
            "description": self.description,
            "input_schema": {
                "type": "object",
                "properties": {
                    parameter.name: parameter.to_dict() for parameter in self.parameters
                },
                "required": [
                    parameter.name for parameter in self.parameters if parameter.required
                ],
            },
        }
