"""
routes.py

This module defines the socket-io routes to host.
"""

# Imports
from flask_socketio import SocketIO
from .routes.llm_routes import register_llm_events

def register_events(socketio: SocketIO):
    # Register all of the llm events
    register_llm_events(socketio)
    
    # Future events to register...