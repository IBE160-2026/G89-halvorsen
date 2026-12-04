import type { AcceptedSummary, TextRun } from '../api/types'
import { DocumentInfo } from './Home'
function Runs({ content }: { content: TextRun[] }) {
  return content.map((run, index) => run.emphasis === 'strong' ? <strong key={index}>{run.text}</strong> :
    run.emphasis === 'emphasis' ? <em key={index}>{run.text}</em> : <span key={index}>{run.text}</span>)
}
export function Summary({ summary, onNewSession }: { summary: AcceptedSummary; onNewSession: () => void }) {
  return <section className="summary-card" aria-labelledby="summary-title" lang={summary.language}>
    <header lang="en"><h1 id="summary-title" tabIndex={-1}>Summary</h1>
      <DocumentInfo language={summary.language} detail={summary.detail} />
      <button className="new-session" type="button" onClick={onNewSession}>New session</button>
      <p className="saved-notice">Saved demo material · No PDF extraction or live AI generation runs here.</p>
    </header>
    <div className="summary-reading">
      {summary.blocks.map((block, index) => block.type === 'heading'
        ? block.level === 2 ? <h2 key={index}><Runs content={block.content} /></h2> : <h3 key={index}><Runs content={block.content} /></h3>
        : block.type === 'prose' ? <p key={index}><Runs content={block.content} /></p>
          : <ul key={index}>{block.items.map((item, itemIndex) => <li key={itemIndex}><Runs content={item.content} /></li>)}</ul>)}
      <aside className="summary-notices" lang="en" aria-label="Saved material notices">
        {summary.notices.map((notice, index) => <p key={index} lang={summary.language}>{notice.text}</p>)}
      </aside>
    </div>
  </section>
}
