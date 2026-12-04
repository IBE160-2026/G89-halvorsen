import { useEffect, useRef, useState } from 'react'
import { createStudySession, endStudySession, heartbeatStudySession, readStudySession, startSavedSummary } from '../api/client'
import type { AcceptedListItem, AcceptedProse, AcceptedSource, AcceptedSummary, CreateSessionRequest, Lease, SessionFailure, SessionView } from '../api/types'
import { demoDocument } from './demoDocument'

type Stamp = { wall: number; mono: number }
type Contact = Stamp & { remaining: number }
type Active = { handle: string; instance: string; language: 'nb' | 'en'; detail: 'brief' | 'detailed';
  contact: Contact; attempt: string | null; summary: AcceptedSummary | null }
export type Explanation = AcceptedProse | AcceptedListItem
export type SourceInspection = { epoch: number; handle: string; instance: string; attempt: string | null;
  summary: AcceptedSummary; explanation: Explanation; sources: AcceptedSource[]; trigger: HTMLElement; scroll: number }
const containsExplanation = (summary: AcceptedSummary, explanation: Explanation) => summary.blocks.some(block =>
  block.type === 'prose' ? block === explanation : block.type === 'list' && block.items.some(item => item === explanation))
const sourceUnavailableMessage = 'The saved source material is unavailable. Check the local demo installation before trying again.'
type Recovery = 'retry' | 'validate' | null
export type StudyState = { document: string; language: '' | 'nb' | 'en'; detail: '' | 'brief' | 'detailed';
  acknowledged: boolean; active: Active | null; phase: 'idle' | 'loading' | 'validating';
  view: 'home' | 'summary'; uncertain: boolean; message: string; recovery: Recovery; source: SourceInspection | null }
const initial = (): StudyState => ({ document: '', language: '', detail: '', acknowledged: false,
  active: null, phase: 'idle', view: 'home', uncertain: false, message: '', recovery: null, source: null })
const stamp = (): Stamp => ({ wall: Date.now(), mono: performance.now() })
const elapsed = (at: Stamp) => Math.max(0, Date.now() - at.wall, performance.now() - at.mono)
const alive = (active: Active) => elapsed(active.contact) < active.contact.remaining
const leaseAt = (lease: Lease, sent: Stamp): Contact => ({ ...sent, remaining: lease.remainingMs })
const failureMessage = (failure: SessionFailure) => failure.code === 'capacity'
  ? 'Both local study spaces are occupied. End another session or wait for it to expire, then try again.'
  : failure.code === 'saved-unavailable' || failure.code === 'invalid-request'
    ? 'The saved demo material is unavailable. Check the local demo installation before starting again.'
    : 'This temporary session is no longer available. Choose your settings to start again.'

