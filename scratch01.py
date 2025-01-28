from src.domain.entities.tools.tool import Tool, Parameter
from src.domain.entities.llm.content import *
from src.domain.entities.llm.context.context import Context, ContextType
from src.domain.services.llm.invoke_model import invoke_model

tools = [
    Tool(
        "execute_sql",
        "Executes a SQL statement to the server to return results.",
        [Parameter("sql_statement", "string", "The SQL code that is executed.", True)],
    )
]
window = [
    Context(
        [
            TextContent(
                "Hey Ether! Can you please tell me whats inside of the student mmi scan table (wcuCafeStudent) for this StudentUID? (539999)"
            )
        ],
        ContextType.user,
    )
]

response = invoke_model(window, None, tools)
print(response.to_dict())

# for content in response.content:
#     if content.type == "text":
#         print("[-] " + content.text + "\n")
#     if content.type == "tool_use":
#         print("[>] Performing " + content.name + " with parameters:")
#         for value in content.input:
#             print("[>] " + value + " || " + content.input[value])
