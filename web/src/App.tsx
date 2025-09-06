import React, { useState } from 'react';
import ReactMarkdown from 'react-markdown';
import './App.css';

function App() {
  const [file, setFile] = useState<File | null>(null);
  const [result, setResult] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files?.[0]) {
      setFile(e.target.files[0]);
      setResult(null);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) return;

    setLoading(true);
    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await fetch('http://localhost:8000/check-adr', {
        method: 'POST',
        body: formData,
      });
      
      // The API returns the markdown content directly as a string
      let data = await response.text();
      
      // If the response is a JSON-encoded string, parse it
      try {
        const parsed = JSON.parse(data);
        if (typeof parsed === 'string') {
          data = parsed;
        }
      } catch (e) {
        // If parsing fails, use the raw text
      }
      
      setResult(data);
    } catch (error) {
      console.error('Error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>ADR Compliance Checker</h1>
        
        <form onSubmit={handleSubmit} className="upload-form">
          <input
            type="file"
            onChange={handleFileChange}
            accept=".txt,.md,.doc,.docx,.pdf"
            required
          />
          <button type="submit" disabled={!file || loading}>
            {loading ? 'Checking...' : 'Check ADR'}
          </button>
        </form>

        {result && (
          <div className="result">
            <h2>ADR Analysis Result</h2>
            <div className="markdown-content">
              <ReactMarkdown>{result}</ReactMarkdown>
            </div>
          </div>
        )}
      </header>
    </div>
  );
}

export default App;
