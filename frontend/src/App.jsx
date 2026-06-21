import { useState } from 'react'
import './index.css'

function App() {
  const [text, setText] = useState('')
  const [source, setSource] = useState('esports')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  const handleGenerate = async () => {
    if (!text.trim()) return;
    
    setLoading(true)
    setError(null)
    setResult(null)

    try {
      const response = await fetch(`/comment?source=${source}`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          // Note: In a real app, you might securely fetch the API key from a backend proxy
          // For this demo, we assume the backend serves this and bypasses CORS, 
          // but if PRIVACY_MODE=private, it needs a key. Let's send a placeholder 
          // or assume it's running in public mode / using cookies.
          // For local testing, we might need to enter an API key, but let's assume public mode for demo UI.
        },
        body: JSON.stringify({ text })
      })

      if (!response.ok) {
        throw new Error(`API Error: ${response.statusText}`)
      }

      const data = await response.json()
      setResult(data)
    } catch (err) {
      setError(err.message || 'Failed to generate commentary.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app-container">
      <header className="header">
        <h1>Live Commentary AI</h1>
        <p>Transform raw transcripts into dynamic audio commentary instantly.</p>
      </header>

      <div className="glass-card">
        <div className="form-group">
          <label htmlFor="source">Commentary Style</label>
          <select 
            id="source" 
            value={source} 
            onChange={(e) => setSource(e.target.value)}
          >
            <option value="esports">Esports Play-by-Play</option>
            <option value="sports">Athletic Sports</option>
            <option value="news">Breaking News</option>
            <option value="meeting">Corporate Meeting</option>
          </select>
        </div>

        <div className="form-group">
          <label htmlFor="transcript">Raw Transcript</label>
          <textarea 
            id="transcript"
            rows="5" 
            placeholder="E.g., What an incredible play by the blue team to secure the objective!"
            value={text}
            onChange={(e) => setText(e.target.value)}
          ></textarea>
        </div>

        {error && (
          <div className="error-message">
            {error}
          </div>
        )}

        <button 
          className="btn-generate" 
          onClick={handleGenerate} 
          disabled={loading || !text.trim()}
        >
          {loading ? (
            <>
              <div className="spinner"></div>
              Generating...
            </>
          ) : (
            'Generate Commentary'
          )}
        </button>

        {result && (
          <div className="result-section">
            <div className="commentary-box">
              {result.commentary}
            </div>
            {result.audio_url && (
              <audio 
                controls 
                autoPlay 
                className="audio-player" 
                src={result.audio_url}
              >
                Your browser does not support the audio element.
              </audio>
            )}
          </div>
        )}
      </div>
    </div>
  )
}

export default App
