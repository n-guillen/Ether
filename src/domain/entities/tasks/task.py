"""
task.py

This module defines the task class and it's necessary components.
"""
# Imports
from enum import Enum

# The step class
class Step():
    def __init__(self, index: int, description: str, completed: bool = None): #TODO: Add a tool into a step object?
        """A single action that describes what needs to be done.

        Args:
            index (int): The index order of this step.
            description (str): The instructions on how to perform the step.
            completed (bool): (Optional) Whether the step has been completed or not."""
        self.index = index
        self.description = description
        self.completed = completed or False
    
    def to_dict(self):
        return {
            "index": self.index,
            "description": self.description,
            "completed": self.completed
        }

# The status enum
class Status(Enum):
    incomplete = "incomplete"
    # in_progress = "in_progress"
    complete = "complete"

# The task class
class Task():
    def __init__(self, title: str, goal: str, steps: list[Step], status: Status = None):
        """A task encapsulates problem/ solving context and structure.
        
        Args:
            title (str): The title of the task.
            goal (str): The desired outcome of the task being finished successfully.
            steps (list[Step]): A list of ordered steps that lead to achieving the goal.
            status (Status): (Optional) The current status of the task."""
        self.title = title
        self.goal = goal
        self.steps = steps
        self.status = status or Status.incomplete

    def to_dict(self):
        return {
            "title": self.title,
            "goal": self.goal,
            "steps": [step.to_dict() for step in self.steps],
            "status": self.status.value
        }
