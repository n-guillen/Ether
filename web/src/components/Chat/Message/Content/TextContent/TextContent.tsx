import React from "react";

// The actual text content structure
export interface TextContentProp {
    type: 'text';
    text: string;
}

// For when we pass the content through
interface TextContentProps {
    content: TextContentProp;
}

export const TextContent: React.FC<TextContentProps> = ({content}) => {
    return (
        <div>
            <p>{content.text.split('\n').map((line, index) => (
                <React.Fragment key={index}>
                    {line}
                    <br />
                </React.Fragment>
            ))}</p>
        </div>
    )
}