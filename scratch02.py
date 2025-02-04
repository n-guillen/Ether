from src.domain.entities.llm.agent.agent import Agent
from src.domain.entities.tasks.task import Task, Step, Status
from src.domain.services.tools import *
from src.domain.services.tools.agent_tools import *
# from src.infrastructure.dependencies import tool_repository
from src.infrastructure.respositories.tool_repository_impl import ToolRepositoryImpl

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
    Status.incomplete
)

#
# Create an example agent with this task
#

# 1. Create the agent with a title and task
example_agent = Agent(
    "This agent exists for the purpose of creating multiple files on the desktop.",
    example_task
)

# 2. Create the base tool repository and add tools
base_tools = ToolRepositoryImpl()
base_tools.add_tool(WriteFileTool())
base_tools.add_tool(ExecutePowerShellTool())
base_tools.add_tool(ExecuteSQLTool())

example_agent.tool_repository = base_tools # Then set the agent's repository to it

# 3. Create the agent tools repository and add agent tools
agent_tools = ToolRepositoryImpl()

agent_tools.add_tool(UpdateStepAgentTool(example_agent))
agent_tools.add_tool(UpdateTaskAgentTool(example_agent))
base_tools.add_tool(UpdateStepAgentTool(example_agent)) # Add to the base tools as well so the model can understand
base_tools.add_tool(UpdateTaskAgentTool(example_agent))

example_agent.agent_tool_repository = agent_tools # Then set the agent's repository to it
example_agent.conversation.tool_repository = base_tools # Then set the conversation tools to now be updated

#
# Test the agent to complete a given step
#

print([tool.to_dict() for tool in example_agent.conversation.tool_repository.get_all_tools()])

# print(example_task.steps[0].to_dict())
# example_agent.work_step(1)
