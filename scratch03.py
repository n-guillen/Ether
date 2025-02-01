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
    "Test task.",
    "This task should be completed exactly as expected.",
    step_maker([
        # "This is a testing step. Please update this task as complete right now.",
        "Create a file called one.txt on my desktop.",
        "Insert text that says two into that file.",
        "Create another file on my desktop called three.txt"
    ]),
)

#
# Create an agent to complete this task
#

agent = Agent(example_task)

#
# Testing the agent's ability to work a task
#

# print(agent.purpose)

test_response = agent.work_task()
