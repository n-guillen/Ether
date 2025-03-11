"""
routes.py

This module defines the socket-io routes to host.
"""

# Imports
from flask_socketio import SocketIO
from ..application.use_cases import * 

def register_events(socketio: SocketIO):
    # When we receive a message to process
    @socketio.on("sendMessage")
    def on_send_message(data):
        query_response(data)