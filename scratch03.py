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
    "test task",
    "This task should be completed exactly as expected.",
    step_maker([
        "Please create four text files on my desktop named some random name with a number suffix attatched."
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
