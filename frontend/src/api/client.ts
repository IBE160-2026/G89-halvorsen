import type {
  CreateSessionOutcome, CreateSessionRequest, EndSessionOutcome, HealthResponse,
  HeartbeatOutcome, ReadSessionOutcome, SummaryAttemptOutcome, QuizAttemptOutcome, FlashcardAttemptOutcome,
} from './types'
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
