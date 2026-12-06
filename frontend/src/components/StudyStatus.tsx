import type { StudyController } from '../study/useStudySession'
export function StudyStatus({ study }: { study: StudyController }) {
  const { state } = study
  const text = state.phase === 'loading-quiz' ? 'Loading saved Quiz…' : state.phase === 'loading' ? 'Loading saved summary…' : state.message
  if (!text) return null
  return <section className="study-status" aria-label="Study status">
    <p role="status">{text}</p>
    {state.phase === 'idle' && state.recovery && <button type="button" onClick={() => void study.retry()}>
      {state.recovery === 'validate' ? 'Check session' : 'Try again'}
    </button>}
  </section>
}
