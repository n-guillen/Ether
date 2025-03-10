import { useState, useEffect, useRef } from "react";
import { MessageProp } from "@/components/Chat/Message/Message";
import { TextContentProp } from '@/components/Chat/Message/Content/TextContent/TextContent'
import { ToolContentProp } from '@/components/Chat/Message/Content/ToolContent/ToolContent'
import { SocketService } from "./socketService";

export const useChat = () => {
    const socketRef = useRef<SocketService | null>(null);
    const [input, setInput] = useState('');
    const [messages, setMessages] = useState<MessageProp[]>([]); // The list of messages for the chat
    const [isLocked, setIsLocked] = useState<boolean>(false); // If the chat is locked or not

    // Initialize a socket on mount
    useEffect(() => {
        socketRef.current = new SocketService();

        // Handling recieving a new message from the back-end
        socketRef.current.subscribe('newMessage', (data) => {
            setMessages((prev) => [...prev, data]); // Assume data is the same format as the MessageProp
            setIsLocked(false); // Unlock chatting
        });
        socketRef.current.subscribe('toolResult', (data) => {
            updateToolFinished(data['tool-id'], data.finished, data.successful)
        });

    }, []);

    // Adding a new message to state
    const addMessage = (message: MessageProp) => {
        setMessages((prev) => [...prev, message]);
    }

    // Handle sending the user message
    const handleSendMessage = () => {
        if (input.trim()) {
            // Take the input text and turn it into text content
            var inputText: TextContentProp = {
                type: 'text',
                text: input
            }

            // Create a new message object with that text content
            const userMessage: MessageProp = {
                id: Date.now().toString(),
                type: 'user',
                content: [inputText],
                timestamp: new Date(),
            }

            addMessage(userMessage); // Add the message to state
            setInput('') // Clear the input
            setIsLocked(true); // Lock the chat until the model responds

            socketRef.current?.emit('sendMessage', userMessage); // Emit the message over the socket
            // sendDemoMessage(); // DEMO MESSAGE
        }
    }

    const updateToolFinished = (toolId: string, finished: boolean, successful: bool) => {
        setMessages(prevMessages =>
            prevMessages.map(message => ({
                ...message,
                content: message.content.map(item => {
                    // If the item is a tool and the tool-id matches, update the finished status
                    if (item.type === 'tool' && item['tool-id'] === toolId) {
                        item.finished = finished;
                        item.successful = successful;
                        return { ...item };
                    }
                    return item;
                }),
            }))
        );
    };

    const sendDemoMessage = () => {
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
                    var demoMessage: MessageProp = { id: '1', type: 'assistant', content: [demoText, demoTool], timestamp: new Date() }
                    addMessage(demoMessage)
    }

    return {input, setInput, messages, addMessage, isLocked, setIsLocked, handleSendMessage, sendDemoMessage};
};