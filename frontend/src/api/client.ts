import type {
  CreateSessionOutcome, CreateSessionRequest, EndSessionOutcome, HealthResponse,
  HeartbeatOutcome, ReadSessionOutcome, SummaryAttemptOutcome, QuizAttemptOutcome, FlashcardAttemptOutcome,
} from './types'
import type { StartupCapability, PreparationRegistration, PreparationRegistrationOutcome, PreparationControlOutcome, GenerationIntent } from './types'
import { validContract } from './validate'

export async function getHealth(signal?: AbortSignal): Promise<HealthResponse> {
  const response = await fetch('/api/health', { signal, credentials: 'same-origin' })
  if (!response.ok) throw new Error('Local health check unavailable')
  const value: unknown = await response.json()
  if (
    typeof value !== 'object' || value === null ||
    Object.keys(value).length !== 1 || !('status' in value) || value.status !== 'ok'
  ) throw new Error('Unexpected local health response')
  return { status: value.status }
}

// Every tab owns its handle in memory. These operations keep no identity, content,
// storage, timer or controller state and never retry. A future browser consumer
// must send its own 60-second heartbeat and revalidate with readStudySession after
// an uncertain wake before reusing content. On confirmed New session it must clear
// its handle/content/progress synchronously BEFORE awaiting endStudySession.
// Cancelling confirmation calls nothing; changing views does not end an attempt.
type StudyOutcome = CreateSessionOutcome | ReadSessionOutcome | HeartbeatOutcome |
  EndSessionOutcome | SummaryAttemptOutcome | QuizAttemptOutcome | FlashcardAttemptOutcome

async function studyRequest<T extends StudyOutcome>(
  path: string, method: 'GET' | 'POST', success: StudyOutcome['status'], handle?: string,
  body?: CreateSessionRequest | Record<string, never>, signal?: AbortSignal, contractName?: string,
): Promise<T> {
  const response = await fetch(`/api/study/${path}`, {
    method, credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer', signal,
    headers: {
      ...(handle === undefined ? {} : { 'X-Study-Session': handle }),
      ...(body === undefined ? {} : { 'Content-Type': 'application/json' }),
    },
    ...(body === undefined ? {} : { body: JSON.stringify(body) }),
  })
  const value: unknown = await response.json().catch(() => null)
  const contract = { created: 'CreateSessionOutcome', active: 'ReadSessionOutcome',
    renewed: 'HeartbeatOutcome', ended: 'EndSessionOutcome', loading: 'SummaryAttemptOutcome',
    rejected: '' }[success]
  if (!validContract(value, contractName ?? contract) ||
    ((value as StudyOutcome).status !== 'rejected' &&
      (!response.ok || (value as StudyOutcome).status !== success))) {
    throw new Error('Unexpected local study response')
  }
  return value as T
}

export function createStudySession(body: CreateSessionRequest, signal?: AbortSignal): Promise<CreateSessionOutcome> {
  return studyRequest('sessions', 'POST', 'created', undefined, body, signal)
}

export function readStudySession(handle: string, signal?: AbortSignal): Promise<ReadSessionOutcome> {
  return studyRequest('session', 'GET', 'active', handle, undefined, signal)
}

export function heartbeatStudySession(handle: string, signal?: AbortSignal): Promise<HeartbeatOutcome> {
  return studyRequest('heartbeat', 'POST', 'renewed', handle, {}, signal)
}

export function endStudySession(handle: string, signal?: AbortSignal): Promise<EndSessionOutcome> {
  return studyRequest('end', 'POST', 'ended', handle, {}, signal)
}

export function startSavedSummary(handle: string, signal?: AbortSignal): Promise<SummaryAttemptOutcome> {
  return studyRequest('summary', 'POST', 'loading', handle, {}, signal)
}

export function startSavedQuiz(handle: string, signal?: AbortSignal): Promise<QuizAttemptOutcome> {
  return studyRequest('quiz', 'POST', 'loading', handle, {}, signal, 'QuizAttemptOutcome')
}

export function startSavedFlashcards(handle: string, signal?: AbortSignal): Promise<FlashcardAttemptOutcome> {
  return studyRequest('flashcards', 'POST', 'loading', handle, {}, signal, 'FlashcardAttemptOutcome')
}

// These single-shot controls never replay an upload or a generation intent.
async function ownRequest<T>(path: string, method: 'GET' | 'POST' | 'PUT', contract: string,
  handle?: string, body?: PreparationRegistration | GenerationIntent | File | Record<string, never>, signal?: AbortSignal): Promise<T> {
  const raw = body instanceof File
  const response = await fetch(`/api/study/${path}`, { method, signal, credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer',
    headers: { ...(handle ? { 'X-Study-Session': handle } : {}), ...(body ? { 'Content-Type': raw ? 'application/pdf' : 'application/json' } : {}) },
    ...(body ? { body: raw ? body : JSON.stringify(body) } : {}) })
  const value: unknown = await response.json().catch(() => null)
  if (!validContract(value, contract) || (!response.ok && !['failed', 'rejected'].includes((value as { status?: string }).status ?? ''))) throw new Error('Unexpected local study response')
  return value as T
}
export const readStartupCapability = (signal?: AbortSignal) => ownRequest<StartupCapability>('capability', 'GET', 'StartupCapability', undefined, undefined, signal)
export const registerPreparation = (body: PreparationRegistration) => ownRequest<PreparationRegistrationOutcome>('preparations', 'POST', 'PreparationRegistrationOutcome', undefined, body)
export const uploadPreparation = (handle: string, attempt: string, file: File, signal: AbortSignal) => ownRequest<PreparationControlOutcome>(`preparations/${attempt}/pdf`, 'PUT', 'PreparationControlOutcome', handle, file, signal)
export const readPreparation = (handle: string, attempt: string, signal: AbortSignal) => ownRequest<PreparationControlOutcome>(`preparations/${attempt}`, 'GET', 'PreparationControlOutcome', handle, undefined, signal)
export const cancelPreparation = (handle: string, attempt: string, signal: AbortSignal) => ownRequest<PreparationControlOutcome>(`preparations/${attempt}/cancel`, 'POST', 'PreparationControlOutcome', handle, {}, signal)
export const startOwnFunction = (handle: string, kind: 'summary' | 'quiz' | 'flashcards', intent: GenerationIntent, signal: AbortSignal) => ownRequest<SummaryAttemptOutcome>(kind, 'POST', 'SummaryAttemptOutcome', handle, intent, signal)
