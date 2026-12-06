import { useEffect, useRef } from 'react'
import type { StudyController } from '../study/useStudySession'
import { DocumentInfo } from './Home'

export function Quiz({ study, onNewSession }: { study: StudyController; onNewSession: () => void }) {
  const { state } = study, active = state.active!
  const quiz = active.quiz, practice = active.practice
  const question = quiz && practice ? quiz.questions[practice.position] : null
  const locked = practice ? practice.locked[practice.position] : null
  const feedback = useRef<HTMLElement>(null)
  const focusFeedback = useRef(false)
  useEffect(() => {
    if (locked !== null && focusFeedback.current) {
      focusFeedback.current = false
      feedback.current?.focus()
    }
  }, [locked])
  const action = (kind: 'select' | 'confirm' | 'previous' | 'next', option?: number) => {
    if (quiz && practice && question) {
      if (kind === 'confirm' && locked === null && practice.drafts[practice.position] !== null) focusFeedback.current = true
      study.practiceAction(quiz, practice.id, question, kind, option)
    }
  }
  return <section className="quiz-card" aria-labelledby="quiz-title">
    <header><h1 id="quiz-title" tabIndex={-1}>Quiz</h1>
      <DocumentInfo language={active.language} detail={active.detail} />
      <button className="new-session" type="button" onClick={onNewSession}>New session</button>
      <p className="saved-notice">Saved demo material · No PDF extraction or live AI generation runs here.</p></header>
    {!quiz || !practice || !question ? <div className="quiz-request">
      <h2>Check your understanding</h2><p>Request the reviewed saved questions for your study language.</p>
      <button className="primary" type="button" disabled={state.phase === 'loading-quiz' || state.uncertain ||
        (state.retryFunction === 'quiz' && !!state.message)} onClick={() => void study.requestQuiz()}>Load saved Quiz</button>
    </div> : <>
      <p className="quiz-progress">Question {practice.position + 1} of {quiz.actualCount}</p>
      <fieldset className="quiz-options" disabled={locked !== null} lang={quiz.language}>
        <legend><h2>{question.question}</h2></legend>
        {question.options.map((option, index) => <label className={`quiz-option ${practice.drafts[practice.position] === index ? 'selected' : ''}`} key={index}>
          <input type="radio" name={`answer-${practice.id}-${question.id}`} value={index}
            checked={practice.drafts[practice.position] === index} onChange={() => action('select', index)} />
          <span>{option}</span></label>)}
      </fieldset>
      {locked === null ? <div className="quiz-confirm"><p>Choose one answer, then confirm to see feedback.</p>
        <button className="primary" type="button" disabled={practice.drafts[practice.position] === null} onClick={() => action('confirm')}>Confirm answer</button></div> :
        <section ref={feedback} tabIndex={-1} className="quiz-feedback" aria-label="Answer feedback" role="status">
          <h2>{locked === question.correctOptionIndex ? 'Correct' : 'Incorrect'}</h2>
          {locked !== question.correctOptionIndex && <><p>Correct answer: <span lang={quiz.language}>{question.options[question.correctOptionIndex]}</span></p>
            <p lang={quiz.language}>{question.explanation}</p></>}
          <button className="source-link" type="button" aria-haspopup="dialog" onClick={event => study.openQuizSource(quiz, practice.id, question, event.currentTarget)}>View source</button>
        </section>}
      <div className="quiz-navigation">
        {practice.position > 0 && <button type="button" onClick={() => action('previous')}>Previous question</button>}
        {practice.position < quiz.actualCount - 1 && <button type="button" disabled={locked === null} onClick={() => action('next')}>Next question</button>}
      </div>
      <aside className="quiz-notices" aria-label="Saved Quiz notices">{quiz.notices.map((notice, index) => <p key={index}>{notice.text}</p>)}</aside>
    </>}
  </section>
}
