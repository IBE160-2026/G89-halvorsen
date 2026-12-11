import { expect, test as base } from '@playwright/test'
import AxeBuilder from '@axe-core/playwright'
import type { AcceptedFlashcards, AcceptedQuiz, AcceptedSummary, AcceptedSource } from '../src/api/types'
import { attempt, handle, hostile, lease, session, sourceSummary, summary } from './fixtures/study/synthetic'

import { execFileSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'

// Teardown has its own deadline even when the test body times out. The body also
// keeps its original finally cleanup; ending an owned handle is idempotent.
const test = base.extend<{ ownedSession: { handle?: string } }>({
  ownedSession: [async ({ request }, provideOwnedSession) => {
    const owned: { handle?: string } = {}
    try { await provideOwnedSession(owned) } finally {
      if (owned.handle) {
        const ended = await request.post('/api/study/end', { headers: { 'X-Study-Session': owned.handle }, data: {}, timeout: 5000 })
        expect(ended.ok()).toBeTruthy()
        expect(await ended.json()).toEqual({ status: 'ended' })
      }
    }
  }, { timeout: 10000 }],
})
const root = fileURLToPath(new URL('../../', import.meta.url))
// Reuse the production catalogue loaders and validators, never a second validator.
const approved: Record<string, { summary: AcceptedSummary; quiz: AcceptedQuiz; flashcards: AcceptedFlashcards }> = JSON.parse(execFileSync('uv', ['run', '--locked', 'python', '-c', `
import json
from backend.app.demo_assets import load_document, load_candidate
from backend.app.summary_validation import accept_summary
from backend.app.quiz_assets import load_quiz
from backend.app.flashcard_assets import load_flashcards
document = load_document()
print(json.dumps({f'{language}/{detail}': {
    'summary': accept_summary(load_candidate(language, detail), document.snapshot, file_name=document.manifest.file_name, language=language, detail=detail).model_dump(by_alias=True),
    'quiz': load_quiz(language, detail).root.quiz.model_dump(by_alias=True),
    'flashcards': load_flashcards(language, detail).root.flashcards.model_dump(by_alias=True)
} for language in ('nb', 'en') for detail in ('brief', 'detailed')}))
`], { cwd: root, encoding: 'utf8' }))
const snapshotBytes = readFileSync(new URL('../../demo/assets/pages.json', import.meta.url))
expect(createHash('sha256').update(snapshotBytes).digest('hex')).toBe('4183f358829cf667d9a3598cec01c96fcffac43409b5b4bdd1b320e90586f9aa')
const snapshot = JSON.parse(snapshotBytes.toString('utf8')) as { pages: { physicalPage: number; text: string; sourceEligible: boolean }[] }
async function assertSources(page: import('@playwright/test').Page, ids: string[], sources: AcceptedSource[]) {
  const refs = page.getByRole('dialog').locator('.source-reference')
  await expect(refs).toHaveCount(ids.length)
  for (const [i, id] of ids.entries()) {
    const source = sources.find(s => s.id === id)!
    const original = snapshot.pages.find(p => p.physicalPage === source.physicalPage)!
    expect(original.sourceEligible).toBe(true)
    expect(original.text).toContain(source.segments.map(s => s.text).join(''))
    expect(source.originalLanguage).toBe('nb')
    await expect(refs.nth(i).locator('.source-file')).toHaveText(`${source.fileName} · Physical page ${source.physicalPage}`)
    await expect(refs.nth(i).locator('blockquote')).toHaveAttribute('lang', source.originalLanguage)
    expect(await refs.nth(i).locator('.source-original-segment').allTextContents()).toEqual(source.segments.map(s => s.text))
    expect(await refs.nth(i).locator('mark').allTextContents()).toEqual(source.segments.filter(s => s.highlighted).map(s => s.text))
  }
}

async function start(page: import('@playwright/test').Page, language = 'en', detail = 'brief') {
  await page.goto('/')
  await page.getByLabel('Demo PDF', { exact: true }).selectOption('strategisk-ledelse-v2')
  await page.getByLabel('Study language', { exact: true }).selectOption(language)
  await page.getByLabel('Summary detail', { exact: true }).selectOption(detail)
  await page.getByRole('checkbox').check()
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
}
async function practiseQuiz(page: import('@playwright/test').Page, expected: AcceptedQuiz) {
  await page.getByRole('button', { name: 'Quiz', exact: true }).click()
  const response = page.waitForResponse(async res => res.url().endsWith('/api/study/session') && !!(await res.json()).session?.quiz)
  await page.getByRole('button', { name: 'Load saved Quiz', exact: true }).click()
  const quiz: AcceptedQuiz = (await (await response).json()).session.quiz
  expect(quiz).toEqual(expected)
  for (const [index, question] of quiz.questions.entries()) {
    await expect(page.locator('#quiz-question')).toHaveText(question.question)
    await expect(page.locator('.quiz-progress')).toHaveText(`Question ${index + 1} of ${quiz.actualCount}`)
    await expect(page.getByRole('button', { name: 'Confirm answer', exact: true })).toBeDisabled()
    const selected = index === 0 ? (question.correctOptionIndex + 1) % 4 : question.correctOptionIndex
    await page.getByRole('radio').nth(selected).check()
    await expect(page.locator('.quiz-feedback')).toHaveCount(0)
    await page.getByRole('button', { name: 'Confirm answer', exact: true }).click()
    await expect(page.getByRole('radio').nth(selected)).toBeDisabled()
    await expect(page.locator('.quiz-feedback h2')).toHaveText(index === 0 ? 'Incorrect' : 'Correct')
    if (index === 0) {
      await expect(page.locator('.quiz-feedback')).toContainText(question.explanation)
      await expect(page.locator('.quiz-feedback')).toContainText(question.options[question.correctOptionIndex])
    }
    const source = page.getByRole('button', { name: 'View source', exact: true })
    await source.click()
    await assertSources(page, question.sourceIds, quiz.sources)
    await page.keyboard.press('Escape')
    await expect(source).toBeFocused()
    if (index < quiz.actualCount - 1) await page.getByRole('button', { name: 'Next question', exact: true }).click()
  }
  await page.getByRole('button', { name: 'See results', exact: true }).click()
  const score = `${quiz.actualCount - 1}/${quiz.actualCount} correct · ${Math.round(100 * (quiz.actualCount - 1) / quiz.actualCount)}%`
  await expect(page.locator('.quiz-score')).toHaveText(score)
  await expect(page.locator('.quiz-wrong-list li')).toHaveCount(1)
  await page.locator('.quiz-wrong-list button').click()
  await expect(page.locator('#quiz-question')).toHaveText(quiz.questions[0].question)
  await expect(page.locator('.quiz-review-label')).toContainText(score)
  await page.getByRole('link', { name: 'Home', exact: true }).click()
  await page.getByRole('button', { name: 'Continue studying' }).click()
  await expect(page.locator('.quiz-review-label')).toContainText(score)
  await page.getByRole('button', { name: 'Back to results', exact: true }).click()
  await page.getByRole('button', { name: 'Restart same Quiz', exact: true }).click()
  await expect(page.locator('#quiz-question')).toHaveText(quiz.questions[0].question)
  await expect(page.getByRole('radio', { checked: true })).toHaveCount(0)
  await expect(page.locator('.quiz-feedback, .quiz-results')).toHaveCount(0)
  await page.getByRole('radio').nth(2).check()
}
for (const language of ['nb', 'en']) for (const detail of ['brief', 'detailed']) for (const order of ['cards-first', 'quiz-first']) {
  test(`real cards ${language}/${detail}/${order}: recall sources resume end and same set`, async ({ page, request, ownedSession }) => {
    let realHandle: string | undefined, bundle: AcceptedFlashcards | undefined, calls = 0, quizCalls = 0, summaryCalls = 0, ends = 0
    page.on('response', async response => { if (response.url().endsWith('/api/study/sessions')) ownedSession.handle = realHandle = (await response.json()).sessionHandle })
    page.on('request', req => { if (req.url().endsWith('/api/study/flashcards')) calls++; if (req.url().endsWith('/api/study/quiz')) quizCalls++; if (req.url().endsWith('/api/study/summary')) summaryCalls++; if (req.url().endsWith('/api/study/end')) ends++ })
    const nonControlRequests: string[] = []
    let interacting = false
    page.on('request', req => {
      const url = new URL(req.url())
      const allowed = ['/api/study/capability', '/api/health', '/api/study/sessions', '/api/study/summary', '/api/study/quiz', '/api/study/flashcards', '/api/study/session', '/api/study/heartbeat', '/api/study/end']
      if (interacting && !allowed.includes(url.pathname)) nonControlRequests.push(`${req.method()} ${url.pathname}`)
      if (interacting && url.origin !== new URL(page.url()).origin && !['about:', 'data:'].includes(url.protocol)) nonControlRequests.push('nonlocal-request')
    })
    try {
      const summaryResponse = page.waitForResponse(async res => res.url().endsWith('/api/study/session') && !!(await res.json()).session?.summary)
      await start(page, language, detail)
      interacting = true
      const selected = approved[`${language}/${detail}`]
      const acceptedSummary: AcceptedSummary = (await (await summaryResponse).json()).session.summary
      expect(acceptedSummary).toEqual(selected.summary)
      expect([acceptedSummary.language, acceptedSummary.detail]).toEqual([language, detail])
      await expect(page.locator('.summary-card')).toHaveAttribute('lang', language)
      await expect(page.locator('.summary-card .document-info')).toContainText(detail === 'brief' ? 'Brief' : 'Detailed')
      const originalSummary = await page.locator('.summary-card').textContent()
      const explanations = acceptedSummary.blocks.flatMap(block => block.type === 'prose' ? [block] : block.type === 'list' ? block.items : [])
      for (const [i, explanation] of explanations.entries()) {
        await page.getByRole('button', { name: `View source for explanation ${i + 1}`, exact: true }).click()
        await assertSources(page, explanation.sourceIds, acceptedSummary.sources)
        await page.keyboard.press('Escape')
      }
      if (order === 'quiz-first') await practiseQuiz(page, selected.quiz)
      await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
      expect(calls).toBe(0)
      const response = page.waitForResponse(async res => res.url().endsWith('/api/study/session') && !!(await res.json()).session?.flashcards)
      await page.getByRole('button', { name: 'Load saved Flashcards' }).click()
      bundle = (await (await response).json()).session.flashcards
      expect(bundle).toEqual(selected.flashcards)
      expect(bundle!.language).toBe(language)
      for (let index = 0; index < bundle!.actualCount; index++) {
        await expect(page.locator('.card-progress')).toHaveText(`Card ${index + 1} of ${bundle!.actualCount} · Front`)
        await expect(page.locator('#card-prompt')).toHaveText(bundle!.cards[index].front)
        if (index === 0) await expect(page.getByRole('button', { name: 'Previous card' })).toBeDisabled()
        else await expect(page.getByRole('button', { name: 'Previous card' })).toBeEnabled()
        await expect(page.locator('.card-answer')).toHaveCount(0)
        await expect(page.getByRole('button', { name: 'View source', exact: true })).toHaveCount(0)
        if (index > 0) await expect(page.locator('#card-prompt')).toBeFocused()
        await page.getByRole('button', { name: 'Reveal answer' }).focus()
        await expect(page.getByRole('button', { name: 'Reveal answer' })).toBeFocused()
        await page.keyboard.press('Enter')
        await expect(page.locator('.card-answer')).toHaveText(bundle!.cards[index].answer.text)
        await expect(page.locator('#card-answer')).toBeFocused()
        const source = page.getByRole('button', { name: 'View source', exact: true })
        await source.click()
        await assertSources(page, bundle!.cards[index].answer.sourceIds, bundle!.sources)
        await page.keyboard.press('Escape')
        await expect(source).toBeFocused()
        await expect(page.locator('.card-answer')).toBeVisible()
        if (index === 1) {
          await page.getByRole('button', { name: 'Previous card' }).click()
          await expect(page.locator('.card-progress')).toHaveText(`Card 1 of ${bundle!.actualCount} · Front`)
          await expect(page.locator('#card-prompt')).toHaveText(bundle!.cards[0].front)
          await expect(page.locator('#card-prompt')).toBeFocused()
          await expect(page.locator('.card-answer')).toHaveCount(0)
          await expect(page.getByRole('button', { name: 'View source', exact: true })).toHaveCount(0)
          await expect(page.getByRole('button', { name: 'Previous card' })).toBeDisabled()
          await page.getByRole('button', { name: 'Next card' }).click()
          await expect(page.locator('#card-prompt')).toHaveText(bundle!.cards[1].front)
          await expect(page.locator('.card-answer')).toHaveCount(0)
          await page.getByRole('link', { name: 'Home', exact: true }).click()
          await page.getByRole('button', { name: 'Continue studying' }).click()
          await expect(page.locator('.card-progress')).toHaveText(`Card 2 of ${bundle!.actualCount} · Front`)
          await page.getByRole('button', { name: 'New session', exact: true }).click()
          await page.getByRole('button', { name: 'Cancel', exact: true }).click()
          await expect(page.locator('.card-progress')).toContainText('Card 2')
        }
        if (index < bundle!.actualCount - 1) await page.getByRole('button', { name: 'Next card' }).click()
      }
      await page.getByRole('button', { name: 'Finish cards' }).click()
      await expect(page.getByRole('region', { name: 'Cards completed' })).toContainText(`${bundle!.actualCount} cards`)
      await page.getByRole('button', { name: 'Back to last card' }).click()
      await expect(page.locator('.card-progress')).toContainText(`Card ${bundle!.actualCount} of ${bundle!.actualCount} · Front`)
      await page.getByRole('button', { name: 'Finish cards' }).click()
      await page.getByRole('button', { name: 'Restart the same cards' }).click()
      await expect(page.locator('.card-progress')).toContainText(`Card 1 of ${bundle!.actualCount} · Front`)
      await page.getByRole('button', { name: 'Quiz', exact: true }).click()
      if (order === 'quiz-first') await expect(page.getByRole('radio').nth(2)).toBeChecked()
      else await practiseQuiz(page, selected.quiz)
      await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
      await expect(page.locator('.card-progress')).toHaveText(`Card 1 of ${bundle!.actualCount} · Front`)
      await expect(page.locator('#card-prompt')).toHaveText(bundle!.cards[0].front)
      await expect(page.locator('.card-answer')).toHaveCount(0)
      await expect(page.getByRole('button', { name: 'View source', exact: true })).toHaveCount(0)
      await page.getByRole('button', { name: 'Summary', exact: true }).click()
      await expect(page.locator('.summary-card')).toHaveText(originalSummary)
      await page.getByRole('button', { name: 'Quiz', exact: true }).click()
      await expect(page.getByRole('radio').nth(2)).toBeChecked()
      await page.getByRole('button', { name: 'New session', exact: true }).click()
      await page.getByRole('button', { name: 'Cancel', exact: true }).click()
      await expect(page.getByRole('radio').nth(2)).toBeChecked()
      await page.getByRole('button', { name: 'New session', exact: true }).click()
      const ending = page.waitForResponse(res => res.url().endsWith('/api/study/end'))
      await page.getByRole('button', { name: 'Start new session', exact: true }).click()
      const ended = await ending
      expect(ended.ok()).toBeTruthy()
      expect(await ended.json()).toEqual({ status: 'ended' })
      const oldSession = await request.get('/api/study/session', { headers: { 'X-Study-Session': realHandle! } })
      expect(await oldSession.json()).toEqual({ status: 'rejected', code: 'unavailable' })
      await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeVisible()
      await expect(page.getByRole('checkbox')).not.toBeChecked()
      await expect(page.getByRole('button', { name: 'Quiz', exact: true })).toBeDisabled()
      await expect.poll(() => ends).toBe(1)
      expect([summaryCalls, quizCalls, calls]).toEqual([1, 1, 1])
      expect(nonControlRequests).toEqual([])
    } finally { if (realHandle) await request.post('/api/study/end', { headers: { 'X-Study-Session': realHandle }, data: {} }) }
  })
}
for (const count of [1, 2]) test(`synthetic ${count}-card hostile text mobile keyboard and accessibility`, async ({ page }) => {
  const sources = sourceSummary().sources
  const cards: AcceptedFlashcards = { version: 1, id: 'synthetic-cards', documentId: 'strategisk-ledelse-v2', language: 'en', actualCount: count,
    cards: Array.from({ length: count }, (_, i) => ({ id: `card-${i}`, front: hostile, answer: { text: hostile, sourceIds: sources.map(s => s.id) } })), sources,
    notices: [{ code: 'reduced-set', text: 'Synthetic reduced cards. No factual acceptance.' }] }
  let loaded = false
  await page.route('**/api/study/**', async route => {
    const path = new URL(route.request().url()).pathname.split('/').pop()
    const json = path === 'capability' ? { startup: 'saved' } : path === 'sessions' ? { status: 'created', sessionHandle: handle, session: session() }
      : path === 'summary' ? { status: 'loading', attemptId: attempt, lease }
      : path === 'flashcards' ? (loaded = true, { status: 'loading', attemptId: 'f'.repeat(43), lease })
      : path === 'session' ? { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(), ...(loaded ? { flashcardAttempt: { id: 'f'.repeat(43), status: 'accepted', code: null }, flashcards: cards } : {}) }) }
      : path === 'heartbeat' ? { status: 'renewed', lease } : { status: 'ended' }
    await route.fulfill({ json })
  })
  await start(page)
  await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
  await page.getByRole('button', { name: 'Load saved Flashcards' }).click()
  await page.emulateMedia({ reducedMotion: 'reduce' })
  for (const width of [1280, 540, 390, 320]) {
    await page.setViewportSize({ width, height: 844 })
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy()
  }
  await expect(page.locator('.flashcard-face img')).toHaveCount(0)
  await expect(page.locator('.flashcard-face a')).toHaveCount(0)
  await expect(page.getByRole('button', { name: 'Previous card' })).toBeDisabled()
  await page.getByRole('button', { name: 'Reveal answer' }).focus()
  await page.keyboard.press('Space')
  await expect(page.locator('.card-answer')).toHaveText(hostile)
  await expect(page.getByRole('button', { name: 'View source', exact: true })).toHaveCSS('text-align', 'center')
  await page.getByRole('button', { name: 'View source', exact: true }).click()
  await expect(page.getByRole('dialog').locator('.source-reference')).toHaveCount(3)
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
  await page.getByRole('button', { name: 'Close', exact: true }).click()
  await expect(page.getByRole('button', { name: 'View source', exact: true })).toBeFocused()
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
})

