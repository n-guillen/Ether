"""
llm_routes.py

This module defines all of the socket-io routes to host for llm api logic.
"""

# Imports
from flask_socketio import SocketIO
from ...application.use_cases import *

from ...application.events import *

def register_llm_events(socketio: SocketIO):
    # When we receive a message to process
    @socketio.on("sendMessage")
    def on_send_message(data):
        socketio.start_background_task(query_response, data)