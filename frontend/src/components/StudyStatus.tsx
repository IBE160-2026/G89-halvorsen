import type { StudyController } from '../study/useStudySession'
export function StudyStatus({ study }: { study: StudyController }) {
  const { state } = study
  const cardView = state.view === 'flashcards' && !state.uncertain
  const text = cardView ? (state.cardLoading ? 'Loading saved Flashcards…' : state.cardMessage) : state.phase === 'loading-quiz' ? 'Loading saved Quiz…' : state.phase === 'loading' ? 'Loading saved summary…' : state.message
  if (!text) return null
  return <section className="study-status" aria-label="Study status">
    <p role="status">{text}</p>
    {(cardView ? !state.cardLoading && state.cardRecovery : state.phase === 'idle' && state.recovery) && <button type="button" onClick={() => void study.retry()}>
      {state.recovery === 'validate' ? 'Check session' : 'Try again'}
    </button>}
  </section>
}
