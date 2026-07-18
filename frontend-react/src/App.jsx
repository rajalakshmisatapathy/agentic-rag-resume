import React, { useState } from 'react';
import './App.css';
import UploadPage from './components/UploadPage';
import ChatPage from './components/ChatPage';

function App() {
  const [page, setPage] = useState('upload');
  const [resumeName, setResumeName] = useState('');

  const handleUploadSuccess = (name) => {
    setResumeName(name);
    setPage('chat');
  };

  const handleReset = () => {
    setResumeName('');
    setPage('upload');
  };

  return (
    <div>
      {page === 'upload' && (
        <UploadPage onUploadSuccess={handleUploadSuccess} />
      )}
      {page === 'chat' && (
        <ChatPage resumeName={resumeName} onReset={handleReset} />
      )}
    </div>
  );
}

export default App;