const cardAttempt = 'f'.repeat(43)
function syntheticCards(): AcceptedFlashcards {
  const sources = sourceSummary().sources
  return { version: 1, id: 'synthetic-cards', documentId: 'strategisk-ledelse-v2', language: 'en', actualCount: 2,
    cards: [0, 1].map(i => ({ id: `card-${i}`, front: `Owned prompt ${i}`, answer: { text: `Owned answer ${i}`, sourceIds: sources.map(s => s.id) } })), sources,
    notices: [{ code: 'reduced-set', text: 'Synthetic reduced cards. No factual acceptance.' }] }
}
async function cardFixture(page: import('@playwright/test').Page, read?: (route: import('@playwright/test').Route) => Promise<void>, admit?: (route: import('@playwright/test').Route) => Promise<void>) {
  let requested = false
  const calls = { cards: 0, ends: 0 }
  await page.route('**/api/study/**', async route => {
    const path = new URL(route.request().url()).pathname.split('/').pop()
    if (path === 'capability') await route.fulfill({ json: { startup: 'saved' } })
    else if (path === 'sessions') await route.fulfill({ json: { status: 'created', sessionHandle: handle, session: session() } })
    else if (path === 'summary') await route.fulfill({ json: { status: 'loading', attemptId: attempt, lease } })
    else if (path === 'flashcards') {
      requested = true; calls.cards++
      if (admit) await admit(route)
      else await route.fulfill({ json: { status: 'loading', attemptId: cardAttempt, lease } })
    } else if (path === 'session') {
      if (requested && read) await read(route)
      else await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
        ...(requested ? { flashcardAttempt: { id: cardAttempt, status: 'accepted', code: null }, flashcards: syntheticCards() } : {}) }) } })
    } else if (path === 'end') { calls.ends++; await route.fulfill({ json: { status: 'ended' } }) }
    else await route.fulfill({ json: { status: 'renewed', lease } })
  })
  return calls
}
async function openCards(page: import('@playwright/test').Page) {
  await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
  await page.getByRole('button', { name: 'Load saved Flashcards' }).click()
}
async function retainCard(page: import('@playwright/test').Page, name: string, key: string) {
  await page.getByRole('button', { name, exact: true }).evaluate((element, key) => {
    const prop = Object.keys(element).find(k => k.startsWith('__reactProps$'))!
    const props = (element as unknown as Record<string, { onClick: (event: { currentTarget: Element }) => void }>)[prop]
    ;(window as unknown as Record<string, unknown>)[key] = () => props.onClick({ currentTarget: element })
  }, key)
}
async function replayCard(page: import('@playwright/test').Page, ...keys: string[]) {
  await page.evaluate(names => { for (const name of names) (window as unknown as Record<string, () => void>)[name]() }, keys)
}
test('synthetic stale display/round callbacks and repeated clicks cannot reveal or navigate', async ({ page }) => {
  const calls = await cardFixture(page)
  await start(page); await openCards(page)
  await retainCard(page, 'Reveal answer', 'oldReveal')
  await retainCard(page, 'Next card', 'oldNext')
  await replayCard(page, 'oldReveal', 'oldReveal')
  await expect(page.locator('.card-answer')).toBeVisible()
  await retainCard(page, 'View source', 'oldSource')
  await page.getByRole('button', { name: 'Summary', exact: true }).click()
  await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
  await replayCard(page, 'oldReveal', 'oldNext', 'oldSource')
  await expect(page.locator('.card-progress')).toHaveText('Card 1 of 2 · Front')
  await expect(page.getByRole('dialog')).toHaveCount(0)
  await page.getByRole('button', { name: 'Next card' }).click()
  await retainCard(page, 'Finish cards', 'oldFinish')
  await replayCard(page, 'oldFinish', 'oldFinish')
  await retainCard(page, 'Restart the same cards', 'oldRestart')
  await replayCard(page, 'oldRestart', 'oldRestart', 'oldFinish', 'oldReveal', 'oldNext', 'oldSource')
  await expect(page.locator('.card-progress')).toHaveText('Card 1 of 2 · Front')
  expect(calls.cards).toBe(1)
})
for (const leaving of ['home', 'end']) test(`synthetic pending cards survive navigation to ${leaving} without revival/focus theft`, async ({ page }) => {
  let release: (() => void) | undefined
  const calls = await cardFixture(page, async route => {
    await new Promise<void>(resolve => { release = resolve })
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(), flashcardAttempt: { id: cardAttempt, status: 'accepted', code: null }, flashcards: syntheticCards() }) } }).catch(() => {})
  })
  await start(page); await openCards(page)
  await expect.poll(() => !!release).toBeTruthy()
  if (leaving === 'home') {
    await page.getByRole('link', { name: 'Home', exact: true }).click()
    await page.getByRole('button', { name: 'Continue studying' }).focus()
  } else {
    await page.getByRole('button', { name: 'New session', exact: true }).click()
    await page.getByRole('button', { name: 'Start new session' }).click()
  }
  release!()
  if (leaving === 'home') {
    await expect(page.getByRole('button', { name: 'Continue studying' })).toBeFocused()
    await page.getByRole('button', { name: 'Continue studying' }).click()
    await expect(page.locator('.card-progress')).toHaveText('Card 1 of 2 · Front')
  } else {
    await expect.poll(() => calls.ends).toBe(1)
    await expect(page.getByRole('button', { name: 'Flashcards', exact: true })).toBeDisabled()
  }
  expect(calls.cards).toBe(1)
})
for (const bad of ['malformed', 'wrong-attempt', 'wrong-language', 'zero', 'bad-source', 'blank']) test(`synthetic invalid cards ${bad} retain Summary and require recovery`, async ({ page }) => {
  const cards = syntheticCards()
  if (bad === 'wrong-language') cards.language = 'nb'
  if (bad === 'zero') { cards.cards = []; cards.actualCount = 0 }
  if (bad === 'bad-source') cards.cards[0].answer.sourceIds = ['missing']
  if (bad === 'blank') cards.cards[0].front = '  '
  if (bad === 'malformed') (cards.cards[0] as unknown as { answer: unknown }).answer = []
  await cardFixture(page, async route => route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(), flashcardAttempt: { id: bad === 'wrong-attempt' ? 'z'.repeat(43) : cardAttempt, status: 'accepted', code: null }, flashcards: cards }) } }))
  await start(page); await openCards(page)
  await expect(page.locator('.study-status')).toContainText('local Flashcards request failed')
  await expect(page.locator('.card-progress')).toHaveCount(0)
  await page.getByRole('button', { name: 'Summary', exact: true }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
})
test('synthetic lost acknowledgement manual retry, wake and reload retain no stale cards', async ({ page }) => {
  let first = true
  const calls = await cardFixture(page, undefined, async route => {
    if (first) { first = false; await route.abort() }
    else await route.fulfill({ json: { status: 'loading', attemptId: cardAttempt, lease } })
  })
  await start(page); await openCards(page)
  await expect(page.getByRole('button', { name: 'Try again' })).toBeVisible()
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('.card-progress')).toHaveCount(0)
  await page.getByRole('button', { name: 'Try again' }).click()
  await expect(page.locator('.card-progress')).toHaveText('Card 1 of 2 · Front')
  expect(calls.cards).toBe(2)
  await page.getByRole('button', { name: 'Next card' }).click()
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('.card-progress')).toHaveText('Card 2 of 2 · Front')
  await page.reload()
  await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeVisible()
  await expect(page.getByRole('button', { name: 'Flashcards', exact: true })).toBeDisabled()
})

