"""
write_file.py

This module defines the write_file tool service.
"""

# Imports
from ...entities.tools.tool import BaseTool, Parameter
from ...entities.tools.tool_result import ToolResult
import os

# The write file tool
class WriteFileTool(BaseTool):
    def __init__(self):
        super().__init__(
            "write_file",
            "Writes a file to a given location using the specified file type, name, and location.",
            [
                Parameter("file_type","string","The file extension/type (e.g., 'txt', 'html').",True),
                Parameter("file_name","string","The name of the file (without extension).",True),
                Parameter("file_location","string","The directory or path where the file should be created.",True)
            ],
        )

    def execute(self, **kwargs) -> ToolResult:
        """Writes a file of a specified type to a given location.

        Args:
            file_type (str): The file extension/type (e.g., "txt", "html").
            file_name (str): The name of the file (without extension).
            file_location (str): The directory or path where the file should be created.
        """
        file_type = kwargs.get("file_type")
        file_name = kwargs.get("file_name")
        file_location = kwargs.get("file_location")

        full_path = os.path.join(file_location, f"{file_name}.{file_type}")
        with open(full_path, "w") as f:
            f.write("")

        # Return simple success message
        return ToolResult(
            self.name, kwargs, True, f"The file ({file_name}.{file_type}) was created successfully."
        )