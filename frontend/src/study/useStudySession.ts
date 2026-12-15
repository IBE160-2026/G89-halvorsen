import { readStartupCapability, registerPreparation, uploadPreparation, readPreparation, startOwnFunction } from '../api/client'
import type { PreparationControlOutcome, GenerationIntent } from '../api/types'
import { useEffect, useRef, useState } from 'react'
import { createStudySession, endStudySession, heartbeatStudySession, readStudySession, startSavedSummary, startSavedQuiz, startSavedFlashcards } from '../api/client'
import type { AcceptedListItem, AcceptedProse, AcceptedSource, AcceptedSummary, AcceptedQuiz, AcceptedQuizQuestion, AcceptedFlashcards, AcceptedFlashcard, CreateSessionRequest, Lease, SessionFailure, SessionView } from '../api/types'
import { demoDocument } from './demoDocument'

type Stamp = { wall: number; mono: number }
type Contact = Stamp & { remaining: number }
type LearningView = 'summary' | 'quiz' | 'flashcards'
export type CardPractice = { id: string; display: string; position: number; revealed: boolean; ended: boolean }
const freshCards = (): CardPractice => ({ id: crypto.randomUUID(), display: crypto.randomUUID(), position: 0, revealed: false, ended: false })
export type QuizResult = { correct: number; total: number; wrong: number[] }
export type QuizPractice = { id: string; position: number; drafts: (number | null)[]; locked: (number | null)[];
  mode: 'answering' | 'results' | 'review'; result: QuizResult | null }
const freshPractice = (quiz: AcceptedQuiz): QuizPractice => ({ id: crypto.randomUUID(), position: 0,
  drafts: quiz.questions.map(() => null), locked: quiz.questions.map(() => null), mode: 'answering', result: null })
type Active = { documentId: string; fileName: string; own: boolean; preparation: string | null; handle: string; instance: string; language: 'nb' | 'en'; detail: 'brief' | 'detailed';
  contact: Contact; attempt: string | null; summary: AcceptedSummary | null;
  quizAttempt: string | null; quiz: AcceptedQuiz | null; practice: QuizPractice | null; flashcardAttempt: string | null; flashcards: AcceptedFlashcards | null; cards: CardPractice | null }
export type Explanation = AcceptedProse | AcceptedListItem
type SourceBase = { epoch: number; handle: string; instance: string; attempt: string | null;
  sources: AcceptedSource[]; trigger: HTMLElement; scroll: number }
export type SourceInspection = SourceBase & ({ kind: 'summary'; summary: AcceptedSummary; explanation: Explanation } |
  { kind: 'quiz'; quiz: AcceptedQuiz; question: AcceptedQuizQuestion; practiceId: string } |
  { kind: 'flashcards'; flashcards: AcceptedFlashcards; card: AcceptedFlashcard; display: string })
const containsExplanation = (summary: AcceptedSummary, explanation: Explanation) => summary.blocks.some(block =>
  block.type === 'prose' ? block === explanation : block.type === 'list' && block.items.some(item => item === explanation))
const sourceUnavailableMessage = 'The saved source material is unavailable. Check the local demo installation before trying again.'
type Recovery = 'retry' | 'validate' | null
export type StudyState = { startup: 'checking' | 'saved' | 'own-pdf' | 'unavailable'; preparationMessage: string; document: string; language: '' | 'nb' | 'en'; detail: '' | 'brief' | 'detailed';
  cardLoading: boolean; cardMessage: string; cardRecovery: boolean; acknowledged: boolean; active: Active | null; phase: 'idle' | 'preparing' | 'loading' | 'loading-quiz' | 'validating';
  view: 'home' | LearningView; lastLearning: LearningView; retryFunction: LearningView; uncertain: boolean; message: string; recovery: Recovery; source: SourceInspection | null }
