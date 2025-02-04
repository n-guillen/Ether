"""
update_task.py

This module defines the update task tool an agent can call.
"""

# Imports
from ..base_tools import Parameter, ToolResult, ToolType, BaseTool
from ....entities.tasks.task import Task, Status

# The update task tool
class UpdateTaskTool(BaseTool):
    name = "update_task"
    description = "Updates a task's status."
    parameters = [
        Parameter("status", "string", "The status to update the task to.", True, [status.name for status in Status])
    ]

    @classmethod
    def execute(cls, task: Task, status: str) -> ToolResult:
        """Updates a task's status.

        Args:
            task (Task): The task to update.
            status (str): The status to update it to."""
        # Extract kwargs for the tool result input
        kwargs = locals().copy()
        kwargs.pop("cls")
        kwargs.pop("task") # remove the task parameter because the model doesn't provide this...

        task.status = Status(status)
        return ToolResult(cls.name, kwargs, True, f"The task has been updated to [{task.status.value}].")
