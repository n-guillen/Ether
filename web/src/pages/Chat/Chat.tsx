import React, {} from 'react'

import Welcome from '@/components/Chat/Welcome/Welcome'
import { Message } from '@/components/Chat/Message/Message'
import Input from '@/components/Chat/Input/Input'
import { useChat } from './useChat'

import './Chat.css'

const Chat: React.FC = () => {
    const { input, setInput, messages, isLocked, handleSendMessage} = useChat();

    // Listen for Enter on the input textarea
    const handleKeyDown = (event: React.KeyboardEvent<HTMLTextAreaElement>) => {
        if (event.key === "Enter" && !isLocked) {
            event.preventDefault(); // Prevents new lines in the textarea
            handleSendMessage();
        }
    };

    return (
        <div className='container'>
            <div className='chat'>
                {messages.length === 0 ? (
                    // Display the welcome header
                    <Welcome />
                ):(
                    // Otherwise, display each message in state
                    <div className='message-list'>
                        {messages.map(message => (
                            <Message
                                key={message.id}
                                id={message.id}
                                type={message.type}
                                content={message.content}
                                timestamp={message.timestamp}
                            />
                        ))}
                        {isLocked && (
                            <div className='message assistant'>
                                <div className='from'><div id='avatar'></div></div>
                                <div className='content'>
                                    <div className='processing'></div>
                                </div>
                                <div className='space'></div>
                            </div>
                        )}
                    </div>
                )}
            </div>

            <Input
                input={input}
                setInput={setInput}
                handleKeyDown={handleKeyDown}
                handleSendMessage={handleSendMessage}
                disabled={isLocked}
            />
        </div>
    );
};

export default Chat;