test('synthetic elapsed card lease clears synchronously before stale reveal and cannot revive', async ({ page }) => {
  let expired = false
  await cardFixture(page, async route => route.fulfill({ json: expired ? { status: 'rejected', code: 'unavailable' }
    : { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(), flashcardAttempt: { id: cardAttempt, status: 'accepted', code: null }, flashcards: syntheticCards() }) } }))
  await page.clock.install()
  await start(page); await openCards(page)
  await retainCard(page, 'Reveal answer', 'expiredReveal')
  expired = true
  await page.clock.setSystemTime(new Date(Date.now() + 1800001))
  await replayCard(page, 'expiredReveal')
  await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeVisible()
  await replayCard(page, 'expiredReveal')
  await expect(page.locator('.card-answer')).toHaveCount(0)
})

test('synthetic concurrent Quiz and cards completion preserves Quiz source inspection and focus', async ({ page }) => {
  let cardsRequested = false, quizRequested = false, held = false, release: (() => void) | undefined
  const cards = syntheticCards(), sources = cards.sources
  const quiz = { version: 1, id: 'owned-quiz', documentId: 'strategisk-ledelse-v2', language: 'en', actualCount: 1,
    questions: [{ id: 'question-1', question: 'Owned question', options: ['One', 'Two', 'Three', 'Four'], correctOptionIndex: 0, explanation: 'Owned explanation', sourceIds: sources.map(s => s.id) }], sources,
    notices: [{ code: 'reduced-set', text: 'Owned one-question fixture' }] }
  await page.route('**/api/study/**', async route => {
    const path = new URL(route.request().url()).pathname.split('/').pop()
    if (path === 'capability') await route.fulfill({ json: { startup: 'saved' } })
    else if (path === 'sessions') await route.fulfill({ json: { status: 'created', sessionHandle: handle, session: session() } })
    else if (path === 'summary') await route.fulfill({ json: { status: 'loading', attemptId: attempt, lease } })
    else if (path === 'flashcards') { cardsRequested = true; await route.fulfill({ json: { status: 'loading', attemptId: cardAttempt, lease } }) }
    else if (path === 'quiz') { quizRequested = true; await route.fulfill({ json: { status: 'loading', attemptId: 'q'.repeat(43), lease } }) }
    else if (path === 'session') {
      if (cardsRequested && !held) { held = true; await new Promise<void>(resolve => { release = resolve }) }
      await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
        ...(cardsRequested ? { flashcardAttempt: { id: cardAttempt, status: 'accepted', code: null }, flashcards: cards } : {}),
        ...(quizRequested ? { quizAttempt: { id: 'q'.repeat(43), status: 'accepted', code: null }, quiz } : {}) }) } })
    } else await route.fulfill({ json: path === 'end' ? { status: 'ended' } : { status: 'renewed', lease } })
  })
  await start(page); await openCards(page)
  await expect.poll(() => !!release).toBeTruthy()
  await page.getByRole('button', { name: 'Quiz', exact: true }).click()
  await page.getByRole('button', { name: 'Load saved Quiz' }).click()
  await page.getByRole('radio').nth(0).check()
  await page.getByRole('button', { name: 'Confirm answer' }).click()
  await page.getByRole('button', { name: 'View source', exact: true }).click()
  release!()
  await expect(page.getByRole('dialog')).toBeVisible()
  await expect(page.getByRole('button', { name: 'Close', exact: true })).toBeFocused()
  await page.keyboard.press('Escape')
  await expect(page.getByRole('radio').nth(0)).toBeChecked()
  await expect(page.getByRole('radio').nth(0)).toBeDisabled()
  await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
  await expect(page.locator('.card-progress')).toHaveText('Card 1 of 2 · Front')
})

