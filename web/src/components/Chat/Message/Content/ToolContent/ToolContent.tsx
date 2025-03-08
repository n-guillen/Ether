import React from "react";
import './ToolContent.css'
import { LoaderPinwheel, CircleCheck } from 'lucide-react';

// The actual tool content structure
export interface ToolContentProp {
    type: 'tool';
    'tool-id': string;
    title: string;
    finished: boolean;
    successful: boolean;
}

// For when we pass the content through
interface ToolContentProps {
    content: ToolContentProp;
}

export const ToolContent: React.FC<ToolContentProps> = ({content}) => {
    return (
        <div className="tool-content">
            <LoaderPinwheel className="status-icon loading" size={20} strokeWidth={1} />
            <p>{content.title}</p>
        </div>
    )
}