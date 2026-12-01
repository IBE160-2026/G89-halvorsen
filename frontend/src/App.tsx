import { useEffect, useState } from 'react'
import { getHealth } from './api/client'
import brand from './assets/brand.svg'
import './App.css'

function App() {
  const [health, setHealth] = useState<'checking' | 'ok' | 'unavailable'>('checking')
  const [attempt, setAttempt] = useState(0)
  useEffect(() => {
    const controller = new AbortController()
    void getHealth(controller.signal).then(
      () => setHealth('ok'),
      () => { if (!controller.signal.aborted) setHealth('unavailable') },
    )
    return () => controller.abort()
  }, [attempt])

  return (
    <div className="app-shell">
      <a className="skip-link" href="#main">Skip to main content</a>
      <header className="brandbar">
        <span className="brand"><img src={brand} alt="" />AI Study Buddy</span>
        <nav aria-label="Study navigation">
          <a href="/home" aria-current="page">Home</a>
          {['Summary', 'Flashcards', 'Quiz'].map(label => (
            <button key={label} type="button" disabled aria-describedby="coming-soon">{label}</button>
          ))}
        </nav>
      </header>
      <main id="main" tabIndex={-1}>
        <div className="home-artwork" aria-hidden="true">
          <span className="corner-blob blob-sage" />
          <span className="corner-blob blob-yellow" />
          <span className="corner-blob blob-blue" />
        </div>
        <div className="home-composition">
          <div className="intro">
            <h1>Make studying easier</h1>
            <p>Your study space for summaries, flashcards and quizzes.</p>
            <p className="demo-label">Saved-content demo · Local preview</p>
          </div>
          <div className="home-scene">
            <div className="pdf-decoration" aria-hidden="true">
              <div className="paper-sheet"><span className="paper-line" /><span className="paper-line" /><span className="paper-line" /><span className="paper-line" /><span className="pdf-badge">PDF</span></div>
              <svg className="paper-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeLinecap="round" strokeLinejoin="round"><path d="m15 10 5 5-5 5M4 4v7a4 4 0 0 0 4 4h12" /></svg>
            </div>
            <section className="welcome-card" aria-labelledby="welcome-title">
              <div className="welcome-intro">
                <svg className="upload-cloud" aria-hidden="true" viewBox="0 0 64 64" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"><path d="M19 47H15a11 11 0 0 1-1-22 18 18 0 0 1 35-3 13 13 0 0 1 0 25h-4M32 53V29m-9 9 9-9 9 9" /></svg>
                <h2 id="welcome-title">Your study space is taking shape</h2>
                <p id="coming-soon">Summary, Flashcards and Quiz are not available yet. Reviewed saved study material and temporary sessions are coming in later updates.</p>
              </div>
              <div className="local-note">
                <h3>No document needed today</h3>
                <p>This starting screen checks only your local app. Uploads, settings, study sessions and fresh AI generation are not available in this preview.</p>
                <p>No API key or paid account is needed. No study document is shared or saved by this screen.</p>
              </div>
              <section className="health" aria-labelledby="health-title">
                <h3 id="health-title">Local app status</h3>
                <p role="status">{health === 'ok' ? 'Connected — your local API is running.' : health === 'checking' ? 'Checking the local API…' : 'Local API unavailable. Check the backend terminal and try again.'}</p>
                <button type="button" onClick={() => { setHealth('checking'); setAttempt(value => value + 1) }}>Check connection</button>
              </section>
            </section>
            <div className="tools-decoration" aria-hidden="true">
              <div className="mini-tool mini-summary">
                <strong>Summary</strong>
                <div className="mini-summary-sheet">{[0, 1, 2].map(row => <span className="mini-row" key={row}><b /><em /></span>)}</div>
              </div>
              <div className="mini-tool mini-flashcards"><strong>Flashcards</strong><div className="mini-card-back" /><div className="mini-card-front"><span /><span /><span /></div></div>
              <div className="mini-tool mini-quiz">
                <strong>Quiz</strong><div className="mini-quiz-row"><b /><span /></div><div className="mini-quiz-row"><b /><span /></div>
                <span className="mini-check"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M20 6 9 17l-5-5" /></svg></span>
              </div>
            </div>
          </div>
        </div>
      </main>
      <footer>Made for focused learning. This preview contains no study content.</footer>
    </div>
  )
}

export default App