for (const outcome of ['accepted', 'saved-invalid', 'saved-unavailable', 'operation-failed'] as const) test(`synthetic timed-out cards then wake ${outcome} reconciles recovery`, async ({ page }) => {
  let wake = false, release: (() => void) | undefined
  await page.clock.install()
  await cardFixture(page, async route => {
    if (!wake) await new Promise<void>(resolve => { release = resolve })
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
      flashcardAttempt: { id: cardAttempt, status: outcome === 'accepted' ? 'accepted' : 'rejected', code: outcome === 'accepted' ? null : outcome },
      flashcards: outcome === 'accepted' ? syntheticCards() : null }) } }).catch(() => {})
  })
  await start(page); await openCards(page)
  await expect.poll(() => !!release).toBeTruthy()
  await page.clock.runFor(10000)
  await expect(page.getByRole('button', { name: 'Try again' })).toBeVisible()
  wake = true
  release!()
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await page.getByRole('button', { name: 'Check session' }).click()
  if (outcome === 'accepted') {
    await expect(page.locator('.card-progress')).toHaveText('Card 1 of 2 · Front')
    await expect(page.locator('#card-prompt')).toBeFocused()
    await expect(page.locator('.study-status')).toHaveCount(0)
    await expect(page.getByRole('button', { name: 'Try again' })).toHaveCount(0)
  } else {
    await expect(page.locator('.card-progress')).toHaveCount(0)
    await expect(page.locator('.study-status')).toContainText(outcome === 'operation-failed' ? 'operation failed' : 'unavailable or invalid')
    await expect(page.getByRole('button', { name: 'Try again' })).toHaveCount(outcome === 'operation-failed' ? 1 : 0)
  }
})

