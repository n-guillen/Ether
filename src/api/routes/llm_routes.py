"""
llm_routes.py

This module defines all of the socket-io routes to host for llm api logic.
"""

# Imports
from flask_socketio import SocketIO

from ..dto.llm.context_dto import ContextDTO
from ...application.events import *
from ...application.use_cases import *
from ...domain.entities.llm import *

from pydantic import BaseModel, ValidationError

def register_llm_events(socketio: SocketIO):
    # When we receive a message to process
    @socketio.on("sendMessage")
    def on_send_message(data):

        # try:
        #     user_context_dto = ContextDTO.model_validate(data)
        # except ValidationError as e:
        #     print(e)

        user_context_dto = ContextDTO.parse_obj(data)
        user_context = user_context_dto.to_model()
        socketio.start_background_task(query_response, user_context)
