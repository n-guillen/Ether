import React from 'react';
import { TextContentProp, TextContent } from './TextContent/TextContent';
import { ToolContentProp, ToolContent } from './ToolContent/ToolContent';

export type ContentProp = TextContentProp | ToolContentProp;

// For when we pass the content through
interface ContentProps {
    content: ContentProp;
}

export const Content: React.FC<ContentProps> = ({content}) => {
    switch (content.type) {
        case 'text':
            return <TextContent content={content}/>
        case 'tool':
            return <ToolContent content={content}/>
        default:
            break;
    }
}