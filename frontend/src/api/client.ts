import type { HealthResponse } from './types'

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
