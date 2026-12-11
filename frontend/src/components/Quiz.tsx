import { useEffect, useRef } from 'react'
import type { StudyController } from '../study/useStudySession'
import { DocumentInfo } from './Home'

export function Quiz({ study, onNewSession }: { study: StudyController; onNewSession: () => void }) {
  const { state } = study, active = state.active!
  const quiz = active.quiz, practice = active.practice
  const question = quiz && practice ? quiz.questions[practice.position] : null
  const locked = practice ? practice.locked[practice.position] : null
  const result = practice?.result
  const reviewing = practice?.mode === 'review'
  const feedback = useRef<HTMLElement>(null)
  const focusFeedback = useRef(false)
  useEffect(() => {
    if (locked !== null && focusFeedback.current) {
      focusFeedback.current = false
      feedback.current?.focus()
    }
  }, [locked])
  const action = (kind: 'select' | 'confirm' | 'previous' | 'next' | 'complete', option?: number) => {
    if (quiz && practice && question) {
      if (kind === 'confirm' && locked === null && practice.drafts[practice.position] !== null) focusFeedback.current = true
      study.practiceAction(quiz, practice.id, question, kind, option)
    }
  }
  const navigation = quiz && practice && question && <div className={`quiz-navigation${reviewing ? '' : ` quiz-question-navigation${practice.position === 0 ? ' quiz-first-question' : ''}`}`}>
        {practice.position > 0 && <button className="quiz-previous" type="button" onClick={() => reviewing
          ? study.resultAction(quiz, practice.id, result!, 'review', practice.position - 1) : action('previous')}>Previous question</button>}
        {locked === null && <button className="primary quiz-confirm-button" type="button" disabled={practice.drafts[practice.position] === null} onClick={() => action('confirm')}>Confirm answer</button>}
        {practice.position < quiz.actualCount - 1 && <button className="quiz-next" type="button" disabled={locked === null} onClick={() => reviewing
          ? study.resultAction(quiz, practice.id, result!, 'review', practice.position + 1) : action('next')}>Next question</button>}
        {!reviewing && practice.position === quiz.actualCount - 1 && locked !== null &&
          <button className="primary quiz-result-button" type="button" onClick={() => action('complete')}>See results</button>}
        {reviewing && <button className="quiz-back-results" type="button" onClick={() => study.resultAction(quiz, practice.id, result!, 'results')}>Back to results</button>}
      </div>
  return <section className="quiz-card" aria-labelledby="quiz-title">
    <header><h1 id="quiz-title" tabIndex={-1}>Quiz</h1>
      <DocumentInfo fileName={active.fileName} own={active.own} language={active.language} detail={active.detail} />
      <button className="new-session" type="button" onClick={onNewSession}>New session</button>
      <p className="saved-notice">{active.own ? 'Generated from accepted PDF text · Inspect original passages with View source.' : 'Saved demo material · No PDF extraction or live AI generation runs here.'}</p></header>
    {!quiz || !practice || !question ? <div className="quiz-request">
      <h2>Check your understanding</h2><p>{active.own ? 'Request questions from the same accepted PDF text.' : 'Request the reviewed saved questions for your study language.'}</p>
      <button className="primary" type="button" disabled={state.phase === 'loading-quiz' || state.uncertain ||
        (state.retryFunction === 'quiz' && !!state.message)} onClick={() => void study.requestQuiz()}>{active.own ? 'Generate Quiz' : 'Load saved Quiz'}</button>
    </div> : practice.mode === 'results' && result ? <section className="quiz-results" aria-labelledby="quiz-result-title">
      <h2 id="quiz-result-title" tabIndex={-1} aria-describedby="quiz-score">Quiz results</h2>
      <p id="quiz-score" className="quiz-score" role="status">{result.correct}/{result.total} correct · {Math.round(100 * result.correct / result.total)}%</p>
      <p>Percentage rounded to the nearest whole percent.</p>
      <h3>Questions answered incorrectly</h3>
      {result.wrong.length ? <ul className="quiz-wrong-list">{result.wrong.map(index => <li key={quiz.questions[index].id}>
        <button type="button" onClick={() => study.resultAction(quiz, practice.id, result, 'review', index)}>
          <span>Review question {index + 1}: </span><span lang={quiz.language}>{quiz.questions[index].question}</span>
        </button></li>)}</ul> : <p>All answers are correct. There are no incorrectly answered questions.</p>}
      <div className="quiz-navigation">
        <button className="primary" type="button" onClick={() => study.resultAction(quiz, practice.id, result, 'review')}>Review all answers</button>
        <button type="button" onClick={() => study.resultAction(quiz, practice.id, result, 'restart')}>Restart same Quiz</button>
      </div>
    </section> : <>
      {reviewing && <p className="quiz-review-label">Answer review · {result!.correct}/{result!.total} correct · {Math.round(100 * result!.correct / result!.total)}%</p>}
      <p className="quiz-progress">Question {practice.position + 1} of {quiz.actualCount}</p>
      <fieldset className="quiz-options" disabled={locked !== null} lang={quiz.language}>
        <legend><h2 id="quiz-question" tabIndex={-1}>{question.question}</h2></legend>
        {question.options.map((option, index) => <label className={`quiz-option ${practice.drafts[practice.position] === index ? 'selected' : ''}`} key={index}>
          <input type="radio" name={`answer-${practice.id}-${question.id}`} value={index}
            checked={practice.drafts[practice.position] === index} onChange={() => action('select', index)} />
          <span>{option}</span></label>)}
      </fieldset>
      {locked === null && <div className="quiz-confirm"><p>Choose one answer, then confirm to see feedback.</p></div>}
      {locked === null && navigation}
      {locked !== null &&
        <section ref={feedback} tabIndex={-1} className="quiz-feedback" aria-label="Answer feedback" role="status">
          <h2>{locked === question.correctOptionIndex ? 'Correct' : 'Incorrect'}</h2>
          {reviewing && <p>Your answer: <span lang={quiz.language}>{question.options[locked!]}</span></p>}
          {(reviewing || locked !== question.correctOptionIndex) && <><p>Correct answer: <span lang={quiz.language}>{question.options[question.correctOptionIndex]}</span></p>
            <p lang={quiz.language}>{question.explanation}</p></>}
          <button className="source-link" type="button" aria-haspopup="dialog" onClick={event => study.openQuizSource(quiz, practice.id, question, event.currentTarget)}>View source</button>
        </section>}
      {locked !== null && navigation}
    </>}
    {quiz && <aside className="quiz-notices" aria-label="Saved Quiz notices">{quiz.notices.map((notice, index) => <p key={index}>{notice.text}</p>)}</aside>}
  </section>
}
