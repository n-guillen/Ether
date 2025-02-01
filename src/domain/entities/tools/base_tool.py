"""
base_tool.py

This module defines the base tool, and it's various component classes.
"""

# Imports
from enum import Enum

# The parameter class that a base tool can use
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

# The tool result class #TODO: Make different kinds of results for presentation.
class ToolResult:
    def __init__(self, name: str, input, success: bool, details: str = None):
        """The result of a tool's execution.

        Args:
            name (str): The name of the tool that was executed.
            input: The input provided from the tool use.
            success (bool): If the tool's execution was successful.
            details (str): (Optional) Details on the tool's execution."""
        self.name = name
        self.success = success
        self.input = input
        self.details = details or None

    def to_dict(self):
        if self.details:
            return f"success: {self.success}, details: {self.details}"
        else:
            return f"success: {self.success}"

# The types of tools
class ToolType(Enum):
    base = "base"
    agent = "agent"

# The base tool class
class BaseTool:
    """A tool contains the details and logic for performing a specific function.
    
        name (str): The name of this tool.
        description (str): The description of this tool and it's purpose.
        parameters (list): The parameters for this function."""
    name: str = None
    description: str = None
    parameters: list[Parameter] = None
    type: ToolType = None

    @classmethod
    def execute(cls, **kwargs) -> ToolResult:
        """Executes the tool and returns a tool result."""
        raise NotImplementedError("A tool must implement their own execute logic.")

    @classmethod
    def to_dict(cls):
        return {
            "name": cls.name,
            "description": cls.description,
            "input_schema": {
                "type": "object",
                "properties": {
                    parameter.name: parameter.to_dict() for parameter in cls.parameters
                },
                "required": [
                    parameter.name for parameter in cls.parameters if parameter.required
                ],
            },
        }
