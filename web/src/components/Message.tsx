import React from 'react';

// The message prop interface
export interface MessageProps {
    id: string;
    type: 'user' | 'assistant';
    content: string;
}

// The message component takes a message object and renders it
const Message: React.FC<MessageProps> = ({id, type, content}) => {
    return (
        <div className={`message ${type}`} data-id={id}>
            <p>{content}</p>
        </div>
    )
}

export default Message