"""
query_response_use_case.py

This module defines the logic that handles querying a model for a response and raising respective events.
"""

# Imports
from ...events import *
from ....domain.services.llm.invoke_model import invoke_model

def query_response(data):
    publish(Event.processing_response, {"processing": True}) # Communicate that we are beginning to process a response