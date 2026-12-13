import type { StudyController } from '../study/useStudySession'
import { demoDocument, detailLabel, languageLabel } from '../study/demoDocument'
export function DocumentInfo({ language, detail, fileName, own = false }: { fileName?: string; own?: boolean; language: 'nb' | 'en'; detail: 'brief' | 'detailed' }) {
  return <dl className="document-info"><div><dt>{own ? 'PDF' : 'Demo PDF'}</dt><dd>{fileName ?? demoDocument.fileName}</dd></div>
    <div><dt>Study language</dt><dd>{languageLabel[language]}</dd></div>
    <div><dt>Summary detail</dt><dd>{detailLabel[detail]}</dd></div></dl>
}
export function Home({ study, onNewSession }: { study: StudyController; onNewSession: () => void }) {
  const { state } = study
  const active = state.active
  const own = state.startup === 'own-pdf'
  const loading = state.phase !== 'idle'
  return <>
    <div className="welcome-intro">
      <svg className="upload-cloud" aria-hidden="true" viewBox="0 0 64 64" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"><path d="M19 47H15a11 11 0 0 1-1-22 18 18 0 0 1 35-3 13 13 0 0 1 0 25h-4M32 53V29m-9 9 9-9 9 9" /></svg>
      <h2 id="home-title" tabIndex={-1}>{active ? 'Your study session' : own ? 'Start with your PDF' : 'Choose your saved summary'}</h2>
      <p>{own ? 'Choose one permitted PDF, up to 10 MiB. Its accepted text is sent to the configured external AI service when you request study material.' : 'Saved playback of the approved demo PDF. No API key or paid account is needed.'}</p>
    </div>
    {active ? <>
      <DocumentInfo fileName={active.fileName} own={active.own} language={active.language} detail={active.detail} />
      <p>These settings are fixed for this temporary session. Start a new session to change them.</p>
      {own && !active.summary && !active.quiz && !active.flashcards && !loading && <p>No study material is available to continue yet. Follow the message below to recover, or use New session to choose another PDF.</p>}
      <div className="session-actions"><button className="primary" type="button" disabled={state.uncertain || (state.lastLearning !== 'flashcards' && !active.summary)} onClick={() => study.navigate(state.lastLearning)}>Continue studying</button>
        <button className="new-session" type="button" onClick={onNewSession}>New session</button></div>
    </> : <form onSubmit={event => { event.preventDefault(); void study.generate() }}>
      <div className="startup-fields">
        {own ? <>
          <label htmlFor="own-document">PDF</label>
          <input id="own-document" type="file" accept=".pdf,application/pdf" disabled={loading}
            onClick={event => { event.currentTarget.value = ''; study.beginFileSelection() }}
            onChange={event => { study.selectFile(event.currentTarget.files?.[0]); event.currentTarget.value = '' }} />
          {state.document && <p className="selected-file">Selected PDF: {state.document}</p>}
        </> : <><label htmlFor="demo-document">Demo PDF</label>
        <select id="demo-document" value={state.document} disabled={loading} onChange={event => study.update({ document: event.target.value })}>
          <option value="">Choose the approved demo PDF</option><option value={demoDocument.id}>{demoDocument.fileName}</option>
        </select>
        <button className="own-file" type="button" disabled={loading} onClick={study.ownFile}>Use my own PDF</button></>}
        <label htmlFor="study-language">Study language</label>
        <select id="study-language" value={state.language} disabled={loading} onChange={event => study.update({ language: event.target.value as typeof state.language })}>
          <option value="">Choose a language</option><option value="nb">Norwegian Bokmål</option><option value="en">English</option>
        </select>
        <label htmlFor="summary-detail">Summary detail</label>
        <select id="summary-detail" value={state.detail} disabled={loading} onChange={event => study.update({ detail: event.target.value as typeof state.detail })}>
          <option value="">Choose a detail level</option><option value="brief">Brief</option><option value="detailed">Detailed</option>
        </select>
        <label className="acknowledgement"><input type="checkbox" disabled={!state.document || loading} checked={state.acknowledged} onChange={event => study.update({ acknowledged: event.target.checked })} />
          <span>I have permission to use this selected document and understand the sharing and temporary-session restrictions below.</span></label>
        <button className="primary" type="submit" disabled={loading || !['saved', 'own-pdf'].includes(state.startup) || !state.document || !state.language || !state.detail || !state.acknowledged}>Generate Summary</button>
        {loading && <button className="new-session" type="button" onClick={onNewSession}>New session</button>}
      </div>
    </form>}
    <div className="local-note">
      <h3>Temporary, local study space</h3>
      <p>Your choices and study material stay in this tab’s memory. Reloading or closing it restores nothing. A quiet reading session sends a text-free local heartbeat every 60 seconds; the local service expires sessions after 30 minutes without accepted contact.</p>
      <p>{own ? 'Requested study material is generated from accepted PDF text through the separately configured service.' : 'This demo loads pre-saved material without external processing. Own PDFs and fresh generation require separately configured live operation.'} Live use sends extracted text to an external AI service. Do not use sensitive, confidential or non-permitted material.</p>
      <p id="coming-soon">Flashcards are available during your session. Quiz opens after your Summary is accepted. Open a Summary explanation’s source to inspect its original passages.</p>
    </div>
  </>
}
