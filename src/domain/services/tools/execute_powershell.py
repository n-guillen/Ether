"""
execute_powershell.py

This module defines the ExecutePowerShellTool, which allows the model to execute a PowerShell command.
"""

# Imports
import subprocess
from ...entities.tools.tool import BaseTool, Parameter
from ...entities.tools.tool_result import ToolResult

class ExecutePowerShellTool(BaseTool):
    def __init__(self):
        super().__init__(
            "execute_powershell",
            "Executes a provided PowerShell command.",
            [
                Parameter(
                    "command",
                    "string",
                    "The PowerShell command to execute.",
                    True
                )
            ],
        )

    def execute(self, **kwargs) -> ToolResult:
        """
        Executes a PowerShell command, returning the output or an error
        if restricted or if an exception occurs.

        Args:
            command (str): The PowerShell command to execute.
        """
        command = kwargs.get("command", "")

        # Simple restriction check for dangerous commands
        restricted_keywords = ["remove-item", "del ", "rmdir", "rm "]
        if any(keyword in command.lower() for keyword in restricted_keywords):
            return ToolResult(self.name, kwargs, False, "Execution failed: Command contains restricted operation.")

        try:
            result = subprocess.run(
                ["powershell", "-Command", command],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                return ToolResult(
                    self.name,
                    kwargs,
                    True,
                    f"Command executed successfully.\nOutput:\n{result.stdout}"
                )
            else:
                return ToolResult(
                    self.name,
                    kwargs,
                    False,
                    f"Command failed.\nError:\n{result.stderr}",
                )
        except Exception as e:
            return ToolResult(self.name, kwargs, False, f"An error occurred: {str(e)}")
