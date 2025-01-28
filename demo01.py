import os, platform, getpass, datetime
import anthropic

system_prompt = f"""You are designed to assist the user with what they request. Please respond to the user simply, and if the user requests assistance with performing something use the best choice tool you have access to.

This machine is running {platform.system()} {platform.version()}, the username is {getpass.getuser()}, the user directory is {os.path.expanduser('~')}. The current date and time is {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}."""
tools = [
    {
        "name": "write_file",
        "description": "Writes a file to a location on the machine given the file type, name, and location.",
        "input_schema": {
            "type": "object",
            "properties": {
                "file_type": {
                    "type": "string",
                    "enum": ["txt", "html"],
                    "description": "The file type/ extension.",
                },
                "file_name": {"type": "string", "description": "The file name."},
                "file_location": {
                    "type": "string",
                    "description": "The location/ directory the file should be written to.",
                },
            },
            "required": ["file_type", "file_name", "file_location"],
        },
    }
]
messages = []


def query(text: str):
    # Print the message
    print("|u| " + text + "\n")

    # Add the message to the conversation
    messages.append({"role": "user", "content": text})

    # Query the model with the conversation
    response = anthropic.Anthropic().messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        system=system_prompt,
        messages=messages,
        tools=tools,
    )
    return response

    # Add each individual content to the conversation and print it
    for content in response.content:
        messages.append({"role": "assistant", "content": [content.model_dump()]})

        # if content.type == "text":
        # print("[-] " + content.text)
        if content.type == "tool_use":
            # Simulate performing the tool use
            # print("[>] Calling " + content.name + "()")
            globals()[content.name](**content.input)
            messages.append(
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "tool_result",
                            "tool_use_id": content.id,
                            "content": "Success.",
                        }
                    ],
                }
            )


def write_file(file_type, file_name, file_location):
    full_path = os.path.join(file_location, f"{file_name}.{file_type}")
    with open(full_path, "w") as f:
        f.write("")


from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/chat", methods=["POST"])
def process_input():
    data = request.get_json()
    input_value = data["input"]

    # Perform the print logic (printing to the server console)
    response = query(input_value)

    # Optionally, you can return a success response
    return response.model_dump_json(), 200


if __name__ == "__main__":
    # Run the Flask app on localhost:5000
    app.run(debug=True)