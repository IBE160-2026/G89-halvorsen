import { Fragment, useEffect, useRef } from 'react'
import type { SourceInspection } from '../study/useStudySession'

// Only the controller resolves membership and owns lifetime. This reader renders
// the ordered original segments verbatim, with no matching, offsets or fetches.
export function SourcePanel({ inspection, onClose }: { inspection: SourceInspection; onClose: (inspection: SourceInspection) => void }) {
  const dialog = useRef<HTMLDialogElement>(null)
  useEffect(() => {
    const element = dialog.current!
    const root = document.documentElement, body = document.body
    const overflow = root.style.overflow, padding = body.style.paddingRight
    const gutter = window.innerWidth - root.clientWidth
    // Lock only while inspecting and retain the existing page content width.
    // Global scrollbar gutters would shift the approved empty Home composition.
    root.style.overflow = 'hidden'
    body.style.paddingRight = `${parseFloat(getComputedStyle(body).paddingRight) + gutter}px`
    element.showModal()
    return () => { element.close(); root.style.overflow = overflow; body.style.paddingRight = padding }
  }, [])
  return <dialog ref={dialog} className="source-panel" aria-labelledby="source-title" aria-describedby="source-note" lang="en"
    onCancel={event => { event.preventDefault(); onClose(inspection) }}
    onKeyDown={event => {
      // The reader has one interactive control. Keep keyboard focus contained
      // even on engines that normally include browser chrome in modal tab order.
      if (event.key === 'Tab') { event.preventDefault(); dialog.current?.querySelector('button')?.focus() }
    }}>
    <div className="source-content"><div className="source-heading"><h2 id="source-title">Source excerpts</h2>
      <button type="button" autoFocus onClick={() => onClose(inspection)}>Close</button></div>
    <p className="source-note" id="source-note">Original passages for your review. A page and excerpt match locates text; it does not establish factual correctness or support. Read each passage in context.</p>
    <div className="source-reference-list">
      {inspection.sources.map((source, index) => <section className="source-reference" key={`${source.id}-${index}`} aria-labelledby={`source-passage-${index}`}>
        <h3 id={`source-passage-${index}`}>Passage {index + 1} of {inspection.sources.length}</h3>
        <p className="source-file"><bdi lang={source.originalLanguage}>{source.fileName}</bdi> · Physical page {source.physicalPage}</p>
        <p className="source-language">Original language: {source.originalLanguage === 'nb' ? 'Norwegian Bokmål' : source.originalLanguage === 'en' ? 'English' : 'Undetermined'}</p>
        <blockquote lang={source.originalLanguage}>{source.segments.map((segment, segmentIndex) => segment.highlighted
          ? <Fragment key={segmentIndex}><span className="source-boundary visually-hidden" lang="en">Highlighted excerpt begins.</span><mark className="source-original-segment">{segment.text}</mark><span className="source-boundary visually-hidden" lang="en">Highlighted excerpt ends.</span></Fragment>
          : <span className="source-original-segment" key={segmentIndex}>{segment.text}</span>)}</blockquote>
      </section>)}
    </div></div>
  </dialog>
}