const initial = (): StudyState => ({ startup: 'checking', preparationMessage: '', document: '', language: '', detail: '', acknowledged: false,
  cardLoading: false, cardMessage: '', cardRecovery: false, active: null, phase: 'idle', view: 'home', lastLearning: 'summary', retryFunction: 'summary', uncertain: false, message: '', recovery: null, source: null })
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
  const selectedFile = useRef<File | null>(null)
  const pickerEpoch = useRef<number | null>(null)
  const continuation = useRef<{ epoch: number; preparation: string; consumed: boolean } | null>(null)
  const lostIntent = useRef<Partial<Record<LearningView, { intent: GenerationIntent | null; previous: string | null }>>>({})
  const failedOwn = useRef(new Set<LearningView>())
  const heartbeatBusy = useRef(false)
  const generation = useRef(0)
  const busy = useRef(false)
  const quizBusy = useRef(false)
  const cardBusy = useRef(false)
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
    selectedFile.current = null
    pickerEpoch.current = null
    continuation.current = null
    lostIntent.current = {}
    failedOwn.current.clear()
    generation.current += 1
    busy.current = false
    heartbeatBusy.current = false
    cardBusy.current = false
    quizBusy.current = false
    for (const controller of pending.current) controller.abort()
    pending.current.clear()
    reading.current = 0
    initialSummaryIntent.current = false
    focusIntent.current += 1
    emit({ ...initial(), startup: current.current.startup, message })
    focusView('home')
    if (old) dispose(old.handle)
  }
  const uncertain = () => {
    if (current.current.view === 'summary' && !current.current.uncertain) reading.current = window.scrollY
    const hadSource = !!current.current.source
    const active = current.current.active
    patch({ ...(active?.cards ? { active: { ...active, cards: { ...active.cards, display: crypto.randomUUID() } } } : {}), source: null, uncertain: true, phase: 'idle',
      message: 'Your session needs a local connection check before you can continue.', recovery: 'validate' })
    if (hadSource) focusView('home')
  }
  const contact = (active: Active, lease: Lease, sent: Stamp): Active => {
    const latest = current.current.active!
    return { ...latest, contact: sent.mono >= latest.contact.mono ? leaseAt(lease, sent) : latest.contact,
      handle: active.handle }
  }
  async function request<T>(call: (signal: AbortSignal) => Promise<T>, timeoutMs = 10000): Promise<T> {
    const controller = new AbortController()
    pending.current.add(controller)
    const timeout = window.setTimeout(() => controller.abort(), timeoutMs)
    try { return await call(controller.signal) }
    finally { clearTimeout(timeout); pending.current.delete(controller) }
  }
  function matches(view: SessionView, active: Active): boolean {
    return view.documentId === active.documentId && view.documentInstanceId === active.instance &&
      view.language === active.language && view.detail === active.detail && view.acknowledged
  }
  function accepted(view: SessionView, attempt: string): AcceptedSummary | null {
    const summary = view.summary
    if (view.attempt?.id !== attempt || view.attempt.status !== 'accepted' || !summary ||
      summary.documentId !== view.documentId || summary.language !== view.language || summary.detail !== view.detail) return null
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
        patch({ ...(current.current.source?.kind === 'summary' ? { source: null } : {}), active: { ...active, summary }, phase: 'idle', message: '', recovery: null,
          ...(openSummary ? { view: 'summary' as const } : {}) })
        if (openSummary) focusView('summary', 0)
        return
      }
      patch({ active })
    }
    patch({ phase: 'idle', message: 'The saved summary is taking longer than expected. Try again when the local app is ready.', recovery: 'retry' })
  }
  const ownFailure = (code?: string) => {
    if (code === 'busy' || code === 'capacity') return 'The local study service is busy. Try again manually when it is available.'
    if (code === 'context-limit') return 'The study request could not be accepted within the current input limits. Use New session to try a shorter PDF. Available study material is preserved.'
    if (code === 'cost-limit') return 'The current cost checks do not allow generation. Review the local spending limits and service pricing configuration before requesting more material. Available study material is preserved.'
    if (code === 'accounting') return 'Generation is paused because cost tracking could not be verified. Check the local cost records before requesting more material. Available study material is preserved.'
    if (code === 'setup-required') return 'Own-PDF generation is unavailable with the current setup or unverified cost tracking. Check the local service configuration and cost records; available study material is preserved.'
    const reasons: Record<string, string> = { protected: 'This PDF requires a password or is protected.', unsupported: 'This file is not a supported PDF.', damaged: 'This PDF is damaged.', 'insufficient-text': 'This PDF has too little usable text.', 'unreliable-text': 'The PDF text could not be accepted reliably.', 'input-limit': 'The PDF exceeds the 10 MiB limit.', 'page-limit': 'The PDF exceeds the 50-page limit.', 'text-limit': 'The PDF text exceeds the preparation limit.', 'retained-limit': 'The accepted text exceeds the study limit.', timeout: 'The operation reached its time limit.', 'invalid-result': 'The generated material could not be accepted.', 'invalid-request': window.location.hostname === 'localhost' ? 'The local service rejected this address. Reopen the app using its http://127.0.0.1 address.' : 'The local service could not accept this request. Review your request and local service setup.' }
    return `${reasons[code ?? ''] ?? 'The own-PDF operation could not be completed safely.'} ${current.current.active?.documentId ? 'Try again manually, or use New session for another PDF.' : 'Use New session to select and acknowledge a PDF again.'}`
  }
  async function preparation(epoch: number, active: Active, first?: PreparationControlOutcome) {
    let outcome = first
    let readSent: Stamp = active.contact
    // Only GETs follow an uncertain upload response. Neither upload nor admission
    // is repeated; server clocks and terminal cleanup determine acceptance.
    for (let count = 0; count < 270; count++) {
      if (!same(epoch, active) || current.current.uncertain) return
      if (!alive(current.current.active!)) { uncertain(); return }
      if (!outcome) { readSent = stamp(); outcome = await request(signal => readPreparation(active.handle, active.preparation!, signal)) }
      if (!same(epoch, active)) return
      if (outcome.status === 'failed') {
        selectedFile.current = null; continuation.current = null
        if (outcome.code === 'unavailable') { clear('This temporary session is no longer available. Select your PDF again.'); return }
        patch({ phase: 'idle', message: ownFailure(outcome.code), recovery: null }); return
      }
      if (outcome.attemptId !== active.preparation) throw new Error('Unmatched preparation')
      active = contact(active, outcome.lease, readSent)
      patch({ active })
      if (outcome.phase === 'failed' || outcome.phase === 'cancelled') {
        selectedFile.current = null; continuation.current = null
        patch({ phase: 'idle', message: ownFailure(outcome.code ?? undefined), recovery: null }); return
      }
      if (outcome.phase === 'source-ready') {
        selectedFile.current = null
        const sourceSent = stamp()
        const result = await request(signal => readStudySession(active.handle, signal))
        if (!same(epoch, active) || current.current.uncertain) return
        if (result.status === 'rejected') { clear(failureMessage(result)); return }
        const view = result.session
        if (view.documentInstanceId !== active.instance || view.language !== active.language || view.detail !== active.detail || !view.acknowledged || !/^own-pdf-[a-f0-9]{64}$/.test(view.documentId)) throw new Error('Unmatched source')
        active = { ...contact(active, view.lease, sourceSent), documentId: view.documentId }
        patch({ active, phase: 'idle', preparationMessage: '' })
        const intent = continuation.current
        if (!intent || intent.epoch !== epoch || intent.preparation !== active.preparation || intent.consumed || !alive(active)) return
        // Consume before POST. No effect or status handler can dispatch it twice.
        intent.consumed = true
        await ownFunction('summary')
        return
      }
      patch({ phase: 'preparing', preparationMessage: outcome.phase === 'extracting' ? 'Extracting text…' : outcome.phase === 'assessing' || outcome.phase === 'complete' ? 'Checking usable text…' : 'Checking PDF…' })
      outcome = undefined
      await new Promise(resolve => window.setTimeout(resolve, 250))
    }
    if (!same(epoch, active)) return
    selectedFile.current = null
    patch({ phase: 'idle', message: 'Preparation status is unavailable. Check the session to recover without uploading again.', recovery: 'validate' })
  }
  async function uploadOwn(active: Active, file: File, remaining: number) {
    return request(signal => uploadPreparation(active.handle, active.preparation!, file, signal), Math.min(31000, remaining + 1000))
  }
  async function generateOwn() {
    const s = current.current
    let file = selectedFile.current
    if (busy.current || s.active || !file || !s.language || !s.detail || !s.acknowledged) return
    busy.current = true
    const epoch = ++generation.current
    const fileName = file.name
    let admissionTimeout = 0
    initialSummaryIntent.current = true
    patch({ phase: 'preparing', preparationMessage: 'Checking PDF…', message: '', recovery: null })
    try {
      const hash = await crypto.subtle.digest('SHA-256', await file.arrayBuffer())
      if (!same(epoch)) return
      file = null
      const sourceSha256 = Array.from(new Uint8Array(hash), value => value.toString(16).padStart(2, '0')).join('')
      // Registration is never replayed. A late handle is explicitly ended.
      const sent = stamp()
      admissionTimeout = window.setTimeout(() => {
        if (!same(epoch)) return
        generation.current += 1; busy.current = false; selectedFile.current = null; continuation.current = null
        patch({ phase: 'idle', document: '', acknowledged: false, message: 'Registration lost its response. Select and acknowledge a PDF again; the original request will not be replayed.', recovery: null })
      }, 10000)
      const registered = await registerPreparation({ sourceSha256, language: s.language, detail: s.detail, acknowledged: true })
      clearTimeout(admissionTimeout)
      if (!same(epoch)) { if (registered.status === 'registered') dispose(registered.sessionHandle); return }
      if (registered.status === 'failed') { selectedFile.current = null; patch({ document: '', acknowledged: false, phase: 'idle', message: ownFailure(registered.code), recovery: null }); return }
      const active: Active = { own: true, documentId: '', fileName, preparation: registered.attemptId, handle: registered.sessionHandle, instance: registered.documentInstanceId, language: s.language, detail: s.detail,
        contact: leaseAt(registered.lease, sent), attempt: null, summary: null, quizAttempt: null, quiz: null, practice: null, flashcardAttempt: null, flashcards: null, cards: null }
      continuation.current = { epoch, preparation: registered.attemptId, consumed: false }
      patch({ active })
      if (!alive(active) || !registered.uploadRemainingMs) { uncertain(); return }
      let uploaded: PreparationControlOutcome | undefined
      try { if (selectedFile.current) uploaded = await uploadOwn(active, selectedFile.current, registered.uploadRemainingMs) }
      catch { if (!same(epoch)) return } // Read-only recovery; never repeat the body.
      file = null
      if (same(epoch)) await preparation(epoch, active, uploaded)
    } catch {
      if (same(epoch)) { selectedFile.current = null; patch({ phase: 'idle', document: current.current.active ? s.document : '', acknowledged: !!current.current.active,
        message: 'The own-PDF request lost its response. Use Check session if available, or New session to start again.', recovery: current.current.active ? 'validate' : null }) }
    } finally { clearTimeout(admissionTimeout); file = null; if (same(epoch)) busy.current = false }
  }
  async function applyOwn(view: SessionView, active: Active, kind: LearningView, attempt: string, sent: Stamp) {
    if (!matches(view, active)) throw new Error('Unmatched own session')
    const state = kind === 'summary' ? view.attempt : kind === 'quiz' ? view.quizAttempt : view.flashcardAttempt
    if (state?.id !== attempt) throw new Error('Unmatched own attempt')
    const renewed = contact(active, view.lease, sent)
    if (!alive(renewed)) { uncertain(); return false }
    if (state.status === 'rejected') {
      const recoverable = !['setup-required', 'accounting', 'cost-limit', 'context-limit'].includes(state.code ?? '')
      patch({ active: renewed, ...(kind === 'flashcards' ? { cardLoading: false, cardMessage: ownFailure(state.code ?? undefined), cardRecovery: recoverable } : { phase: 'idle', message: ownFailure(state.code ?? undefined), recovery: recoverable ? 'retry' : null }) }); return true
    }
    if (state.status !== 'accepted') { patch({ active: renewed }); return false }
    let next = renewed
    if (kind === 'summary') { const summary = accepted(view, attempt); if (!summary) throw new Error('Invalid summary'); next = { ...renewed, summary } }
    else if (kind === 'quiz') next = withQuiz(renewed, view)
    else next = withCards(renewed, view)
    const open = kind === 'summary' && initialSummaryIntent.current && !active.summary
    if (kind === 'summary') initialSummaryIntent.current = false
    patch({ active: next, ...(kind === 'flashcards' ? { cardLoading: false, cardMessage: '', cardRecovery: false } : { phase: 'idle', message: '', recovery: null }), ...(open ? { view: 'summary', lastLearning: 'summary' } : {}) })
    if (open) focusView('summary', 0)
    return true
  }
  async function ownFunction(kind: LearningView) {
    let active = current.current.active
    if (!active?.own || !active.documentId || current.current.uncertain || !alive(active) || (kind === 'summary' ? active.summary : kind === 'quiz' ? active.quiz : active.flashcards)) return
    const lock = kind === 'summary' ? busy : kind === 'quiz' ? quizBusy : cardBusy
    // Initial continuation owns the startup lock, consumed before entering here.
    if (kind !== 'summary' && lock.current) return
    if (kind === 'summary' && current.current.phase === 'loading') return
    lock.current = true
    failedOwn.current.delete(kind)
    const previous = kind === 'summary' ? active.attempt : kind === 'quiz' ? active.quizAttempt : active.flashcardAttempt
    lostIntent.current[kind] = { intent: null, previous }
    const epoch = generation.current
    patch(kind === 'flashcards' ? { cardLoading: true, cardMessage: '', cardRecovery: false } : { phase: kind === 'summary' ? 'loading' : 'loading-quiz', message: '', recovery: null, retryFunction: kind })
    try {
      const sourceSent = stamp()
      const result = await request(signal => readStudySession(active!.handle, signal))
      if (!same(epoch, active) || current.current.uncertain) return
      if (result.status === 'rejected') { clear(failureMessage(result)); return }
      if (!matches(result.session, active)) throw new Error('Unmatched source')
      active = contact(active, result.session.lease, sourceSent)
      if (!alive(active) || current.current.uncertain) { uncertain(); return }
      patch({ active })
      const intentId = result.session.generationIntents[kind]
      if (!intentId) throw new Error('Missing generation intent')
      const intent = { sourceAttemptId: active.preparation!, intentId }
      lostIntent.current[kind] = { intent, previous }
      const startSent = stamp()
      const started = await request(signal => startOwnFunction(active!.handle, kind, intent, signal))
      if (!same(epoch, active) || current.current.uncertain) return
      if (started.status === 'rejected') {
        delete lostIntent.current[kind]
        if (started.code === 'unavailable') { clear(failureMessage(started)); return }
        const retry = started.code === 'busy' || started.code === 'capacity'
        patch(kind === 'flashcards' ? { cardLoading: false, cardMessage: ownFailure(started.code), cardRecovery: retry } : { phase: 'idle', message: ownFailure(started.code), recovery: retry ? 'retry' : null }); return
      }
      delete lostIntent.current[kind]
      active = { ...contact(active, started.lease, startSent), ...(kind === 'summary' ? { attempt: started.attemptId } : kind === 'quiz' ? { quizAttempt: started.attemptId } : { flashcardAttempt: started.attemptId }) }
      patch({ active })
      for (let count = 0; count < 500; count++) {
        if (!same(epoch, active) || current.current.uncertain || !alive(current.current.active!)) return
        const readSent = stamp()
        const read = await request(signal => readStudySession(active!.handle, signal))
        if (!same(epoch, active) || current.current.uncertain) return
        if (read.status === 'rejected') { clear(failureMessage(read)); return }
        if (await applyOwn(read.session, current.current.active!, kind, started.attemptId, readSent)) return
        await new Promise(resolve => window.setTimeout(resolve, 250))
      }
      throw new Error('Unconfirmed generation')
    } catch { if (same(epoch, active)) patch({ phase: 'idle', cardLoading: false, uncertain: true, message: 'The generation response is unavailable. Check the session to recover its status without sending another request.', recovery: 'validate' }) }
    finally { if (same(epoch, active)) lock.current = false }
  }
  async function validateOwn() {
    let active = current.current.active
    if (!active?.own || busy.current) return
    const epoch = generation.current
    busy.current = true
    patch({ phase: 'validating', message: 'Checking your temporary session…', recovery: null })
    try {
      if (!active.documentId) {
        patch({ uncertain: false })
        await preparation(epoch, active)
        return
      }
      const sent = stamp()
      const result = await request(signal => readStudySession(active!.handle, signal))
      if (!same(epoch, active)) return
      if (result.status === 'rejected') { clear(failureMessage(result)); return }
      if (!matches(result.session, active)) throw new Error('Unmatched session')
      active = contact(active, result.session.lease, sent)
      if (!alive(active)) { clear('This temporary session has expired. Select your PDF again.'); return }
      for (const kind of ['summary', 'quiz', 'flashcards'] as const) {
        const lost = lostIntent.current[kind]
        if (!lost) continue
        const attempt = kind === 'summary' ? result.session.attempt : kind === 'quiz' ? result.session.quizAttempt : result.session.flashcardAttempt
        const unchangedAttempt = (attempt?.id ?? null) === lost.previous
        const unchangedIntent = !lost.intent || result.session.generationIntents[kind] === lost.intent.intentId
        if (unchangedAttempt && unchangedIntent) {
          // GET confirms no admission. Only a later explicit retry may POST.
          failedOwn.current.add(kind)
        } else {
          if (!attempt || !lost.intent || unchangedAttempt || unchangedIntent) throw new Error('Unknown admission')
          active = { ...active, ...(kind === 'summary' ? { attempt: attempt.id } : kind === 'quiz' ? { quizAttempt: attempt.id } : { flashcardAttempt: attempt.id }) }
        }
        delete lostIntent.current[kind]
      }
      patch({ active, uncertain: false, phase: 'idle', message: '', recovery: null })
      let loading = false
      for (const kind of ['summary', 'quiz', 'flashcards'] as const) {
        const attempt = kind === 'summary' ? active.attempt : kind === 'quiz' ? active.quizAttempt : active.flashcardAttempt
        if (attempt) loading = !await applyOwn(result.session, current.current.active!, kind, attempt, sent) || loading
      }
      if (loading) patch({ message: 'The current generation is still running. Check session again for its result.', recovery: 'validate' })
      else if (failedOwn.current.size) {
        const kind = failedOwn.current.values().next().value!
        patch({ message: `The ${kind === 'flashcards' ? 'Flashcards' : kind === 'quiz' ? 'Quiz' : 'Summary'} request was not admitted. Try again manually using the accepted PDF text.`, recovery: 'retry', retryFunction: kind })
      }
    } catch { if (same(epoch, active)) { selectedFile.current = null; uncertain() } }
    finally { if (same(epoch, active)) busy.current = false }
  }
  async function generate() {
    if (current.current.startup === 'own-pdf') { await generateOwn(); return }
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
        view.attempt !== null || view.summary !== null || view.quizAttempt !== null || view.quiz !== null || view.flashcardAttempt !== null || view.flashcards !== null) { dispose(created.sessionHandle); throw new Error('Unmatched admission') }
      const active: Active = { documentId: view.documentId, fileName: demoDocument.fileName, own: false, preparation: null, handle: created.sessionHandle, instance: view.documentInstanceId,
        language: view.language, detail: view.detail, contact: leaseAt(view.lease, sent), attempt: null, summary: null,
        quizAttempt: null, quiz: null, practice: null, flashcardAttempt: null, flashcards: null, cards: null }
      patch({ active })
      if (!alive(active)) { uncertain(); return }
      await load(epoch, active)
    } catch {
      if (same(epoch)) patch({ phase: 'idle', message: 'The local study request failed. Check the connection, then try again.', recovery: 'retry' })
    } finally { clearTimeout(timeout); if (same(epoch)) busy.current = false }
  }
  async function validate() {
    if (current.current.active?.own) { await validateOwn(); return }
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
      if (renewed.summary && renewed.quizAttempt === null && !renewed.quiz && !renewed.practice &&
        current.current.retryFunction === 'quiz' && result.session.quizAttempt !== null) {
        // A lost start acknowledgement leaves no locally owned function identity.
        // This read validates only session/lease and retained Summary. Deliberate
        // retry must reacquire the deduplicated identity from startSavedQuiz before
        // any Quiz payload can be accepted; a known identity never uses this path.
        const retryAllowed = result.session.quizAttempt.status !== 'rejected' || result.session.quizAttempt.code === 'operation-failed'
        patch({ active: renewed, uncertain: false, phase: 'idle',
          message: retryAllowed ? 'Your session is available. Try loading the saved Quiz again.' :
            'The saved Quiz material is unavailable or invalid. Check the local demo installation before trying again.',
          recovery: retryAllowed ? 'retry' : null })
        if (current.current.view === 'summary') focusView('summary', reading.current)
        else if (current.current.view === 'quiz') focusView('quiz')
        return
      }
      renewed = withCards(withQuiz(renewed, result.session), result.session)
      const openSummary = !!renewed.summary && !active.summary && initialSummaryIntent.current
      if (renewed.summary) initialSummaryIntent.current = false
      const cardAttempt = result.session.flashcardAttempt
      const cardStatus = renewed.flashcards ? { cardMessage: '', cardRecovery: false } : cardAttempt?.status === 'rejected' ? {
        cardMessage: cardAttempt.code === 'operation-failed' ? 'The local Flashcards operation failed. Try again.' :
          'The saved Flashcards material is unavailable or invalid. Check the local demo installation before trying again.',
        cardRecovery: cardAttempt.code === 'operation-failed' } : {}
      patch({ ...cardStatus, active: renewed, uncertain: false, phase: 'idle', message: '', recovery: null,
        ...(openSummary ? { view: 'summary' as const } : {}) })
      if (renewed.summary && current.current.view === 'summary') focusView('summary', openSummary ? 0 : reading.current)
      else if (renewed.summary && current.current.view === 'quiz') focusView('quiz')
      else if (current.current.view === 'flashcards') { if (renewed.cards) focusCards(renewed.cards); else focusView('flashcards') }
      if (!renewed.summary) patch({ message: 'Your session is available. Try loading the saved summary again.', recovery: 'retry', retryFunction: 'summary' })
      else if (!renewed.quiz && current.current.retryFunction === 'quiz') {
        const transient = !result.session.quizAttempt || result.session.quizAttempt.status === 'loading' || result.session.quizAttempt.code === 'operation-failed'
        patch({ message: transient ? 'Your session is available. Try loading the saved Quiz again.' :
          'The saved Quiz material is unavailable or invalid. Check the local demo installation before trying again.', recovery: transient ? 'retry' : null })
      }
    } catch { if (same(epoch, active)) uncertain() }
    finally { if (same(epoch, active)) busy.current = false }
  }
  async function retry() {
    if (current.current.uncertain || current.current.recovery === 'validate') { await validate(); return }
    const active = current.current.active
    if (!active) { await generate(); return }
    if (active.own) { await ownFunction(current.current.view === 'flashcards' && current.current.cardRecovery && !current.current.recovery ? 'flashcards' : current.current.retryFunction); return }
    if (current.current.view === 'flashcards') { await requestCards(); return }
    if (current.current.retryFunction === 'quiz') { await requestQuiz(); return }
    if (busy.current) return
    if (!alive(active)) { uncertain(); await validate(); return }
    busy.current = true
    const epoch = generation.current
    patch({ source: null, phase: 'loading', message: '', recovery: null })
    try { await load(epoch, active) }
    catch { if (same(epoch, active)) patch({ phase: 'idle', message: 'The local study request failed. Check the connection, then try again.', recovery: 'retry' }) }
    finally { if (same(epoch, active)) busy.current = false }
  }
  function acceptedQuiz(view: SessionView, attempt: string): AcceptedQuiz | null {
    const quiz = view.quiz
    if (view.quizAttempt?.id !== attempt || view.quizAttempt.status !== 'accepted' || !quiz ||
      quiz.documentId !== view.documentId || quiz.language !== view.language || quiz.actualCount !== quiz.questions.length ||
      new Set(quiz.questions.map(q => q.id)).size !== quiz.questions.length) return null
    if (quiz.sources.reduce((total, source) => total + source.segments.reduce((size, segment) => size + [...segment.text].length, 0), 0) > 240000 ||
      quiz.questions.some(q => !q.question.trim() || !q.explanation.trim() || q.options.some(option => !option.trim()))) return null
    const ids = new Set(quiz.sources.map(source => source.id))
    if (ids.size !== quiz.sources.length || quiz.sources.some(source => !source.fileName.trim() ||
      !source.segments.some(segment => segment.highlighted && segment.text.trim())) || quiz.questions.some(q =>
      new Set(q.options.map(option => option.normalize('NFC').trim().replace(/\s+/g, ' '))).size !== 4 ||
      q.sourceIds.some(id => !ids.has(id))) || new Set(quiz.questions.flatMap(q => q.sourceIds)).size !== ids.size) return null
    return quiz
  }
  function withQuiz(active: Active, view: SessionView): Active {
    if ((view.quizAttempt?.id ?? null) !== active.quizAttempt) throw new Error('Unmatched Quiz attempt')
    if (view.quizAttempt?.status !== 'accepted') {
      if (active.quiz) throw new Error('Unconfirmed retained Quiz')
      return active
    }
    const quiz = acceptedQuiz(view, active.quizAttempt!)
    if (!quiz) throw new Error('Unmatched Quiz')
    if (active.quiz) {
      if (JSON.stringify(active.quiz) !== JSON.stringify(quiz)) throw new Error('Changed Quiz')
      return active // Control reads retain accepted membership, drafts and locks.
    }
    return { ...active, quiz, practice: freshPractice(quiz) }
  }
  async function requestQuiz() {
    if (current.current.active?.own) { await ownFunction('quiz'); return }
    let active = current.current.active
    if (!active?.summary || active.quiz || quizBusy.current || current.current.uncertain) return
    if (!alive(active)) { uncertain(); void validate(); return }
    quizBusy.current = true
    const epoch = generation.current
    patch({ phase: 'loading-quiz', message: '', recovery: null, retryFunction: 'quiz' })
    try {
      const sent = stamp()
      const started = await request(signal => startSavedQuiz(active!.handle, signal))
      if (!same(epoch, active)) return
      if (started.status === 'loading') {
        active = { ...current.current.active!, quizAttempt: started.attemptId }
        patch({ active })
      }
      if (!alive(current.current.active!) || current.current.uncertain) { uncertain(); return }
      if (started.status === 'rejected') {
        if (started.code === 'unavailable') clear(failureMessage(started))
        else patch({ phase: 'idle', message: failureMessage(started), recovery: started.code === 'capacity' ? 'retry' : null })
        return
      }
      active = contact(active, started.lease, sent)
      patch({ active })
      for (let count = 0; count < 20; count += 1) {
        if (!same(epoch, active) || current.current.active?.quizAttempt !== started.attemptId) return
        if (!alive(current.current.active) || current.current.uncertain) { uncertain(); return }
        if (count) await new Promise(resolve => window.setTimeout(resolve, 250))
        if (!same(epoch, active) || current.current.uncertain) return
        const readSent = stamp()
        const result = await request(signal => readStudySession(active!.handle, signal))
        if (!same(epoch, active) || current.current.active?.quizAttempt !== started.attemptId) return
        if (!alive(current.current.active) || current.current.uncertain) { uncertain(); return }
        if (result.status === 'rejected') { clear(failureMessage(result)); return }
        if (!matches(result.session, active) || result.session.quizAttempt?.id !== started.attemptId) throw new Error('Unmatched Quiz response')
        active = contact(active, result.session.lease, readSent)
        if (!alive(active)) { uncertain(); return }
        if (result.session.quizAttempt.status === 'rejected') {
          const transient = result.session.quizAttempt.code === 'operation-failed'
          patch({ active, phase: 'idle', message: transient ? 'The local Quiz operation failed. Try again when the local app is ready.' :
            'The saved Quiz material is unavailable or invalid. Check the local demo installation before trying again.', recovery: transient ? 'retry' : null })
          return
        }
        if (result.session.quizAttempt.status === 'accepted') {
          active = withQuiz(active, result.session)
          patch({ active, phase: 'idle', message: '', recovery: null })
          if (current.current.view === 'quiz') focusView('quiz')
          return
        }
        patch({ active })
      }
      patch({ phase: 'idle', message: 'The saved Quiz is taking longer than expected. Try again when the local app is ready.', recovery: 'retry' })
    } catch {
      if (same(epoch, active) && !current.current.uncertain && current.current.phase === 'loading-quiz') patch({ phase: 'idle', message: 'The local Quiz request failed. Check the connection, then try again.', recovery: 'retry' })
    } finally { if (same(epoch, active)) quizBusy.current = false }
  }
  function withCards(active: Active, view: SessionView): Active {
    if (active.flashcardAttempt === null && view.flashcardAttempt !== null) return active // lost acknowledgement: deliberate retry reacquires identity
    if ((view.flashcardAttempt?.id ?? null) !== active.flashcardAttempt) throw new Error('Unmatched card attempt')
    if (view.flashcardAttempt?.status !== 'accepted') {
      if (active.flashcards) throw new Error('Unconfirmed cards')
      return active
    }
    const cards = view.flashcards
    if (!cards || cards.documentId !== active.documentId || cards.language !== active.language || cards.actualCount !== cards.cards.length ||
      new Set(cards.cards.map(card => card.id)).size !== cards.actualCount) throw new Error('Invalid cards')
    const ids = new Set(cards.sources.map(source => source.id))
    if (ids.size !== cards.sources.length || cards.sources.some(source => !source.fileName.trim() || !source.segments.some(s => s.highlighted && s.text.trim())) ||
      cards.cards.some(card => !card.front.trim() || !card.answer.text.trim() || card.answer.sourceIds.some(id => !ids.has(id))) ||
      new Set(cards.cards.flatMap(card => card.answer.sourceIds)).size !== ids.size ||
      cards.sources.reduce((total, source) => total + source.segments.reduce((n, s) => n + [...s.text].length, 0), 0) > 240000) throw new Error('Invalid sources')
    if (active.flashcards) {
      if (JSON.stringify(active.flashcards) !== JSON.stringify(cards)) throw new Error('Changed cards')
      return active
    }
    return { ...active, flashcards: cards, cards: freshCards() }
  }
  async function requestCards() {
    if (current.current.active?.own) { await ownFunction('flashcards'); return }
    let active = current.current.active
    if (!active || active.flashcards || cardBusy.current || current.current.uncertain) return
    if (!alive(active)) { uncertain(); void validate(); return }
    cardBusy.current = true
    const epoch = generation.current
    patch({ cardLoading: true, cardMessage: '', cardRecovery: false })
    try {
      const sent = stamp(), started = await request(signal => startSavedFlashcards(active!.handle, signal))
      if (!same(epoch, active)) return
      if (started.status === 'loading') { active = { ...current.current.active!, flashcardAttempt: started.attemptId }; patch({ active }) }
      if (current.current.uncertain || !alive(current.current.active!)) { uncertain(); return }
      if (started.status === 'rejected') {
        if (started.code === 'unavailable') clear(failureMessage(started))
        else patch({ cardMessage: failureMessage(started), cardRecovery: started.code === 'capacity' })
        return
      }
      patch({ active: contact(active, started.lease, sent) })
      for (let count = 0; count < 20; count++) {
        if (count) await new Promise(resolve => window.setTimeout(resolve, 250))
        if (!same(epoch, active) || current.current.active?.flashcardAttempt !== started.attemptId || current.current.uncertain) return
        if (!alive(current.current.active)) { uncertain(); return }
        const readSent = stamp(), result = await request(signal => readStudySession(active!.handle, signal))
        if (!same(epoch, active) || current.current.active?.flashcardAttempt !== started.attemptId || current.current.uncertain) return
        if (!alive(current.current.active)) { uncertain(); return }
        if (result.status === 'rejected') { clear(failureMessage(result)); return }
        if (!matches(result.session, active) || result.session.flashcardAttempt?.id !== started.attemptId) throw new Error('Unmatched cards')
        active = contact(active, result.session.lease, readSent)
        if (!alive(active)) { uncertain(); return }
        patch({ active })
        if (result.session.flashcardAttempt.status === 'rejected') {
          patch({ cardMessage: result.session.flashcardAttempt.code === 'operation-failed' ? 'The local Flashcards operation failed. Try again.' : 'The saved Flashcards material is unavailable or invalid. Check the local demo installation before trying again.', cardRecovery: result.session.flashcardAttempt.code === 'operation-failed' }); return
        }
        if (result.session.flashcardAttempt.status === 'accepted') {
          patch({ active: withCards(current.current.active!, result.session), cardMessage: '', cardRecovery: false }); return
        }
      }
      patch({ cardMessage: 'The saved Flashcards are taking longer than expected. Try again.', cardRecovery: true })
    } catch { if (same(epoch, active)) patch({ cardMessage: 'The local Flashcards request failed. Check the connection, then try again.', cardRecovery: true }) }
    finally { if (same(epoch, active)) { cardBusy.current = false; patch({ cardLoading: false }) } }
  }
  function ownsCard(cards: AcceptedFlashcards, display: string, card?: AcceptedFlashcard) {
    const s = current.current, active = s.active, practice = active?.cards
    return !!active && active.flashcards === cards && !!active.flashcardAttempt && practice?.display === display && s.view === 'flashcards' &&
      !s.uncertain && alive(active) && (!card || (!practice.ended && cards.cards[practice.position] === card))
  }
  function cardAction(cards: AcceptedFlashcards, display: string, action: 'reveal' | 'previous' | 'next' | 'finish' | 'restart' | 'last') {
    if (!ownsCard(cards, display)) {
      if (current.current.active && !alive(current.current.active)) { uncertain(); void validate() }
      return
    }
    const active = current.current.active!, practice = active.cards!, next = { ...practice, display: crypto.randomUUID() }
    if (action === 'restart' || action === 'last') {
      if (!practice.ended) return
      next.position = action === 'restart' ? 0 : cards.actualCount - 1; next.ended = false; next.revealed = false
      if (action === 'restart') next.id = crypto.randomUUID()
    } else {
      if (practice.ended) return
      if (action === 'reveal') { if (practice.revealed) return; next.revealed = true }
      else if (action === 'finish') { if (practice.position !== cards.actualCount - 1) return; next.ended = true; next.revealed = false }
      else { const position = practice.position + (action === 'next' ? 1 : -1); if (position < 0 || position >= cards.actualCount) return; next.position = position; next.revealed = false }
    }
    patch({ active: { ...active, cards: next }, source: null })
    focusCards(next)
  }
  function focusCards(practice: CardPractice) {
    const epoch = generation.current, intent = ++focusIntent.current
    requestAnimationFrame(() => {
      const s = current.current, active = s.active
      if (!same(epoch) || focusIntent.current !== intent || s.view !== 'flashcards' || s.uncertain ||
        !active || !alive(active) || active.cards !== practice || s.source) return
      document.getElementById(practice.ended ? 'card-end' : practice.revealed ? 'card-answer' : 'card-prompt')?.focus()
    })
  }
  function openCardSource(cards: AcceptedFlashcards, display: string, card: AcceptedFlashcard, trigger: HTMLElement) {
    if (current.current.active && !alive(current.current.active)) { uncertain(); void validate(); return }
    if (!ownsCard(cards, display, card) || !current.current.active?.cards?.revealed) return
    const active = current.current.active!, sources = card.answer.sourceIds.map(id => cards.sources.find(source => source.id === id))
    if (!sources.length || sources.some(source => !source)) { patch({ cardMessage: sourceUnavailableMessage }); return }
    focusIntent.current += 1
    patch({ source: { kind: 'flashcards', epoch: generation.current, handle: active.handle, instance: active.instance, attempt: active.flashcardAttempt,
      flashcards: cards, card, display, sources: sources as AcceptedSource[], trigger, scroll: window.scrollY } })
  }
  const visibleView = (): 'home' | LearningView => current.current.view !== 'home' && !!current.current.active && !current.current.uncertain ? current.current.view : 'home'
  function focusView(view: 'home' | LearningView, scroll = 0) {
    const epoch = generation.current
    const intent = ++focusIntent.current
    requestAnimationFrame(() => {
      if (!same(epoch) || focusIntent.current !== intent || visibleView() !== view ||
        (view !== 'home' && (current.current.uncertain || !current.current.active || !alive(current.current.active)))) return
      document.getElementById(`${view}-title`)?.focus({ preventScroll: true })
      window.scrollTo(0, scroll)
    })
  }
  function navigate(view: 'home' | LearningView) {
    initialSummaryIntent.current = false
    if (view !== 'home' && (!current.current.active || (view !== 'flashcards' && !current.current.active.summary) || current.current.uncertain || !alive(current.current.active))) {
      if (current.current.active) { uncertain(); void validate() }
      return
    }
    if (current.current.view === 'summary' && !current.current.uncertain) reading.current = window.scrollY
    const active = current.current.active
    patch({ ...(active?.cards ? { active: { ...active, cards: { ...active.cards, revealed: false, ended: false, display: crypto.randomUUID() } } } : {}), view, source: null, ...(view !== 'home' ? { lastLearning: view } : {}) })
    focusView(view, view === 'summary' ? reading.current : 0)
  }
  function currentQuestion(quiz: AcceptedQuiz, practiceId: string, question: AcceptedQuizQuestion) {
    const s = current.current, active = s.active
    return !!active && active.quiz === quiz && active.quizAttempt !== null && active.practice?.id === practiceId &&
      active.practice.mode !== 'results' && quiz.questions[active.practice.position] === question && s.view === 'quiz'
  }
  function ownsQuestion(quiz: AcceptedQuiz, practiceId: string, question: AcceptedQuizQuestion) {
    return currentQuestion(quiz, practiceId, question) && !current.current.uncertain && alive(current.current.active!)
  }
  function practiceAction(quiz: AcceptedQuiz, practiceId: string, question: AcceptedQuizQuestion, action: 'select' | 'confirm' | 'previous' | 'next' | 'complete', option?: number) {
    if (!ownsQuestion(quiz, practiceId, question)) {
      if (currentQuestion(quiz, practiceId, question) && !alive(current.current.active!)) { uncertain(); void validate() }
      return
    }
    const active = current.current.active!, practice = active.practice!, index = practice.position
    if (practice.mode !== 'answering') return
    const next = { ...practice, drafts: [...practice.drafts], locked: [...practice.locked] }
    if (action === 'select') {
      if (practice.locked[index] !== null || !Number.isInteger(option) || option! < 0 || option! > 3) return
      next.drafts[index] = option!
    } else if (action === 'confirm') {
      if (practice.locked[index] !== null || practice.drafts[index] === null) return
      next.locked[index] = practice.drafts[index]
    } else if (action === 'complete') {
      if (index !== quiz.questions.length - 1 || !quiz.questions.length || practice.result ||
        practice.locked.length !== quiz.questions.length || practice.locked.some(answer => answer === null)) return
      const wrong = quiz.questions.flatMap((q, i) => practice.locked[i] !== q.correctOptionIndex ? [i] : [])
      next.result = { correct: quiz.questions.length - wrong.length, total: quiz.questions.length, wrong }
      next.mode = 'results'
    } else if (action === 'previous') {
      if (!index) return
      next.position -= 1
    } else {
      if (practice.locked[index] === null || index >= quiz.actualCount - 1) return
      next.position += 1
    }
    patch({ active: { ...active, practice: next }, source: null })
    if (action === 'complete') focusPractice(next)
    else if (action === 'previous' || action === 'next') focusView('quiz')
  }
  function focusPractice(practice: QuizPractice) {
    const epoch = generation.current, intent = ++focusIntent.current
    requestAnimationFrame(() => {
      const s = current.current, active = s.active
      if (!same(epoch) || focusIntent.current !== intent || s.view !== 'quiz' || s.uncertain ||
        !active || !alive(active) || active.practice !== practice) return
      document.getElementById(practice.mode === 'results' ? 'quiz-result-title' : 'quiz-question')?.focus()
    })
  }
  function resultAction(quiz: AcceptedQuiz, practiceId: string, result: QuizResult, action: 'review' | 'results' | 'restart', position = 0) {
    const s = current.current, active = s.active, practice = active?.practice
    if (!active || active.quiz !== quiz || !active.quizAttempt || practice?.id !== practiceId || practice.result !== result ||
      s.view !== 'quiz') return
    if (s.uncertain || !alive(active)) {
      uncertain(); void validate()
      return
    }
    if (practice.mode === 'answering') return
    let next: QuizPractice
    if (action === 'restart') next = freshPractice(quiz)
    else if (action === 'review') {
      if (!Number.isInteger(position) || !quiz.questions[position] || practice.locked[position] === null) return
      next = { ...practice, mode: 'review', position }
    } else next = { ...practice, mode: 'results' }
    patch({ active: { ...active, practice: next }, source: null })
    focusPractice(next)
  }
  function ownsSource(source: SourceInspection) {
    const active = current.current.active
    if (!same(source.epoch) || !active || active.handle !== source.handle || active.instance !== source.instance ||
      current.current.uncertain || !alive(active)) return false
    if (source.kind === 'flashcards') return ownsCard(source.flashcards, source.display, source.card) && !!active.cards?.revealed && active.flashcardAttempt === source.attempt
    return source.kind === 'summary' ? active.attempt === source.attempt && active.summary === source.summary &&
      containsExplanation(source.summary, source.explanation) && current.current.view === 'summary' :
      active.quizAttempt === source.attempt && ownsQuestion(source.quiz, source.practiceId, source.question) &&
      active.practice!.locked[active.practice!.position] !== null
  }
  function openSource(summary: AcceptedSummary, explanation: Explanation, trigger: HTMLElement) {
    const s = current.current, active = s.active
    if (!active || active.summary !== summary || s.view !== 'summary') return
    if (s.uncertain || !alive(active)) { uncertain(); void validate(); return }
    if (!containsExplanation(summary, explanation)) return
    const sources = explanation.sourceIds.map(id => summary.sources.find(source => source.id === id))
    if (!sources.length || sources.some(source => !source)) {
      patch({ source: null, message: sourceUnavailableMessage, recovery: null }); return
    }
    focusIntent.current += 1
    patch({ ...(s.message === sourceUnavailableMessage ? { message: '' } : {}), source: { kind: 'summary', epoch: generation.current,
      handle: active.handle, instance: active.instance, attempt: active.attempt, summary, explanation,
      sources: sources as AcceptedSource[], trigger, scroll: window.scrollY } })
  }
  function openQuizSource(quiz: AcceptedQuiz, practiceId: string, question: AcceptedQuizQuestion, trigger: HTMLElement) {
    if (!currentQuestion(quiz, practiceId, question)) return
    if (!alive(current.current.active!) || current.current.uncertain) { uncertain(); void validate(); return }
    const active = current.current.active!
    if (active.practice!.locked[active.practice!.position] === null) return
    const sources = question.sourceIds.map(id => quiz.sources.find(source => source.id === id))
    if (!sources.length || sources.some(source => !source)) {
      patch({ source: null, message: sourceUnavailableMessage, recovery: null }); return
    }
    focusIntent.current += 1
    patch({ source: { kind: 'quiz', epoch: generation.current, handle: active.handle, instance: active.instance,
      attempt: active.quizAttempt, quiz, question, practiceId, sources: sources as AcceptedSource[], trigger, scroll: window.scrollY } })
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
    const controller = new AbortController()
    void request(signal => readStartupCapability(AbortSignal.any([signal, controller.signal]))).then(value => { if (!controller.signal.aborted) patch({ startup: value.startup }) }).catch(() => { if (!controller.signal.aborted) patch({ startup: 'unavailable', message: 'Study setup is unavailable. Check the local service and reload before starting.' }) })
    return () => controller.abort()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])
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
      if (current.current.uncertain || heartbeatBusy.current) return
      const epoch = generation.current
      const sent = stamp()
      heartbeatBusy.current = true
      void request(signal => heartbeatStudySession(active.handle, signal)).then(result => {
        if (!same(epoch, active)) return
        if (current.current.uncertain || !alive(current.current.active!)) { uncertain(); return }
        if (result.status === 'rejected') clear(failureMessage(result))
        else { const renewed = contact(active, result.lease, sent)
          if (alive(renewed)) patch({ active: renewed }); else uncertain() }
      }).catch(() => { if (same(epoch, active)) uncertain() }).finally(() => { if (same(epoch, active)) heartbeatBusy.current = false })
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
      selectedFile.current = null
      continuation.current = null
      if (current.current.active) dispose(current.current.active.handle)
    }
    // Lifetime listeners use the single current ref, never a captured snapshot.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])
  return { state, generate, retry, validate, navigate, openSource, openQuizSource, openCardSource, closeSource, requestQuiz, requestCards, cardAction, practiceAction, resultAction,
    update: (choices: Partial<Pick<StudyState, 'document' | 'language' | 'detail' | 'acknowledged'>>) => {
      if (current.current.active || busy.current) return
      patch({ ...choices, ...('document' in choices ? { acknowledged: false } : {}), message: current.current.startup === 'own-pdf' && !selectedFile.current ? current.current.message : '', recovery: null })
    },
    beginFileSelection: () => { if (!current.current.active && !busy.current) { pickerEpoch.current = generation.current; selectedFile.current = null; patch({ document: '', acknowledged: false }) } },
    selectFile: (file?: File) => {
      if (pickerEpoch.current !== generation.current || current.current.active || busy.current) return
      pickerEpoch.current = null
      selectedFile.current = null
      if (!file) return
      if (file.size > 10485760) { patch({ message: 'This PDF exceeds the 10 MiB limit. Choose a smaller PDF.', document: '', acknowledged: false }); return }
      if (!file.name.toLowerCase().endsWith('.pdf') || (file.type && file.type !== 'application/pdf') || file.size === 0 || file.size > 10485760) { patch({ message: 'Select a non-empty PDF up to 10 MiB. The service checks the actual PDF.', document: '', acknowledged: false }); return }
      selectedFile.current = file
      patch({ document: file.name, acknowledged: false, message: '', recovery: null })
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
