import React from 'react';
import ReactMarkdown from 'react-markdown';
import './ChatMessage.css';

function ChatMessage({ message }) {
  const { text, sender, timestamp, status } = message;

  const formatTime = (timestamp) => {
    const date = new Date(timestamp);
    return date.toLocaleTimeString('en-US', {
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  return (
    <div className={`message ${sender}`}>
      <div className="message-content">
        <div className="message-text">
          <ReactMarkdown>{text}</ReactMarkdown>
        </div>
        <div className="message-meta">
          <span className="message-time">{formatTime(timestamp)}</span>
          {status && status === 'error' && (
            <span className="message-status error">Error</span>
          )}
        </div>
      </div>
    </div>
  );
}

export default ChatMessage;
