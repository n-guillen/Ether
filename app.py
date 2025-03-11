# Imports
from flask import Flask
from flask_socketio import SocketIO

from src.api.routes import register_events
from src.application.events import *

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

# Register our API routes/ received events
register_events(socketio)

# Subscribe to application events
def emit_processing_response(data):
    socketio.emit("processingResponse", data)

subscribe(Event.processing_response, emit_processing_response)

@app.route('/')
def index():
    return "SocketIO API is running."

if __name__ == '__main__':
    socketio.run(app, port=3000)