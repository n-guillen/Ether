import React from "react";
import './ToolContent.css'
import { LoaderPinwheel, CircleCheck, CircleX } from 'lucide-react';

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
    if (content.finished) {
        if (content.successful) {
            return (
                <div className="tool-content success">
                    <CircleCheck className="status-icon" size={20} strokeWidth={1} />
                    <p>{content.title}</p>
                </div>
            )
        } else {
            return (
                <div className="tool-content fail">
                    <CircleX className="status-icon" size={20} strokeWidth={1} />
                    <p>{content.title}</p>
                </div>
            )
        }
    } else {
        return (
            <div className="tool-content working">
                <LoaderPinwheel className="status-icon loading" size={20} strokeWidth={1} />
                <p>{content.title}</p>
            </div>
        )
    };
}