test('synthetic uncertainty permanently invalidates captured card actions and restores current focus', async ({ page }) => {
  await cardFixture(page)
  await start(page); await openCards(page)
  await retainCard(page, 'Reveal answer', 'beforeWakeReveal')
  await retainCard(page, 'Next card', 'beforeWakeNext')
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await replayCard(page, 'beforeWakeReveal', 'beforeWakeNext')
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('#card-prompt')).toBeFocused()
  await replayCard(page, 'beforeWakeReveal', 'beforeWakeNext')
  await expect(page.locator('.card-progress')).toHaveText('Card 1 of 2 · Front')
  await page.getByRole('button', { name: 'Reveal answer' }).click()
  await expect(page.locator('#card-answer')).toBeFocused()
  await retainCard(page, 'View source', 'beforeWakeSource')
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await replayCard(page, 'beforeWakeSource')
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('#card-answer')).toBeFocused()
  await replayCard(page, 'beforeWakeSource')
  await expect(page.getByRole('dialog')).toHaveCount(0)
})

test('synthetic expired source action immediately withholds revealed answer and validates', async ({ page }) => {
  let expired = false
  await cardFixture(page, async route => route.fulfill({ json: expired ? { status: 'rejected', code: 'unavailable' }
    : { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(), flashcardAttempt: { id: cardAttempt, status: 'accepted', code: null }, flashcards: syntheticCards() }) } }))
  await page.clock.install()
  await start(page); await openCards(page)
  await page.getByRole('button', { name: 'Reveal answer' }).click()
  await retainCard(page, 'View source', 'expiredSource')
  expired = true
  await page.clock.setSystemTime(new Date(Date.now() + 1800001))
  await replayCard(page, 'expiredSource')
  await expect(page.locator('.card-answer')).toHaveCount(0)
  await expect(page.getByRole('dialog')).toHaveCount(0)
  await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeVisible()
})

