import React, {useState, useEffect} from 'react'

import Message, {MessageProps} from '../components/Message'
import { Button } from "@/components/ui/button"

import './home.css'

// Uncomment and configure this when you're ready to integrate Socket.IO
// import io from 'socket.io-client';
// const socket = io('http://your-backend-url');

const Home: React.FC = () => {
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
            // Create a new message object
            const userMessage: MessageProps = {
                id: Date.now().toString(),
                type: 'user',
                content: input,
            }

            // Add the message to state, which will update the UI
            addMessage(userMessage);

            // Placeholder for sending the message via Socket.IO to your backend
            // socket.emit('sendMessage', userMessage);

            // Clear the input field after sending
            setInput('')

            /* DEMO MESSAGES */
            var demoMessage: MessageProps = { id: '1', type: 'assistant', content: 'Yes of course! I\'ll go ahead and create three text files on your desktop each with a random color as the suffix on the end of each file.' }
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
                    // Display the introductory header
                    <div className='intro-header'>
                        <h1>How can I help you?</h1>
                        <p>Ask for assistance with completing tasks.</p>
                    </div>
                ):(
                    // Otherwise, display each message in state
                    <div className='conversation-container'>
                        <div className='header'>
                            <p>Example conversation</p>
                        </div>
                        <div className='message-list'>
                            {messages.map(message => (
                                <Message
                                    key={message.id}
                                    id = { message.id }
                                    type = { message.type }
                                    content = { message.content }
                                />
                            ))}
                        </div>
                    </div>
                )}
            </div>
            <div className='input'>
                <textarea 
                    placeholder='Ask a question or make a request...'
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyDown={handleKeyDown}
                />
                {/* <button onClick={handleSend}>↲</button> */}
                <Button>Send</Button>
            </div>
        </div>
    );
};

export default Home;