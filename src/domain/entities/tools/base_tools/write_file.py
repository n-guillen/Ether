"""
write_file.py

This module defines the write_file tool service.
"""

# Imports
from .base_tool import Parameter, ToolResult, ToolType, BaseTool
import os

# The write file tool
class WriteFileTool(BaseTool):
    name = "write_file"
    description = "Writes a file to a given location using the specified file type, name, and location."
    parameters = [
        Parameter(
            "file_type",
            "string",
            "The file extension/type (e.g., 'txt', 'html').",
            True,
        ),
        Parameter(
            "file_name", "string", "The name of the file (without extension).", True
        ),
        Parameter(
            "file_location",
            "string",
            "The directory or path where the file should be created.",
            True,
        ),
    ]
    type = ToolType.base

    @classmethod
    def execute(cls, file_type: str, file_name: str, file_location: str) -> ToolResult:
        """Writes a file of a specified type to a given location.

        Args:
            file_type (str): The file extension/type (e.g., "txt", "html").
            file_name (str): The name of the file (without extension).
            file_location (str): The directory or path where the file should be created.
        """
        # Extract kwargs for the tool result input
        kwargs = locals().copy()
        kwargs.pop("cls")

        full_path = os.path.join(file_location, f"{file_name}.{file_type}")
        with open(full_path, "w") as f:
            f.write("")

        # Return simple success message
        return ToolResult(
            cls.name, kwargs, True, f"The file ({file_name}.{file_type}) was created successfully."
        )
