import React, { useState, useEffect } from 'react';
import './App.css';
import UploadPage from './components/UploadPage';
import ChatPage from './components/ChatPage';

function App() {
  const [page, setPage] = useState('upload');
  const [resumeName, setResumeName] = useState('');
  const [checking, setChecking] = useState(true);

  useEffect(() => {
    const savedPage = sessionStorage.getItem('page');
    const savedResume = sessionStorage.getItem('resumeName');

    if (savedPage === 'chat' && savedResume) {
      fetch('http://localhost:8000/health')
        .then((res) => {
          if (res.ok) {
            setPage('chat');
            setResumeName(savedResume);
          } else {
            sessionStorage.clear();
          }
        })
        .catch(() => {
          sessionStorage.clear();
        })
        .finally(() => setChecking(false));
    } else {
      setChecking(false);
    }
  }, []);

  const handleUploadSuccess = (name) => {
    sessionStorage.setItem('page', 'chat');
    sessionStorage.setItem('resumeName', name);
    setResumeName(name);
    setPage('chat');
  };

  const handleReset = () => {
    setResumeName('');
    setPage('upload');
    sessionStorage.clear();
  };

  if (checking) {
    return (
      <div style={{ textAlign: 'center', marginTop: '3rem', color: '#6c47ff' }}>
        Loading...
      </div>
    );
  }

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