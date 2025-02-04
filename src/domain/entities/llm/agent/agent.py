"""
agent.py

This module defines the agent class.
"""
# Imports
from ....entities.tasks.task import Task, Step, Status
from ....entities.llm.conversation.conversation import Conversation
from ....entities.llm.content import *
from ....entities.llm.context import *
from ....services.llm.tool_actuator import tool_actuator
from ...tools import *
from ...tools.tool_registry import tool_registry, agent_tool_registry
import getpass
import os
import platform

agent_prompt = f"""You are an agent designated to completing the assigned task. Review the task goal and steps in-depth to undestand exactly what you will need to do. For each step use the best tool you have access to.

You will work each step one-by-one using the best tool(s) you have access to. You are capable of running multiple tools at once including agent tools if requested or needed to. You will have an agent tool for updating a step as complete when you have finished it. When you have finished all of the steps and the goal is achieved, use your agent tool to update the task as complete.

This machine is running {platform.system()} {platform.version()}, the username is {getpass.getuser()}, the user directory is {os.path.expanduser('~')}.\n\n"""

# The agent class #TODO: Remove all of the debuggging prints and code
class Agent:
    def __init__(self, task: Task, conversation: Conversation = None):
        """An agent carries out completing a task by using tools.

        Args:
            task (Task): The task this agent is supposed to complete.
            conversation (Conversation): (Optional) The conversation context window for this agent to work within.
        """
        self.task = task

        # Creating the agent system prompt
        steps_str = ''.join(f"\n* Step {step.index}: {step.description}" for step in self.task.steps)
        self.purpose = (agent_prompt +
                "Your assigned task: [" + task.title + "]" +
                "\nThe goal of this task is: \"" + self.task.goal + "\"" +
                "\n\nHere are the following "+ str(len(self.task.steps)) +" provided steps:" + steps_str)

        self.conversation = conversation or Conversation(None, self.purpose, agent_tool_registry)

    def handle_agent_tool(self, tool_use: ToolUseContent) -> ToolResult:
        """Handles an agent tool use content and returns the tool results.
        
        Args:
            tool_use (ToolUseContent): The agent tool to be used."""
        # Get the exact tool from the agent tool registry
        tool: BaseTool = agent_tool_registry.get(tool_use.name)

        # Handle the logic of executing each tool based on what tool it is
        if tool.name == UpdateStepTool.name:
            step_index: int = tool_use.input[UpdateStepTool.parameters[0].name]
            step = self.task.steps[step_index - 1]

            return UpdateStepTool.execute(step)
        if tool.name == UpdateTaskTool.name:
            status: str = tool_use.input[UpdateTaskTool.parameters[0].name]
            return UpdateTaskTool.execute(self.task, status)

    def handle_response(self, response: Context):
        """Handle the agent's response accordingly.
        
        Args:
            response (Context): The response to handle."""
        # Handle the response, if a tool was called
        tools_requested = False
        base_tool_requests: list[ToolUseContent] = []
        agent_tool_requests: list[ToolUseContent] = []

        for content in response.content:
            if content.type == ContentType.text:
                text_content: TextContent = content
                print("\n\n[-] " + text_content.text)

            if content.type == ContentType.tool_use:
                tools_requested = True
                tool_use: ToolUseContent = content

                if tool_use.name in list(agent_tool_registry.keys()):
                    agent_tool_requests.append(tool_use)
                else:
                    base_tool_requests.append(tool_use) # Add it to the list of requests

        # If there were any tool use requests go ahead and use them
        if tools_requested:

            # First see if base and agent tools were called
            if base_tool_requests and agent_tool_requests:
                # Use all of the base requested tools
                base_context = self.conversation.use_tools(base_tool_requests)

                # Handle all of the agent tools if any
                for tool_use in agent_tool_requests:
                    agent_tool_result = self.handle_agent_tool(tool_use) # Handle the agent tool and receive result
                    agent_tool_result_content = ToolResultContent(agent_tool_result, tool_use.id) # Create the result content
                    base_context.content.append(agent_tool_result_content) # Add the content to the base context after the base tools were first used
                self.dump_result(base_context)

            # Then see if just any base tools were used
            if base_tool_requests and not agent_tool_requests:
                base_context = self.conversation.use_tools(base_tool_requests)
                self.dump_result(base_context)
            
            # Then just agent tools
            if agent_tool_requests and not base_tool_requests:
                agent_results: list[ToolResultContent] = []
                for tool_use in agent_tool_requests:
                    agent_tool_result = self.handle_agent_tool(tool_use) # Handle the agent tool and receive result
                    agent_tool_result_content = ToolResultContent(agent_tool_result, tool_use.id) # Create the result content
                    agent_results.append(agent_tool_result_content) # Add the content to the base context after the base tools were first used
                agent_context = Context(agent_results, ContextType.user) # Create the context
                self.conversation.add_context(agent_context) # Add it to the context window with all the results
                self.dump_result(agent_context)

    def dump_result(self, context: Context):
        # Print
        for result_content in context.content:
            result: ToolResultContent = result_content
            if result.tool_result.success:
                print(
                    "[>] Successfully executed ["
                    + str(result.tool_result.name)
                    + "] tool."
                )
            else:
                print(
                    "[x] Failure when executing [" + result.tool_result.name + "] tool."
                )
                print("[x] Error details: " + result.tool_result.details)

    def work_step(self, index: int):
        """Work a specific step until it is complete.
        
        Args:
            index (int): The step index to complete."""
        step = self.task.steps[index - 1]
        step_prompt = f"""Please now begin working on completing step {str(step.index)}: {step.description}"""
        print(f"[Step {str(index)} Start: {step.completed}].")

        # Query the model
        response = self.conversation.query_user_input(step_prompt)
        self.handle_response(response)

        # Loop the model until the step is updated to complete.
        while not step.completed:
            print(f"[Looping].")
            self.handle_response(self.conversation.query())
        print(f"[Step {str(index)} End: {step.completed}].\n")

    def work_task(self):
        """Work the task step-by-step until the task is complete."""
        while (self.task.status == Status.incomplete):
            for step in self.task.steps:
                if not step.completed:
                    self.work_step(step.index)
                elif self.task.status == Status.incomplete:
                    self.handle_response(self.conversation.query())

    def dump(self):
        for context in self.conversation.window:
            print("<---------------------------------------------------]")
            for content in context.content:
                if content.type == ContentType.text:
                    print(
                        f"> \"{content.text} \""
                    )
                if content.type == ContentType.tool_use:
                    print(
                        f"> Requested the [{content.name}] tool."
                    )
                if content.type == ContentType.tool_result:
                    result_content: ToolResultContent = content
                    print(
                        f"> Tool [{result_content.tool_result.name}] executed with status: {str(result_content.tool_result.success)}"
                    )
                    for item in result_content.tool_result.input:
                        print(
                            f"    ^ {item}: {result_content.tool_result.input[item]}"
                        )
            print("[--------------------------------------------------->\n")
