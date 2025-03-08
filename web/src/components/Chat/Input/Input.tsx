import React from 'react';
import { Button } from "@/components/ui/button"

import './Input.css'

interface InputProps {
    input: string;
    setInput: (value: string) => void;
    handleKeyDown: (event: React.KeyboardEvent<HTMLTextAreaElement>) => void;
    handleSend: () => void;
}

const Input: React.FC<InputProps> = ({ input, setInput, handleKeyDown, handleSend }) => {
    return (
        <div className="input">
            <textarea
                placeholder="Ask a question or make a request..."
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyDown={handleKeyDown}
            />
            <Button onClick={handleSend}>Send</Button>
        </div>
    );
};

export default Input;