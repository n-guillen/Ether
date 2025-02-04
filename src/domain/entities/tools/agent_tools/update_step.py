"""
update_step.py

This module defines the update step tool an agent can call.
"""

# Imports
from ..base_tools import Parameter, ToolResult, ToolType, BaseTool
from ....entities.tasks.task import Step

# The update step tool
class UpdateStepTool(BaseTool):
    name = "update_step"
    description = "Updates a step's status as complete."
    parameters = [
        Parameter("index", "integer", "The step index to update.", True)
    ]

    @classmethod
    def execute(cls, step: Step) -> ToolResult:
        """Updates a step's done status as true.
        
        Args:
            step (Step): The step to update."""
        # Extract kwargs for the tool result input
        kwargs = locals().copy()
        kwargs.pop("cls")

        step.completed = True
        return ToolResult(cls.name, kwargs, True, f"Step {str(step.index)}: [{step.description}] has been updated.")
