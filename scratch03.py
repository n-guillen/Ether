#
#   Testing out the new tooling structure.
#

# Imports
from src.domain.entities.tools import *
from src.domain.entities.tools.tool_registry import tool_registry
from src.domain.entities.tasks.task import Task, Step, Status
from src.domain.entities.llm.agent.agent import Agent
from src.domain.entities.llm.content import *

#
# Create an example task for an agent to complete
#

example_task = Task(
    "creating flower text files on desktop",
    "There should be three text files on the desktop named flower with a number suffix.",
    [
        Step(1, "Create a file on the desktop named flower01.txt", False),
        Step(2, "Create a file on the desktop named flower02.txt", False),
        Step(3, "Create a file on the desktop named flower03.txt", False),
    ],
)

#
# Create an agent to complete this task
#

agent = Agent(example_task)

#
# Testing the agent's ability to work a task
#

test_response = agent.work_task()
