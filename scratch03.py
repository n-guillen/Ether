#
#   Testing out the new tooling structure.
#

# Imports
from src.domain.entities.tools import *
from src.domain.entities.tools.tool_registry import tool_registry
from src.domain.entities.tasks.task import Task, Step, Status
from src.domain.entities.llm.agent.agent import Agent
from src.domain.entities.llm.content import *
from src.domain.services.tasks.step_maker import step_maker

#
# Create an example task for an agent to complete
#

example_task = Task(
    "Example task",
    "This task should be completed exactly as expected.",
    step_maker([
        "Find the student excel file on my desktop that shows their student record.",
        "Find all of this student's meal uses during their attendance (wcuCafeStudentMeal or something, for column StudentUID).",
        "Map the term from their meal records (TermCalendar, TextTerm column).",
        "Create a brief summary text of their meal uses to the desktop (how many, organized by term, etc..).",
        "Create a students folder on my desktop, then make a folder for this student, and move all of the related files into this location."
    ]),
)

#
# Create an agent to complete this task
#

agent = Agent(example_task)

#
# Testing the agent's ability to work a task
#

agent.work_task()