// A single per-tab memory authority. No mount effect admits work, and every async
// continuation checks its generation plus the server handle/document/attempt.
export function useStudySession() {
  const [state, setState] = useState<StudyState>(initial)
  const current = useRef(state)
  const generation = useRef(0)
  const busy = useRef(false)
  const mounted = useRef(true)
  const pending = useRef(new Set<AbortController>())
  const reading = useRef(0)
  const initialSummaryIntent = useRef(false)
  const focusIntent = useRef(0)
  const hidden = useRef(false)
  const lastTick = useRef(stamp())
  const emit = (next: StudyState) => { current.current = next; if (mounted.current) setState(next) }
  const patch = (next: Partial<StudyState>) => emit({ ...current.current, ...next })
  const same = (epoch: number, active?: Active) => mounted.current && generation.current === epoch &&
    (!active || (current.current.active?.handle === active.handle && current.current.active.instance === active.instance))
  const dispose = (handle: string) => { void endStudySession(handle, AbortSignal.timeout(10000)).catch(() => {}) }
  const clear = (message = '') => {
    const old = current.current.active
    generation.current += 1
    busy.current = false
    for (const controller of pending.current) controller.abort()
    pending.current.clear()
    reading.current = 0
    initialSummaryIntent.current = false
    focusIntent.current += 1
    emit({ ...initial(), message })
    focusView('home')
    if (old) dispose(old.handle)
  }
  const uncertain = () => {
    if (current.current.view === 'summary' && !current.current.uncertain) reading.current = window.scrollY
    const hadSource = !!current.current.source
    patch({ source: null, uncertain: true, phase: 'idle',
      message: 'Your session needs a local connection check before you can continue.', recovery: 'validate' })
    if (hadSource) focusView('home')
  }
  const contact = (active: Active, lease: Lease, sent: Stamp): Active => {
    const latest = current.current.active!
    return { ...latest, contact: sent.mono >= latest.contact.mono ? leaseAt(lease, sent) : latest.contact,
      handle: active.handle }
  }
  async function request<T>(call: (signal: AbortSignal) => Promise<T>): Promise<T> {
    const controller = new AbortController()
    pending.current.add(controller)
    const timeout = window.setTimeout(() => controller.abort(), 10000)
    try { return await call(controller.signal) }
    finally { clearTimeout(timeout); pending.current.delete(controller) }
  }
  function matches(view: SessionView, active: Active): boolean {
    return view.documentId === demoDocument.id && view.documentInstanceId === active.instance &&
      view.language === active.language && view.detail === active.detail && view.acknowledged
  }
  function accepted(view: SessionView, attempt: string): AcceptedSummary | null {
    const summary = view.summary
    if (view.attempt?.id !== attempt || view.attempt.status !== 'accepted' || !summary ||
      summary.documentId !== demoDocument.id || summary.language !== view.language || summary.detail !== view.detail) return null
    // The backend validates source locations/factual publication. This boundary
    // also rejects broken identity/reference bundles rather than rendering fragments.
    const ids = new Set(summary.sources.map(source => source.id))
    if (ids.size !== summary.sources.length || summary.sources.some(source =>
      !source.fileName.trim() || !source.segments.some(segment => segment.highlighted && segment.text.trim())) ||
      summary.blocks.some(block => block.type === 'prose' ? block.sourceIds.some(id => !ids.has(id)) :
        block.type === 'list' && block.items.some(item => item.sourceIds.some(id => !ids.has(id))))) return null
    return summary
  }
  async function load(epoch: number, active: Active) {
    if (!same(epoch, active)) return
    if (!alive(current.current.active!) || current.current.uncertain) { uncertain(); return }
    const sent = stamp()
    const started = await request(signal => startSavedSummary(active.handle, signal))
    if (!same(epoch, active)) return
    // Track the admitted attempt even if wake/disconnect uncertainty now withholds
    // its material. A later read may validate only this returned identity.
    if (started.status === 'loading') {
      active = { ...current.current.active!, attempt: started.attemptId }
      patch({ active })
    }
    if (!alive(current.current.active!) || current.current.uncertain) { uncertain(); return }
    if (started.status === 'rejected') {
      if (started.code === 'unavailable') clear(failureMessage(started))
      else patch({ phase: 'idle', message: failureMessage(started), recovery: started.code === 'capacity' ? 'retry' : null })
      return
    }
    active = { ...contact(active, started.lease, sent), attempt: started.attemptId }
    if (!alive(active)) { uncertain(); return }
    patch({ active })
    // Bounded, serialized reads; no automatic new attempt or fallback. Network or
    // malformed replies stop immediately and expose only manual recovery.
    for (let count = 0; count < 20; count += 1) {
      if (!same(epoch, active) || current.current.active?.attempt !== started.attemptId) return
      if (!alive(current.current.active) || current.current.uncertain) { uncertain(); return }
      if (count) await new Promise(resolve => window.setTimeout(resolve, 250))
      if (!same(epoch, active) || current.current.uncertain) return
      const readSent = stamp()
      const result = await request(signal => readStudySession(active.handle, signal))
      if (!same(epoch, active) || current.current.active?.attempt !== started.attemptId) return
      if (!alive(current.current.active) || current.current.uncertain) { uncertain(); return }
      if (result.status === 'rejected') { clear(failureMessage(result)); return }
      if (!matches(result.session, active) || result.session.attempt?.id !== started.attemptId) {
        throw new Error('Unmatched study response')
      }
      active = contact(active, result.session.lease, readSent)
      if (!alive(active)) { uncertain(); return }
      if (result.session.attempt.status === 'rejected') {
        patch({ active, phase: 'idle', message: 'The saved summary could not be verified. Check the local demo installation before trying again.', recovery: null })
        return
      }
      if (result.session.attempt.status === 'accepted') {
        const summary = accepted(result.session, started.attemptId)
        if (!summary) throw new Error('Unmatched study response')
        const openSummary = !active.summary && initialSummaryIntent.current
        initialSummaryIntent.current = false
        patch({ source: null, active: { ...active, summary }, phase: 'idle', message: '', recovery: null,
          ...(openSummary ? { view: 'summary' as const } : {}) })
        if (openSummary) focusView('summary', 0)
        return
      }
      patch({ active })
    }
    patch({ phase: 'idle', message: 'The saved summary is taking longer than expected. Try again when the local app is ready.', recovery: 'retry' })
  }
  async function generate() {
    const s = current.current
    if (busy.current || s.active || s.document !== demoDocument.id || !s.language || !s.detail || !s.acknowledged) return
    busy.current = true
    const epoch = ++generation.current
    initialSummaryIntent.current = true
    const body: CreateSessionRequest = { documentId: demoDocument.id, language: s.language, detail: s.detail, acknowledged: true }
    patch({ phase: 'loading', message: '', recovery: null })
    const sent = stamp()
    // Do not abort admission on ending/unmount: a late opaque handle must be
    // explicitly disposed. The UI timeout invalidates this generation instead.
    const timeout = window.setTimeout(() => {
      if (same(epoch)) { generation.current += 1; busy.current = false
        patch({ phase: 'idle', message: 'The local app did not respond. Check the connection, then try again.', recovery: 'retry' }) }
    }, 10000)
    try {
      const created = await createStudySession(body)
      if (!same(epoch)) { if (created.status === 'created') dispose(created.sessionHandle); return }
      clearTimeout(timeout)
      if (created.status === 'rejected') {
        patch({ phase: 'idle', message: failureMessage(created), recovery: created.code === 'capacity' || created.code === 'unavailable' ? 'retry' : null })
        return
      }
      const view = created.session
      if (view.documentId !== body.documentId || view.language !== body.language || view.detail !== body.detail ||
        view.attempt !== null || view.summary !== null) { dispose(created.sessionHandle); throw new Error('Unmatched admission') }
      const active: Active = { handle: created.sessionHandle, instance: view.documentInstanceId,
        language: view.language, detail: view.detail, contact: leaseAt(view.lease, sent), attempt: null, summary: null }
      patch({ active })
      if (!alive(active)) { uncertain(); return }
      await load(epoch, active)
    } catch {
      if (same(epoch)) patch({ phase: 'idle', message: 'The local study request failed. Check the connection, then try again.', recovery: 'retry' })
    } finally { clearTimeout(timeout); if (same(epoch)) busy.current = false }
  }
  async function validate() {
    const active = current.current.active
    if (!active || busy.current) return
    busy.current = true
    const epoch = generation.current
    patch({ source: null, uncertain: true, phase: 'validating', message: 'Checking your temporary session…', recovery: null })
    const sent = stamp()
    try {
      const result = await request(signal => readStudySession(active.handle, signal))
      if (!same(epoch, active)) return
      if (result.status === 'rejected') { clear(failureMessage(result)); return }
      if (!matches(result.session, active)) throw new Error('Unmatched session')
      let renewed = contact(active, result.session.lease, sent)
      if (!alive(renewed)) { uncertain(); return }
      const attempt = result.session.attempt
      // Revalidation can confirm retained material, but never accept a different
      // attempt or choose a variant on behalf of the user.
      if ((attempt?.id ?? null) !== active.attempt) throw new Error('Unmatched attempt')
      if (attempt?.status === 'accepted') {
        const summary = accepted(result.session, attempt.id)
        if (!summary) throw new Error('Unmatched summary')
        // Equivalent control reads retain the accepted object identity; a changed
        // result never inherits an old source pointer, even when IDs repeat.
        renewed = { ...renewed, summary: active.summary && JSON.stringify(active.summary) === JSON.stringify(summary) ? active.summary : summary }
      }
      const openSummary = !!renewed.summary && !active.summary && initialSummaryIntent.current
      if (renewed.summary) initialSummaryIntent.current = false
      patch({ active: renewed, uncertain: false, phase: 'idle', message: '', recovery: null,
        ...(openSummary ? { view: 'summary' as const } : {}) })
      if (renewed.summary && current.current.view === 'summary') focusView('summary', openSummary ? 0 : reading.current)
      if (!renewed.summary) patch({ message: 'Your session is available. Try loading the saved summary again.', recovery: 'retry' })
    } catch { if (same(epoch, active)) uncertain() }
    finally { if (same(epoch, active)) busy.current = false }
  }
  async function retry() {
    if (current.current.uncertain) { await validate(); return }
    const active = current.current.active
    if (!active) { await generate(); return }
    if (busy.current) return
    if (!alive(active)) { uncertain(); await validate(); return }
    busy.current = true
    const epoch = generation.current
    patch({ source: null, phase: 'loading', message: '', recovery: null })
    try { await load(epoch, active) }
    catch { if (same(epoch, active)) patch({ phase: 'idle', message: 'The local study request failed. Check the connection, then try again.', recovery: 'retry' }) }
    finally { if (same(epoch, active)) busy.current = false }
  }
  const visibleView = () => current.current.view === 'summary' && !!current.current.active?.summary && !current.current.uncertain ? 'summary' : 'home'
  function focusView(view: 'home' | 'summary', scroll = 0) {
    const epoch = generation.current
    const intent = ++focusIntent.current
    requestAnimationFrame(() => {
      if (!same(epoch) || focusIntent.current !== intent || visibleView() !== view ||
        (view === 'summary' && (current.current.uncertain || !current.current.active?.summary || !alive(current.current.active)))) return
      document.getElementById(view === 'home' ? 'home-title' : 'summary-title')?.focus({ preventScroll: true })
      window.scrollTo(0, scroll)
    })
  }
  function navigate(view: 'home' | 'summary') {
    initialSummaryIntent.current = false
    if (view === 'summary' && (!current.current.active?.summary || current.current.uncertain || !alive(current.current.active))) {
      if (current.current.active) { uncertain(); void validate() }
      return
    }
    if (current.current.view === 'summary' && !current.current.uncertain) reading.current = window.scrollY
    patch({ view, source: null })
    focusView(view, view === 'summary' ? reading.current : 0)
  }
  function ownsSource(source: SourceInspection) {
    const active = current.current.active
    return same(source.epoch) && !!active && active.handle === source.handle && active.instance === source.instance &&
      active.attempt === source.attempt && active.summary === source.summary && source.summary.documentId === demoDocument.id &&
      containsExplanation(source.summary, source.explanation) && !current.current.uncertain &&
      current.current.view === 'summary' && alive(active)
  }
  function openSource(summary: AcceptedSummary, explanation: Explanation, trigger: HTMLElement) {
    const s = current.current, active = s.active
    // Summary IDs and source IDs may repeat across sessions. The actual accepted
    // object plus explanation membership is required before resolving any source.
    if (!active || active.summary !== summary || s.view !== 'summary') return
    if (s.uncertain || !alive(active)) { uncertain(); void validate(); return }
    if (!containsExplanation(summary, explanation)) return
    const sources = explanation.sourceIds.map(id => summary.sources.find(source => source.id === id))
    if (!sources.length || sources.some(source => !source)) {
      patch({ source: null, message: sourceUnavailableMessage, recovery: null })
      return
    }
    focusIntent.current += 1
    patch({ ...(s.message === sourceUnavailableMessage ? { message: '' } : {}), source: { epoch: generation.current, handle: active.handle, instance: active.instance, attempt: active.attempt,
      summary, explanation, sources: sources as AcceptedSource[], trigger, scroll: window.scrollY } })
  }
  function closeSource(source: SourceInspection) {
    // A delayed close from an obsolete panel cannot mutate a newer inspection.
    if (current.current.source !== source) return
    if (!ownsSource(source)) {
      // A current panel can outlive its lease while JS is suspended, before the
      // wake/timer handlers run. Its Close/Escape must withhold it immediately.
      if (current.current.active && (!alive(current.current.active) || current.current.uncertain)) {
        uncertain(); void validate()
      } else { patch({ source: null }); focusView(visibleView()) }
      return
    }
    patch({ source: null })
    const intent = ++focusIntent.current
    requestAnimationFrame(() => {
      if (!ownsSource(source) || focusIntent.current !== intent || current.current.source) return
      if (source.trigger.isConnected && source.trigger.getClientRects().length) source.trigger.focus({ preventScroll: true })
      window.scrollTo(0, source.scroll)
    })
  }
  useEffect(() => {
    const active = state.active
    if (!active) return
    const timeout = window.setTimeout(() => {
      if (current.current.active?.contact !== active.contact) return
      uncertain()
      if (!busy.current && document.visibilityState === 'visible') void validate()
    }, Math.max(0, active.contact.remaining - elapsed(active.contact)))
    return () => clearTimeout(timeout)
  }, [state.active])
  useEffect(() => {
    mounted.current = true
    const controllers = pending.current
    const wake = () => {
      const wasHidden = hidden.current
      hidden.current = document.visibilityState === 'hidden'
      if (hidden.current) return
      if (current.current.active && (wasHidden || !alive(current.current.active) || elapsed(lastTick.current) > 75000)) {
        uncertain()
        if (!busy.current) void validate()
      }
    }
    const offline = () => { if (current.current.active) uncertain() }
    const tick = window.setInterval(() => {
      const gap = elapsed(lastTick.current)
      lastTick.current = stamp()
      const active = current.current.active
      if (!active) return
      if (!alive(active) || gap > 75000 || hidden.current) { uncertain(); if (!busy.current && document.visibilityState === 'visible') void validate(); return }
      if (current.current.uncertain || busy.current) return
      const epoch = generation.current
      const sent = stamp()
      busy.current = true
      void request(signal => heartbeatStudySession(active.handle, signal)).then(result => {
        if (!same(epoch, active)) return
        if (current.current.uncertain || !alive(current.current.active!)) { uncertain(); return }
        if (result.status === 'rejected') clear(failureMessage(result))
        else { const renewed = contact(active, result.lease, sent)
          if (alive(renewed)) patch({ active: renewed }); else uncertain() }
      }).catch(() => { if (same(epoch, active)) uncertain() }).finally(() => { if (same(epoch, active)) busy.current = false })
    }, 60000)
    document.addEventListener('visibilitychange', wake)
    window.addEventListener('focus', wake)
    window.addEventListener('pageshow', wake)
    window.addEventListener('online', wake)
    window.addEventListener('offline', offline)
    return () => {
      mounted.current = false
      generation.current += 1
      busy.current = false
      clearInterval(tick)
      document.removeEventListener('visibilitychange', wake)
      window.removeEventListener('focus', wake)
      window.removeEventListener('pageshow', wake)
      window.removeEventListener('online', wake)
      window.removeEventListener('offline', offline)
      for (const controller of controllers) controller.abort()
      if (current.current.active) dispose(current.current.active.handle)
    }
    // Lifetime listeners use the single current ref, never a captured snapshot.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])
  return { state, generate, retry, validate, navigate, openSource, closeSource,
    update: (choices: Partial<Pick<StudyState, 'document' | 'language' | 'detail' | 'acknowledged'>>) => {
      if (current.current.active || busy.current) return
      patch({ ...choices, ...('document' in choices ? { acknowledged: false } : {}), message: '', recovery: null })
    },
    ownFile: () => { if (!current.current.active && !busy.current) patch({ document: '', acknowledged: false,
      message: 'Own PDFs are unavailable in this saved demo. Separately configured live operation is required. No file was opened or read.', recovery: null }) },
    restoreFocus: (target?: HTMLElement | null) => {
      const epoch = generation.current
      const intent = ++focusIntent.current
      requestAnimationFrame(() => {
        if (!same(epoch) || focusIntent.current !== intent) return
        if (target?.isConnected && target.getClientRects().length && !target.matches(':disabled')) {
          target.focus({ preventScroll: true })
        } else focusView(visibleView(), visibleView() === 'summary' ? reading.current : 0)
      })
    },
    end: () => clear(),
  }
}
export type StudyController = ReturnType<typeof useStudySession>
