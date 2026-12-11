import type { StudyController } from '../study/useStudySession'
export function StudyStatus({ study }: { study: StudyController }) {
  const { state } = study
  const cardView = state.view === 'flashcards' && !state.uncertain && !state.recovery && !state.message && state.phase === 'idle'
  const own = state.active?.own || state.startup === 'own-pdf'
  const text = state.phase === 'preparing' ? state.preparationMessage : cardView ? (state.cardLoading ? (own ? 'Generating Flashcards…' : 'Loading saved Flashcards…') : state.cardMessage) : state.phase === 'loading-quiz' ? (own ? 'Generating Quiz…' : 'Loading saved Quiz…') : state.phase === 'loading' ? (own ? 'Generating summary…' : 'Loading saved summary…') : state.message
  if (!text) return null
  return <section className="study-status" aria-label="Study status">
    <p role="status">{text}</p>
    {(cardView ? !state.cardLoading && state.cardRecovery : state.phase === 'idle' && state.recovery) && <button type="button" onClick={() => void study.retry()}>
      {state.recovery === 'validate' ? 'Check session' : 'Try again'}
    </button>}
  </section>
}