test('synthetic initial Summary pending disables Continue except for last Flashcards destination', async ({ page }) => {
  let release: (() => void) | undefined, held = false
  await cardFixture(page)
  await page.route('**/api/study/session', async route => {
    if (!held) { held = true; await new Promise<void>(resolve => { release = resolve }) }
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'loading' } }) } }).catch(() => {})
  })
  await page.goto('/')
  await page.getByLabel('Demo PDF', { exact: true }).selectOption('strategisk-ledelse-v2')
  await page.getByLabel('Study language', { exact: true }).selectOption('en')
  await page.getByLabel('Summary detail', { exact: true }).selectOption('brief')
  await page.getByRole('checkbox').check()
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect.poll(() => !!release).toBeTruthy()
  await expect(page.getByRole('button', { name: 'Continue studying' })).toBeDisabled()
  await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
  await page.getByRole('link', { name: 'Home', exact: true }).click()
  await expect(page.getByRole('button', { name: 'Continue studying' })).toBeEnabled()
  await page.getByRole('button', { name: 'Continue studying' }).click()
  await expect(page.getByRole('button', { name: 'Load saved Flashcards' })).toBeVisible()
  release!()
})

test('synthetic Quiz locks/results/review position survive card completion and restart', async ({ page }) => {
  let quizRequested = false
  const cards = syntheticCards(), sources = cards.sources
  const quiz = { version: 1, id: 'owned-quiz', documentId: 'strategisk-ledelse-v2', language: 'en', actualCount: 2,
    questions: [0, 1].map(i => ({ id: `question-${i}`, question: `Owned question ${i}`, options: ['One', 'Two', 'Three', 'Four'], correctOptionIndex: 0, explanation: `Owned explanation ${i}`, sourceIds: sources.map(s => s.id) })), sources,
    notices: [{ code: 'reduced-set', text: 'Owned reduced fixture' }] }
  const calls = await cardFixture(page)
  await page.route('**/api/study/quiz', async route => { quizRequested = true; await route.fulfill({ json: { status: 'loading', attemptId: 'q'.repeat(43), lease } }) })
  await page.route('**/api/study/session', async route => route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
    ...(quizRequested ? { quizAttempt: { id: 'q'.repeat(43), status: 'accepted', code: null }, quiz } : {}),
    ...(calls.cards ? { flashcardAttempt: { id: cardAttempt, status: 'accepted', code: null }, flashcards: cards } : {}) }) } }))
  await start(page)
  await page.getByRole('button', { name: 'Quiz', exact: true }).click()
  await page.getByRole('button', { name: 'Load saved Quiz' }).click()
  await page.getByRole('radio').nth(1).check()
  await page.getByRole('button', { name: 'Confirm answer' }).click()
  const practiseCards = async (load = false) => {
    await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
    if (load) await page.getByRole('button', { name: 'Load saved Flashcards' }).click()
    await page.getByRole('button', { name: 'Next card' }).click()
    await page.getByRole('button', { name: 'Finish cards' }).click()
    await expect(page.locator('#card-end')).toBeFocused()
    await page.getByRole('button', { name: 'Restart the same cards' }).click()
    await expect(page.locator('#card-prompt')).toBeFocused()
    await page.getByRole('button', { name: 'Quiz', exact: true }).click()
  }
  await practiseCards(true)
  await expect(page.getByRole('radio').nth(1)).toBeChecked()
  await expect(page.getByRole('radio').nth(1)).toBeDisabled()
  await expect(page.locator('.quiz-feedback h2')).toHaveText('Incorrect')
  await page.getByRole('button', { name: 'Next question' }).click()
  await page.getByRole('radio').nth(0).check()
  await page.getByRole('button', { name: 'Confirm answer' }).click()
  await page.getByRole('button', { name: 'See results' }).click()
  const score = await page.locator('.quiz-score').innerText()
  await practiseCards()
  await expect(page.locator('.quiz-score')).toHaveText(score)
  await page.getByRole('button', { name: 'Review all answers' }).click()
  await page.getByRole('button', { name: 'Next question' }).click()
  await practiseCards()
  await expect(page.locator('.quiz-progress')).toHaveText('Question 2 of 2')
  await expect(page.getByRole('radio').nth(0)).toBeChecked()
  await expect(page.getByRole('radio').nth(0)).toBeDisabled()
  await expect(page.locator('.quiz-feedback')).toContainText('Owned explanation 1')
  await page.getByRole('button', { name: 'Back to results' }).click()
  await expect(page.locator('.quiz-score')).toHaveText(score)
  expect(calls.cards).toBe(1)
})

