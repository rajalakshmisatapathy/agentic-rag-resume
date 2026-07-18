import React, { useState } from 'react';
import { useDropzone } from 'react-dropzone';
import { uploadResume } from '../api/client';

function UploadPage({ onUploadSuccess }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    accept: { 'application/pdf': ['.pdf'] },
    maxFiles: 1,
    onDrop: (acceptedFiles) => {
      setFile(acceptedFiles[0]);
      setError('');
    },
  });

  const handleUpload = async () => {
    if (!file) return;
    setLoading(true);
    setError('');
    try {
      await uploadResume(file);
      onUploadSuccess(file.name);
    } catch (err) {
      setError('Upload failed. Make sure the API is running.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <div className="header">
        <h1>📄 Resume Q&A Assistant</h1>
        <p>Upload a candidate resume to get started</p>
      </div>

      <div className="container">
        <div className="card">
          <h3 style={{ marginBottom: '1.5rem', color: '#0a2342' }}>
            📁 Upload Resume
          </h3>

          <div
            {...getRootProps()}
            className="dropzone"
            style={{ background: isDragActive ? '#e8f1f8' : '' }}
          >
            <input {...getInputProps()} />
            <div className="icon">📄</div>
            {isDragActive
              ? <p>Drop the PDF here...</p>
              : <p>Drag & drop a PDF resume here, or click to select</p>
            }
          </div>

          {file && (
            <div className="file-name">
              ✅ Selected: {file.name}
            </div>
          )}

          {error && (
            <p style={{ color: 'red', marginBottom: '1rem' }}>{error}</p>
          )}

          <button
            className="btn"
            onClick={handleUpload}
            disabled={!file || loading}
          >
            {loading ? 'Uploading & Indexing...' : 'Upload & Continue →'}
          </button>
        </div>

        <div className="footer">
          Built with LangGraph · ChromaDB · Groq · React
        </div>
      </div>
    </div>
  );
}

export default UploadPage;