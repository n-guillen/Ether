# Imports
from flask import Flask
from flask_socketio import SocketIO

from src.api import register_events
from src.application.events import *

from src.domain.entities.llm.context import *

from src.api.dto.llm.context_dto import *

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")

# Register our API routes/ received events
register_events(socketio)

# Subscribe to application events
def emit_processing_response(data):
    socketio.emit(Event.processing_response.value, data)

def emit_new_message(data: Context):
    socketio.emit(Event.new_message.value, ContextDTO.to_dto(data).model_dump())

def emit_tool_result(data):
    socketio.emit(Event.tool_result.value, data)

subscribe(Event.processing_response, emit_processing_response)
subscribe(Event.new_message, emit_new_message)
subscribe(Event.tool_result, emit_tool_result)

@app.route('/')
def index():
    return "SocketIO API is running."

if __name__ == '__main__':
    socketio.run(app, port=3000)
