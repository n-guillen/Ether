import React from 'react'
import './home.css'

const Home: React.FC = () => {
    return (
        <div className='container'>
            <div className='chat'>
                <div className='intro-header'>
                    <h1>How can I help you?</h1>
                    <p>Ask for assistance with completing tasks.</p>
                </div>
            </div>
            <div className='input'>
                <textarea placeholder='Ask a question or make a request...'></textarea>
            </div>
        </div>
    );
};

export default Home;