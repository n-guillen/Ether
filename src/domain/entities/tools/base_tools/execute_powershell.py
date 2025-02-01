"""
execute_powershell.py

This module defines the ExecutePowerShellTool, which allows the model to execute a PowerShell command.
"""

# Imports
from .base_tool import Parameter, ToolResult, ToolType, BaseTool
import subprocess

class ExecutePowerShellTool(BaseTool):
    name = "execute_powershell"
    description = "Executes a provided PowerShell command."
    parameters = [
        Parameter("command", "string", "The PowerShell command to execute.", True)
    ]
    type = ToolType.base

    @classmethod
    def execute(cls, command: str) -> ToolResult:
        """
        Executes a PowerShell command, returning the output or an error
        if restricted or if an exception occurs.

        Args:
            command (str): The PowerShell command to execute.
        """
        # Extract kwargs for the tool result input
        kwargs = locals().copy()
        kwargs.pop("cls")

        # Simple restriction check for dangerous commands
        restricted_keywords = ["remove-item", "del ", "rmdir", "rm "]
        if any(keyword in command.lower() for keyword in restricted_keywords):
            return ToolResult(cls.name, kwargs, False, "Execution failed: Command contains restricted operation.")

        try:
            result = subprocess.run(
                ["powershell", "-Command", command],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                return ToolResult(
                    cls.name,
                    kwargs,
                    True,
                    f"Command executed successfully.\nOutput:\n{result.stdout}"
                )
            else:
                return ToolResult(
                    cls.name,
                    kwargs,
                    False,
                    f"Command failed.\nError:\n{result.stderr}",
                )
        except Exception as e:
            return ToolResult(cls.name, kwargs, False, f"An error occurred: {str(e)}")
