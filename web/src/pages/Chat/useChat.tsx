import { useState, useEffect, useRef } from "react";
import { MessageProp } from "@/components/Chat/Message/Message";
import { TextContentProp } from '@/components/Chat/Message/Content/TextContent/TextContent'
import { ToolContentProp, ToolResultProp } from '@/components/Chat/Message/Content/ToolContent/ToolContent'
import { SocketService } from "./socketService";

export const useChat = () => {
    const socketRef = useRef<SocketService | null>(null);
    const [input, setInput] = useState('');
    const [messages, setMessages] = useState<MessageProp[]>([]); // The list of messages for the chat
    const [isLocked, setIsLocked] = useState<boolean>(false); // If the chat is locked or not

    useEffect(() => {
        socketRef.current = new SocketService(); // Initialize a socket on mount

        // Subscribe to the back-end events and handle with logic
        socketRef.current.subscribe('newMessage', (data) => {
            addMessage(data)
        });
        socketRef.current.subscribe('toolResult', (data: ToolResultProp) => {
            updateToolFinished(data);
        });
        socketRef.current.subscribe('processingResponse', (data) => {
            setIsLocked(data.processing);
        });

        // Cleanup function: disconnect the socket when the component unmounts
        return () => {
            socketRef.current?.disconnect();
            socketRef.current = null;
        };
    }, []);

    // Adding a new message to state
    const addMessage = (message: MessageProp) => {
        setMessages((prev) => [...prev, message]);
    }

    // Handle sending the user message
    const handleSendMessage = () => {
        if (input.trim()) {
            var inputText: TextContentProp = {
                type: 'text',
                text: input
            }
            const userMessage: MessageProp = {
                id: Date.now().toString(),
                type: 'user',
                content: [inputText],
                timestamp: new Date(),
            }

            addMessage(userMessage);
            setInput('') // Clear the input
            setIsLocked(true);

            socketRef.current?.emit('sendMessage', userMessage); // Emit the message over the socket
        }
    }

    // Update a tool's state
    const updateToolFinished = (data: ToolResultProp) => {
        setMessages(prevMessages =>
            prevMessages.map(message => ({
                ...message,
                content: message.content.map(item => {
                    // If the item is a tool and the tool-id matches, update the finished status
                    if (item.type === 'tool' && item['tool-id'] === data['tool-id']) {
                        item.finished = true;
                        item.result = data;

                        return { ...item };
                    }
                    return item;
                }),
            }))
        );
    };

    return {
        input,
        setInput,
        messages,
        addMessage,
        isLocked,
        setIsLocked,
        handleSendMessage
    };
};