"""
event_handler.py

This module defines the logic for handling application layer events.
"""

# Imports
from enum import Enum

# Defining the events enum
class Event(Enum):
    processing_response = "processingResponse"
    new_message = "newMessage"
    tool_result = "toolResult"

# The global event registry
event_registry = {
    Event.processing_response: [],
    Event.new_message: [],
    Event.tool_result: [],
}

# Event handling logic
def subscribe(event: Event, callback):
    """Subscribes a call back to an event name.

    Args:
        event (Event): The event to subscribe to.
        callback: The method to callback."""
    event_registry.setdefault(event, []).append(callback)

def publish(event: Event, data):
    """Publish data to event subscribers.

    Args:
        event (Event): The event to raise.
        data: The data to publish with it."""
    for callback in event_registry.get(event,  []):
        callback(data)
