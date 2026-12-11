import { useId } from 'react'
import type { AcceptedSummary, TextRun } from '../api/types'
import type { Explanation } from '../study/useStudySession'
import { DocumentInfo } from './Home'
function Runs({ content }: { content: TextRun[] }) {
  return content.map((run, index) => run.emphasis === 'strong' ? <strong key={index}>{run.text}</strong> :
    run.emphasis === 'emphasis' ? <em key={index}>{run.text}</em> : <span key={index}>{run.text}</span>)
}
export function Summary({ fileName, own = false, summary, onNewSession, onSource, onQuiz }: { fileName?: string; own?: boolean; summary: AcceptedSummary; onNewSession: () => void; onQuiz: () => void;
  onSource: (explanation: Explanation, trigger: HTMLButtonElement) => void }) {
  const prefix = useId()
  const explanations = summary.blocks.flatMap(block => block.type === 'prose' ? [block] : block.type === 'list' ? block.items : [])
  const ordinal = (explanation: Explanation) => explanations.indexOf(explanation) + 1
  const explanationId = (explanation: Explanation) => `${prefix}-explanation-${ordinal(explanation)}`
  const explanationText = (explanation: Explanation) => <span className="summary-explanation" id={explanationId(explanation)} lang={summary.language}><Runs content={explanation.content} /></span>
  const sourceControl = (explanation: Explanation) => <button className="source-link" type="button" lang="en" aria-haspopup="dialog"
    aria-label={`View source for explanation ${ordinal(explanation)}`} aria-describedby={explanationId(explanation)}
    onClick={event => onSource(explanation, event.currentTarget)}>View source</button>
  return <section className="summary-card" aria-labelledby="summary-title" lang={summary.language}>
    <header lang="en"><h1 id="summary-title" tabIndex={-1}>Summary</h1>
      <DocumentInfo fileName={fileName} own={own} language={summary.language} detail={summary.detail} />
      <button className="new-session" type="button" onClick={onNewSession}>New session</button>
      <p className="saved-notice">{own ? 'Generated from accepted PDF text · Inspect the original passages with View source.' : 'Saved demo material · No PDF extraction or live AI generation runs here.'}</p>
    </header>
    <div className="summary-reading">
      {summary.blocks.map((block, index) => block.type === 'heading'
        ? block.level === 2 ? <h2 key={index}><Runs content={block.content} /></h2> : <h3 key={index}><Runs content={block.content} /></h3>
        : block.type === 'prose' ? <p key={index}>{explanationText(block)}{sourceControl(block)}</p>
          : <ul key={index}>{block.items.map((item, itemIndex) => <li key={itemIndex}>{explanationText(item)}{sourceControl(item)}</li>)}</ul>)}
      <aside className="summary-notices" lang="en" aria-label="Study material notices">
        {summary.notices.map((notice, index) => <p key={index} lang={summary.language}>{notice.text}</p>)}
      </aside>
    </div>
    <button className="primary summary-to-quiz" type="button" lang="en" onClick={onQuiz}>Go to Quiz</button>
  </section>
}
