import { useState } from 'react';
import './ToolContent.css'
import { LoaderPinwheel, CircleCheck, CircleX } from 'lucide-react';

export interface ToolResultProp {
    'tool-id': string;
    successful: boolean;
    details: string;
}

// The actual tool content structure
export interface ToolContentProp {
    type: 'tool';
    'tool-id': string;
    title: string;
    finished: boolean;
    input: {[key: string]: string | number};
    result?: ToolResultProp;
}

// For when we pass the content through
interface ToolContentProps {
    content: ToolContentProp;
}

export const ToolContent: React.FC<ToolContentProps> = ({ content }) => {
    const [isOpen, setIsOpen] = useState(false);
    let statusIcon;
    let statusClass = "tool-content";

    if (content.finished) {
        if (content.result?.successful) {
            statusIcon = <CircleCheck className="status-icon" size={20} strokeWidth={1} stroke='#4a8941' />;
            statusClass += " success";
        } else {
            statusIcon = <CircleX className="status-icon" size={20} strokeWidth={1} />;
            statusClass += " fail";
        }
    } else {
        statusIcon = <LoaderPinwheel className="status-icon loading" size={20} strokeWidth={1} />;
        statusClass += " working";
    }

    return (
        <div className={statusClass} onClick={() => setIsOpen(!isOpen)}>
            <div className="header">
                {statusIcon}
                <p>{content.title}</p>
            </div>
            <div className={`info ${isOpen ? "open" : "closed"}`}>
                {Object.entries(content.input).map(([key, value]) => (
                    <p key={key}>
                        <span id="key">{key}</span>:<span id="value">{value}</span>
                    </p>
                ))}
                {content.result && (
                    <div className='result'>
                        <p>{content.result?.details}</p>
                    </div>
                )}
            </div>
        </div>
    );
};