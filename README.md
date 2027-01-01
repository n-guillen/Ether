<p align="center"><img width="150" style="margin:auto;" src="https://github.com/user-attachments/assets/872f6e04-0816-4a66-b794-602262f0476b"></img></p>

# Ether
LLM harness for performing user-instructed tasks following steps in order with a goal, and the ability for tool calling. Intended to be a personal developer assistant that can interop with various LLM models.

<br/>
<p align="center"><img width="100%" style="margin:auto;" src="https://github.com/user-attachments/assets/fbe21810-f2b9-4c1b-a407-be1ddbd200d5"></img></p>

## Task, steps, and goal.
Ether is a task-and-step oriented agent, with each step being programmatically placed in the system prompt until completed. Each task has a goal for Ether to be aligned with.

## Tool calling.
Tool calling is implemented into Ether, although it is still heavily under development and doesn't implement MCP tooling.

## Limitations.
This was originally developed with Anthropic's Claude models, and not able to interop with other LLM models.
