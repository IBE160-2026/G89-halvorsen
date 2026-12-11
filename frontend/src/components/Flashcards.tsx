import type { StudyController } from '../study/useStudySession'
import { DocumentInfo } from './Home'

export function Flashcards({ study, onNewSession }: { study: StudyController; onNewSession: () => void }) {
  const { state } = study, active = state.active!, cards = active.flashcards, practice = active.cards
  const card = cards && practice ? cards.cards[practice.position] : null
  const action = (kind: 'reveal' | 'previous' | 'next' | 'finish' | 'restart' | 'last') => {
    if (cards && practice) study.cardAction(cards, practice.display, kind)
  }
  return <section className="flashcards-page" aria-labelledby="flashcards-title">
    <header><h1 id="flashcards-title" tabIndex={-1}>Flashcards</h1>
      <DocumentInfo fileName={active.fileName} own={active.own} language={active.language} detail={active.detail} />
      <button className="new-session" type="button" onClick={onNewSession}>New session</button>
      <p className="saved-notice">{active.own ? 'Generated from accepted PDF text · Inspect original passages with View source.' : 'Saved demo material · No PDF extraction or live AI generation runs here.'}</p></header>
    {!cards || !practice || !card ? <section className="flashcard-face">
      <h2>Practise recall</h2>{active.own && !active.documentId && <p role="status">Your PDF is still being prepared. Flashcards can be requested after its text is accepted.</p>}<p>Think of your answer before revealing the back. {active.own ? 'Request cards from the same accepted PDF text.' : 'Request the reviewed saved cards for your study language.'}</p>
      <button className="primary" type="button" disabled={(active.own && !active.documentId) || state.cardLoading || !!state.cardMessage || state.uncertain} onClick={() => void study.requestCards()}>{active.own ? 'Generate Flashcards' : 'Load saved Flashcards'}</button>
    </section> : practice.ended ? <section className="flashcard-face" aria-label="Cards completed">
      <h2 id="card-end" tabIndex={-1}>Set complete</h2><p role="status">You reached the end of {cards.actualCount} cards.</p>
      <div className="card-navigation"><button className="primary" type="button" onClick={() => action('restart')}>Restart the same cards</button>
        <button type="button" onClick={() => action('last')}>Back to last card</button></div>
    </section> : <>
      <p className="card-progress" role="status">Card {practice.position + 1} of {cards.actualCount} · {practice.revealed ? 'Back' : 'Front'}</p>
      <section className="flashcard-face" aria-label={practice.revealed ? 'Card back' : 'Card front'}>
        <h2 id="card-prompt" tabIndex={-1} lang={cards.language}>{card.front}</h2>
        {practice.revealed ? <><p id="card-answer" tabIndex={-1} aria-label="Card answer" className="card-answer" lang={cards.language}>{card.answer.text}</p>
          <button className="source-link" type="button" aria-haspopup="dialog" onClick={event => study.openCardSource(cards, practice.display, card, event.currentTarget)}>View source</button></>
          : <button className="primary" type="button" onClick={() => action('reveal')}>Reveal answer</button>}
      </section>
      <div className="card-navigation"><button type="button" disabled={practice.position === 0} onClick={() => action('previous')}>Previous card</button>
        {practice.position < cards.actualCount - 1 ? <button type="button" onClick={() => action('next')}>Next card</button>
          : <button className="primary" type="button" onClick={() => action('finish')}>Finish cards</button>}</div>
    </>}
    {cards && <aside className="card-notices" aria-label="Saved Flashcards notices">{cards.notices.map((notice, index) => <p key={index}>{notice.text}</p>)}</aside>}
  </section>
}
