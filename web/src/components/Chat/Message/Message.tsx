import React from 'react';
import { Content, ContentProp } from './Content/Content';

import './Message.css'

// The message prop interface
export interface MessageProps {
    id: string;
    type: 'user' | 'assistant';
    content: ContentProp[];
    timestamp: Date;
}

// The message component takes a message object and renders it
const Message: React.FC<MessageProps> = ({ id, type, content, timestamp }) => {
    return (
        <div className={`message ${type}`} data-id={id}>
            <div className='from' >
                <div id='avatar'>

                </div>
                <div id='meta'>
                    <p id='type'>{type}</p>
                    <p id='timestamp'>{timestamp.toLocaleTimeString()}</p>
                </div>
            </div>
            <div className='content'>
                {content.map((item, index) => (
                    <Content key={index} content={item}/>
                ))}
            </div>
            <div className='space'></div>
        </div>
    )
}

export default Message