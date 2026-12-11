import { useEffect, useState } from 'react'
import { getHealth } from './api/client'
import brand from './assets/brand.svg'
import './App.css'
import { useStudySession } from './study/useStudySession'
import { Home } from './components/Home'
import { Flashcards } from './components/Flashcards'
import { Quiz } from './components/Quiz'
import { Summary } from './components/Summary'
import { StudyStatus } from './components/StudyStatus'
import { SourcePanel } from './components/SourcePanel'
import { NewSessionDialog } from './components/NewSessionDialog'

function App() {
  const study = useStudySession()
  const { state } = study
  const showSummary = state.view === 'summary' && !!state.active?.summary && !state.uncertain
  const showQuiz = state.view === 'quiz' && !!state.active?.summary && !state.uncertain
  const showFlashcards = state.view === 'flashcards' && !!state.active && !state.uncertain
  const showLearning = showSummary || showQuiz || showFlashcards
  const [confirming, setConfirming] = useState<{ handle: string | null; summary: boolean; trigger: HTMLElement | null } | null>(null)
  const openNewSession = () => setConfirming({ handle: state.active?.handle ?? null,
    summary: showSummary, trigger: document.activeElement as HTMLElement | null })
  const confirmationValid = !!confirming && confirming.handle === (state.active?.handle ?? null) &&
    confirming.summary === showSummary && !!confirming.trigger?.isConnected && !!confirming.trigger.getClientRects().length
  const cancelNewSession = () => { const target = confirming?.trigger; setConfirming(null); study.restoreFocus(target) }
  useEffect(() => {
    if (confirming && !confirmationValid) {
      const frame = requestAnimationFrame(() => { setConfirming(null); study.restoreFocus() })
      return () => cancelAnimationFrame(frame)
    }
  }, [confirming, confirmationValid, study])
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
    <div className={`app-shell ${showSummary ? 'summary-canvas' : showQuiz ? 'quiz-canvas' : showFlashcards ? 'flashcards-canvas' : ''}`}>
      <a className="skip-link" href="#main">Skip to main content</a>
      <header className="brandbar">
        <span className="brand"><img src={brand} alt="" />AI Study Buddy</span>
        <nav aria-label="Study navigation">
          <a href="/home" aria-current={!showLearning ? 'page' : undefined} onClick={event => { event.preventDefault(); study.navigate('home') }}>Home</a>
          <button type="button" aria-current={showSummary ? 'page' : undefined} disabled={!state.active?.summary || state.uncertain} onClick={() => study.navigate('summary')}>Summary</button>
          <button type="button" aria-current={showFlashcards ? 'page' : undefined} disabled={!state.active || state.uncertain} onClick={() => study.navigate('flashcards')}>Flashcards</button>
          <button type="button" aria-current={showQuiz ? 'page' : undefined} disabled={!state.active?.summary || state.uncertain} onClick={() => study.navigate('quiz')}>Quiz</button>
        </nav>
      </header>
      <main id="main" tabIndex={-1}>
        <div hidden={showLearning} className="home-artwork" aria-hidden="true">
          <span className="corner-blob blob-sage" />
          <span className="corner-blob blob-yellow" />
          <span className="corner-blob blob-blue" />
        </div>
        <div className="home-composition" hidden={showLearning}>
          <div className="intro">
            <h1>Make studying easier</h1>
            <p>Your study space for summaries, flashcards and quizzes.</p>
            <p className="demo-label">{state.startup === 'own-pdf' ? 'Own PDF · Temporary study session' : 'Saved-content demo · Local preview'}</p>
          </div>
          <div className="home-scene">
            <div className="pdf-decoration" aria-hidden="true">
              <div className="paper-sheet"><span className="paper-line" /><span className="paper-line" /><span className="paper-line" /><span className="paper-line" /><span className="pdf-badge">PDF</span></div>
              <svg className="paper-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeLinecap="round" strokeLinejoin="round"><path d="m15 10 5 5-5 5M4 4v7a4 4 0 0 0 4 4h12" /></svg>
            </div>
            <section className="welcome-card" aria-labelledby="home-title">
              <Home study={study} onNewSession={openNewSession} />
              {!showLearning && <StudyStatus study={study} />}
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
        {state.active?.summary && !state.uncertain && <div hidden={!showSummary}>
          <Summary fileName={state.active.fileName} own={state.active.own} summary={state.active.summary} onNewSession={openNewSession}
            onQuiz={() => study.navigate('quiz')} onSource={(explanation, trigger) => study.openSource(state.active!.summary!, explanation, trigger)} />
          {showSummary && <StudyStatus study={study} />}
        </div>}
        {showQuiz && <><Quiz study={study} onNewSession={openNewSession} /><StudyStatus study={study} /></>}
        {showFlashcards && <><Flashcards study={study} onNewSession={openNewSession} /><StudyStatus study={study} /></>}
      </main>
      <footer id="unavailable-features">Made for focused learning.</footer>
      {showLearning && state.source && <SourcePanel inspection={state.source} onClose={study.closeSource} />}
      {confirmationValid && <NewSessionDialog onCancel={cancelNewSession} onConfirm={() => { study.end(); setConfirming(null) }} />}
    </div>
  )
}

export default App
