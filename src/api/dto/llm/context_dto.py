"""
context_dto.py

This module defines the DTO for user context data we'd expect to deserialize from the front-end.
"""

# Imports
from pydantic import BaseModel, ValidationError
from typing import List, Literal, Union
from datetime import datetime, timezone

from ....domain.entities.llm.context import *
from ....domain.entities.llm.content import *

# Defining content DTO
class TextContentDTO(BaseModel):
    type: Literal['text']
    text: str

class ToolContentDTO(BaseModel):
    type: Literal['tool']
    id: str
    title: str
    finished: bool
    successful: bool
    input: dict

ContentDTO = Union[TextContentDTO, ToolContentDTO]

# Defining the context DTO
class ContextDTO(BaseModel):
    type: Literal[ContextType.user.value, ContextType.assistant.value]
    id: str
    content: List[ContentDTO]
    timestamp: str

    def to_model(self) -> Context:
        """Maps context dto to an actual domain object that can be used by logic."""
        # Iterate through all of the sent content to collect
        user_content = []

        for content in self.content: # Iterate through all of the different kinds of content
            if content.type == "text":
                mapped_content = TextContent(content.text)
                user_content.append(mapped_content)

        user_context = Context(user_content, ContextType.user)  # Create user context to process
        return user_context

    @classmethod
    def to_dto(cls, context: Context) -> "ContextDTO":
        collected_content = []

        for content in context.content:
            if content.type == ContentType.text:
                text_content: TextContent = content
                collected_content.append(TextContentDTO(type=ContentType.text.value, text=text_content.text))

            if content.type == ContentType.tool_use:
                tool_use_content: ToolUseContent = content
                collected_content.append(
                    ToolContentDTO(
                        type='tool',
                        id=tool_use_content.id,
                        title=tool_use_content.name,
                        finished=False,
                        successful=False,
                        input=tool_use_content.input
                    )
                )
        
        return cls(
            type=context.type.value,
            id=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")[:-3],
            content=collected_content,
            timestamp=datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
        )
