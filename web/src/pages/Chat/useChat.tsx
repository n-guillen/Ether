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
            updateToolFinished(data)
        });
        // socketRef.current.subscribe('processingResponse', (data) => {
        //     setIsLocked(data.processing);
        // });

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

    const updateToolFinished = (data: ToolContentProp) => {
        setMessages(prevMessages =>
            prevMessages.map(message => ({
                ...message,
                content: message.content.map(item => {
                    // If the item is a tool and the tool-id matches, update the finished status
                    if (item.type === 'tool' && item['tool-id'] === data['tool-id']) {
                        item.finished = true;
                        item.result = data.result
                        return { ...item };
                    }
                    return item;
                }),
            }))
        );
    };

    return {input, setInput, messages, addMessage, isLocked, setIsLocked, handleSendMessage};
};