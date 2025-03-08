import React, {useState, useEffect} from 'react'

import Welcome from '@/components/Chat/Welcome/Welcome'
import Message, {MessageProps} from '@/components/Chat/Message/Message'
import { TextContentProp } from '@/components/Chat/Message/Content/TextContent/TextContent'
import Input from '@/components/Chat/Input/Input'

import './Chat.css'
import { ToolContentProp } from '@/components/Chat/Message/Content/ToolContent/ToolContent'

// Uncomment and configure this when you're ready to integrate Socket.IO
// import io from 'socket.io-client';
// const socket = io('http://your-backend-url');

const Chat: React.FC = () => {
    const [messages, setMessage] = useState<MessageProps[]>([]);
    const [input, setInput] = useState('');

    // This useEffect hook is where you'd set up your socket listeners.
    // For now, it's commented out until you're ready to connect to your backend.
    /*useEffect(() => {
      // Listen for new messages from the server and add them to the state
      socket.on('newMessage', (message: MessageProps) => {
        addMessage(message);
      });
  
      // Cleanup the socket connection when the component unmounts
      return () => {
        socket.off('newMessage');
      };
    }, []);*/

    // Add message to conversation state
    const addMessage = (message: MessageProps) => {
        setMessage(prevMessages => [...prevMessages, message]);
    }

    // Handle sending the message
    const handleSend = () => {
        if(input.trim()){
            // Take the input text and turn it into text content
            var inputText: TextContentProp = {
                type: 'text',
                text: input
            }

            // Create a new message object
            const userMessage: MessageProps = {
                id: Date.now().toString(),
                type: 'user',
                content: [inputText],
                timestamp: new Date(),
            }

            // Add the message to state, which will update the UI
            addMessage(userMessage);

            // Placeholder for sending the message via Socket.IO to your backend
            // socket.emit('sendMessage', userMessage);

            // Clear the input field after sending
            setInput('')
            
            /* DEMO MESSAGES */
            var demoText: TextContentProp = {
                type: 'text',
                text: 'Yes of course! I\'ll go ahead and create three text files on your desktop each with a random color as the suffix on the end of each file.'
            }
            var demoTool: ToolContentProp = {
                type: 'tool',
                'tool-id': 'a1b2c3d4e5f6g7h8i9j10k11l12m13n14o15',
                title: 'Creating files',
                finished: false,
                successful: false

            }
            var demoMessage: MessageProps = { id: '1', type: 'assistant', content: [demoText, demoTool], timestamp: new Date() }
            addMessage(demoMessage)
        }
    }

    // Listen for Enter on the input textarea
    const handleKeyDown = (event: React.KeyboardEvent<HTMLTextAreaElement>) => {
        if (event.key === "Enter") {
            event.preventDefault(); // Prevents new lines in the textarea
            handleSend();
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
                    </div>
                )}
            </div>

            <Input
                input={input}
                setInput={setInput}
                handleKeyDown={handleKeyDown}
                handleSend={handleSend}
            />
        </div>
    );
};

export default Chat;