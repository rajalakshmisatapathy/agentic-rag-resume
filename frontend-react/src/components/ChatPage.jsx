import React, { useState, useRef, useEffect } from 'react';
import { askQuestion } from '../api/client';

function ChatPage({ resumeName, onReset }) {
  const [messages, setMessages] = useState(() => {
    const saved = sessionStorage.getItem('chatHistory');
    return saved ? JSON.parse(saved) : [
      {
        role: 'assistant',
        text: `Hi! I've analyzed ${resumeName}. Ask me anything about the candidate.`,
      },
    ];
  });
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const bottomRef = useRef(null);
  const abortRef = useRef(null);
  const lastQuestionRef = useRef('');

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  useEffect(() => {
    sessionStorage.setItem('chatHistory', JSON.stringify(messages));
  }, [messages]);

  const handleSend = async () => {
    if (!input.trim() || loading) return;

    const question = input.trim();
    lastQuestionRef.current = question;
    setInput('');
    setMessages((prev) => [...prev, { role: 'user', text: question }]);
    setLoading(true);

    abortRef.current = new AbortController();

    try {
      const response = await askQuestion(question, abortRef.current.signal);
      const answer = response.data.answer;
      setMessages((prev) => [...prev, { role: 'assistant', text: answer }]);
    } catch (err) {
      if (err.name === 'CanceledError') {
        // Restore last question to input on stop
        setInput(lastQuestionRef.current);
        // Remove the user message that was added
        setMessages((prev) => prev.slice(0, -1));
      } else {
        setMessages((prev) => [
          ...prev,
          { role: 'assistant', text: 'Sorry, something went wrong. Please try again.' },
        ]);
      }
    } finally {
      setLoading(false);
      abortRef.current = null;
    }
  };

  const handleStop = () => {
    if (abortRef.current) {
      abortRef.current.abort();
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div>
      <div className="header">
        <h1>💬 Resume Q&A Assistant</h1>
        <p>Chatting about: {resumeName}</p>
      </div>

      <div className="container">
        <button className="btn-secondary" onClick={onReset}>
          ← Upload Another Resume
        </button>

        <div className="card">
          <div className="chat-window">
            {messages.map((msg, i) => (
              <div key={i} className={`message ${msg.role}`}>
                <span className="label">
                  {msg.role === 'user' ? 'You' : '🤖 Assistant'}
                </span>
                <div className="bubble">{msg.text}</div>
              </div>
            ))}

            {loading && (
              <div className="message assistant">
                <span className="label">🤖 Assistant</span>
                <div className="bubble" style={{ color: '#6c8ea4' }}>
                  Thinking...
                </div>
              </div>
            )}

            <div ref={bottomRef} />
          </div>

          <div className="chat-input-row">
            <input
              type="text"
              placeholder="Ask anything about the candidate..."
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={handleKeyDown}
              disabled={loading}
            />
            {loading ? (
              <button className="btn-stop" onClick={handleStop} title="Stop">
                <svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <rect x="4" y="4" width="16" height="16" rx="2"/>
                </svg>
              </button>
            ) : (
              <button
                className="btn"
                onClick={handleSend}
                disabled={!input.trim()}
              >
                Send
              </button>
            )}
          </div>
        </div>

        <div className="footer">
          Built with LangGraph · ChromaDB · Groq · React
        </div>
      </div>
    </div>
  );
}

export default ChatPage;