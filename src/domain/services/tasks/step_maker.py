"""
step_maker.py

This module defines the step making logic to help quickly create steps.
"""

# Imports
from ...entities.tasks.task import Step

# The step making logic
def step_maker(steps: list[str]) -> list[Step]:
    """Creates a list of unfinished steps from a list of string descriptions.
    
    Args:
        steps (list[str]): The list of step descriptions to make the unfinished steps from."""
    unfinished_steps: list[Step] = []
    for index, description in enumerate(steps):
        step = Step(index + 1, description, False)
        unfinished_steps.append(step)

    return unfinished_steps