test('synthetic enlarged long-text fronts backs source-return and end reflow at 320px', async ({ page }) => {
  const cards = syntheticCards()
  cards.cards.forEach(card => { card.front = `${hostile} ${'LongFront'.repeat(60)}`; card.answer.text = `${hostile} ${'LongAnswer'.repeat(140)}` })
  await cardFixture(page, async route => route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(), flashcardAttempt: { id: cardAttempt, status: 'accepted', code: null }, flashcards: cards }) } }))
  await start(page); await openCards(page)
  await page.setViewportSize({ width: 320, height: 844 })
  await page.evaluate(() => { document.documentElement.style.fontSize = '200%' })
  const fits = async () => expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy()
  await fits()
  await expect(page.locator('#card-prompt')).toHaveText(cards.cards[0].front)
  await page.getByRole('button', { name: 'Reveal answer' }).focus()
  await page.keyboard.press('Enter')
  await expect(page.locator('#card-answer')).toBeFocused()
  await fits()
  await page.getByRole('button', { name: 'View source', exact: true }).click()
  await fits()
  await page.keyboard.press('Escape')
  await expect(page.getByRole('button', { name: 'View source', exact: true })).toBeFocused()
  await expect(page.locator('.card-answer')).toHaveText(cards.cards[0].answer.text)
  await fits()
  await page.getByRole('button', { name: 'Next card' }).click()
  await expect(page.locator('#card-prompt')).toBeFocused()
  await fits()
  await page.getByRole('button', { name: 'Finish cards' }).click()
  await expect(page.locator('#card-end')).toBeFocused()
  await fits()
  await page.getByRole('button', { name: 'Back to last card' }).click()
  await expect(page.locator('#card-prompt')).toHaveText(cards.cards[1].front)
  await fits()
})
