import { expect, test, type Page, type Route } from '@playwright/test'
import AxeBuilder from '@axe-core/playwright'
import type { AcceptedQuiz } from '../src/api/types'
import { attempt, handle, hostile, lease, session, sourceSummary, summary } from './fixtures/study/synthetic'

const quizAttempt = 'q'.repeat(43)
// Owned synthetic reduced/multiple-source/hostile fixture; never demo acceptance.
function quiz(): AcceptedQuiz {
  const sources = sourceSummary().sources
  return { version: 1, id: 'synthetic-quiz', documentId: 'strategisk-ledelse-v2', language: 'en', actualCount: 2,
    questions: [0, 1].map(index => ({ id: `question-${index + 1}`, question: `Synthetic question ${index + 1}: ${hostile}`,
      options: ['Synthetic correct', 'Synthetic incorrect', 'Synthetic third', 'Synthetic fourth'], correctOptionIndex: 0,
      explanation: `Synthetic explanation ${hostile}`, sourceIds: sources.map(source => source.id) })), sources,
    notices: [{ code: 'reduced-set', text: 'Synthetic reduced set: two questions.' }] }
}
async function start(page: Page, language = 'en', detail = 'brief') {
  await page.goto('/')
  await page.getByLabel('Demo PDF', { exact: true }).selectOption('strategisk-ledelse-v2')
  await page.getByLabel('Study language', { exact: true }).selectOption(language)
  await page.getByLabel('Summary detail', { exact: true }).selectOption(detail)
  await page.getByRole('checkbox').check()
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
}
async function fixture(page: Page, readQuiz?: (route: Route) => Promise<void>) {
  let requested = false
  const calls = { quiz: 0, admissions: 0, read: 0, end: 0 }
  await page.route('**/api/study/**', async route => {
    const path = new URL(route.request().url()).pathname.split('/').pop()
    if (path === 'capability') await route.fulfill({ json: { startup: 'saved' } })
    else if (path === 'sessions') await route.fulfill({ json: { status: 'created', sessionHandle: handle, session: session() } })
    else if (path === 'summary') await route.fulfill({ json: { status: 'loading', attemptId: attempt, lease } })
    else if (path === 'quiz') { calls.quiz++; if (!requested) calls.admissions++; requested = true; await route.fulfill({ json: { status: 'loading', attemptId: quizAttempt, lease } }) }
    else if (path === 'session') {
      calls.read++
      if (requested && readQuiz) await readQuiz(route)
      else await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
        ...(requested ? { quizAttempt: { id: quizAttempt, status: 'accepted', code: null }, quiz: quiz() } : {}) }) } })
    } else if (path === 'end') { calls.end++; await route.fulfill({ json: { status: 'ended' } }) }
    else if (path === 'heartbeat') await route.fulfill({ json: { status: 'renewed', lease } })
    else await route.abort()
  })
  return calls
}
async function open(page: Page) {
  await page.getByRole('button', { name: 'Go to Quiz', exact: true }).click()
  await page.getByRole('button', { name: 'Load saved Quiz', exact: true }).click()
  await expect(page.getByRole('radio')).toHaveCount(4)
}
for (const language of ['nb', 'en']) for (const detail of ['brief', 'detailed']) {
  test(`real saved Quiz ${language}/${detail}: shared attempt, entire loop, original sources, completion and restart`, async ({ page, request }) => {
    let realHandle: string | undefined
    let bundle: AcceptedQuiz | undefined
    let requests = 0
    page.on('response', async response => {
      if (response.url().endsWith('/api/study/sessions')) realHandle = (await response.json()).sessionHandle
    })
    page.on('request', request => { if (request.url().endsWith('/api/study/quiz')) requests++ })
    try {
      await start(page, language, detail)
      await page.getByRole('button', { name: 'Quiz', exact: true }).click()
      await expect(page.getByRole('button', { name: 'Load saved Quiz' })).toBeVisible()
      expect(requests).toBe(0)
      const response = page.waitForResponse(async response => response.url().endsWith('/api/study/session') && !!(await response.json()).session?.quiz)
      await page.getByRole('button', { name: 'Load saved Quiz' }).click()
      bundle = (await (await response).json()).session.quiz
      for (let index = 0; index < bundle!.actualCount; index++) {
        await expect(page.locator('.quiz-progress')).toHaveText(`Question ${index + 1} of ${bundle!.actualCount}`)
        await expect(page.getByRole('button', { name: 'Confirm answer' })).toBeDisabled()
        await expect(page.getByRole('button', { name: 'View source', exact: true })).toHaveCount(0)
        await expect(page.locator('.quiz-feedback')).toHaveCount(0)
        const q = bundle!.questions[index]
        await page.getByRole('radio').nth(index % 2 ? (q.correctOptionIndex + 1) % 4 : q.correctOptionIndex).check()
        await page.getByRole('button', { name: 'Confirm answer' }).click()
        await expect(page.locator('.quiz-feedback h2')).toHaveText(index % 2 ? 'Incorrect' : 'Correct')
        if (index % 2) await expect(page.locator('.quiz-feedback p').first()).toHaveText(`Correct answer: ${q.options[q.correctOptionIndex]}`)
        for (const option of await page.getByRole('radio').all()) await expect(option).toBeDisabled()
        const trigger = page.getByRole('button', { name: 'View source', exact: true })
        await trigger.click()
        const panel = page.getByRole('dialog')
        await expect(panel.locator('.source-reference')).toHaveCount(q.sourceIds.length)
        for (const [sourceIndex, id] of q.sourceIds.entries()) {
          const source = bundle!.sources.find(source => source.id === id)!
          expect((await panel.locator('.source-reference').nth(sourceIndex).locator('.source-original-segment').allTextContents()).join('')).toBe(source.segments.map(s => s.text).join(''))
        }
        await page.keyboard.press('Escape')
        await expect(trigger).toBeFocused()
        if (index < bundle!.actualCount - 1) await page.getByRole('button', { name: 'Next question' }).click()
      }
      await expect(page.locator('.quiz-results')).toHaveCount(0)
      await page.getByRole('button', { name: 'See results', exact: true }).click()
      await expect(page.locator('.quiz-score')).toHaveText(`${Math.ceil(bundle!.actualCount / 2)}/${bundle!.actualCount} correct · ${Math.round(100 * Math.ceil(bundle!.actualCount / 2) / bundle!.actualCount)}%`)
      await expect(page.locator('.quiz-wrong-list li')).toHaveCount(Math.floor(bundle!.actualCount / 2))
      await page.getByRole('link', { name: 'Home', exact: true }).click()
      await page.getByRole('button', { name: 'Continue studying' }).click()
      await expect(page.locator('.quiz-results')).toBeVisible()
      await page.getByRole('button', { name: 'Review all answers' }).click()
      await expect(page.locator('.quiz-progress')).toHaveText(`Question 1 of ${bundle!.actualCount}`)
      await expect(page.locator('.quiz-feedback')).toContainText(bundle!.questions[0].explanation)
      await page.getByRole('button', { name: 'Back to results' }).click()
      await page.getByRole('button', { name: 'Restart same Quiz' }).click()
      await expect(page.locator('#quiz-question')).toBeFocused()
      await expect(page.getByRole('radio', { checked: true })).toHaveCount(0)
      await expect(page.getByRole('button', { name: 'Confirm answer' })).toBeDisabled()
      expect(requests).toBe(1)
    } finally { if (realHandle) await request.post('/api/study/end', { headers: { 'X-Study-Session': realHandle }, data: {} }) }
  })
}

test('synthetic draft/lock/previous/navigation/Cancel preserve one attempt; reduced count and hostile text remain inert', async ({ page }) => {
  const calls = await fixture(page)
  const remote: string[] = []
  page.on('request', request => { if (!request.url().startsWith('http://127.0.0.1')) remote.push(request.url()) })
  await start(page)
  await open(page)
  await page.getByRole('radio').nth(1).check()
  await page.getByRole('radio').nth(2).check()
  await page.getByRole('button', { name: 'Summary', exact: true }).click()
  await page.getByRole('button', { name: 'Go to Quiz' }).click()
  await expect(page.getByRole('radio').nth(2)).toBeChecked()
  await page.getByRole('button', { name: 'Confirm answer' }).evaluate(button => { (button as HTMLButtonElement).click(); (button as HTMLButtonElement).click() })
  await expect(page.locator('.quiz-feedback')).toContainText('Incorrect')
  await expect(page.locator('.quiz-feedback')).toContainText(hostile)
  await page.getByRole('button', { name: 'Next question' }).click()
  await page.getByRole('radio').nth(0).check()
  await page.getByRole('button', { name: 'Previous question' }).click()
  await expect(page.getByRole('radio').nth(2)).toBeChecked()
  await expect(page.getByRole('radio').nth(2)).toBeDisabled()
  await page.getByRole('button', { name: 'Next question' }).click()
  await expect(page.getByRole('radio').nth(0)).toBeChecked()
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Cancel', exact: true }).click()
  await expect(page.getByRole('radio').nth(0)).toBeChecked()
  await page.getByRole('button', { name: 'Confirm answer' }).click()
  await expect(page.locator('.quiz-feedback h2')).toHaveText('Correct')
  await expect(page.locator('.quiz-progress')).toHaveText('Question 2 of 2')
  await expect(page.getByRole('button', { name: 'Next question' })).toHaveCount(0)
  expect(calls.quiz).toBe(1)
  expect(remote).toEqual([])
  await expect(page.locator('.quiz-card img, .quiz-card a')).toHaveCount(0)
})

for (const width of [1280, 540, 390, 320]) test(`synthetic ${width}px selected Quiz reflow/keyboard/source/a11y`, async ({ page }) => {
  await page.setViewportSize({ width, height: 850 })
  await fixture(page)
  await start(page)
  await page.getByRole('button', { name: 'Go to Quiz', exact: true }).click()
  const load = page.getByRole('button', { name: 'Load saved Quiz', exact: true })
  await expect(load).toHaveCSS('background-color', 'rgb(211, 229, 246)')
  await expect(load).toHaveCSS('color', 'rgb(40, 75, 107)')
  await expect(load).toHaveCSS('border-color', 'rgb(98, 128, 156)')
  await load.hover()
  await expect(load).toHaveCSS('background-color', 'rgb(191, 217, 239)')
  await load.click()
  await expect(page.getByRole('radio')).toHaveCount(4)
  const confirm = page.getByRole('button', { name: 'Confirm answer', exact: true })
  await page.mouse.move(0, 0)
  await expect(confirm).toBeDisabled()
  await expect(confirm).toHaveCSS('background-color', 'rgb(220, 226, 231)')
  await expect(confirm).toHaveCSS('color', 'rgb(70, 83, 93)')
  await expect(confirm).toHaveCSS('border-color', 'rgb(115, 129, 140)')
  await expect(page.locator('.app-shell')).toHaveCSS('background-color', 'rgb(237, 244, 252)')
  await page.getByRole('radio').first().focus()
  await page.keyboard.press('ArrowDown')
  await expect(page.getByRole('radio').nth(1)).toBeChecked()
  await expect(page.getByRole('radio').nth(1)).toHaveCSS('outline-color', 'rgb(49, 94, 136)')
  await expect(page.getByRole('radio').nth(1)).toHaveCSS('outline-width', '3px')
  await expect(page.locator('.quiz-option.selected')).toHaveCSS('background-color', 'rgb(226, 238, 249)')
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy()
  if (width <= 540) for (const option of await page.locator('.quiz-option').all()) {
    const box = (await option.boundingBox())!, text = (await option.locator('span').boundingBox())!
    expect(Math.abs(text.x + text.width / 2 - box.x - box.width / 2)).toBeLessThanOrEqual(.5)
    expect(await option.evaluate(element => getComputedStyle(element, '::after').width)).toBe('22px')
  }
  await expect(confirm).toBeEnabled()
  await expect(confirm).toHaveCSS('background-color', 'rgb(211, 229, 246)')
  await expect(confirm).toHaveCSS('color', 'rgb(40, 75, 107)')
  await expect(confirm).toHaveCSS('border-color', 'rgb(98, 128, 156)')
  await confirm.focus()
  await expect(confirm).toHaveCSS('outline-color', 'rgb(49, 94, 136)')
  await confirm.hover()
  await expect(confirm).toHaveCSS('background-color', 'rgb(191, 217, 239)')
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
  await confirm.click()
  const trigger = page.getByRole('button', { name: 'View source', exact: true })
  await expect(trigger).toHaveCSS('color', 'rgb(49, 94, 136)')
  if (width <= 540) {
    const button = (await trigger.boundingBox())!, feedback = (await page.locator('.quiz-feedback').boundingBox())!
    expect(Math.abs(button.x + button.width / 2 - feedback.x - feedback.width / 2)).toBeLessThanOrEqual(.5)
  }
  await trigger.click()
  await expect(page.getByRole('dialog').locator('.source-reference')).toHaveCount(3)
  await page.keyboard.press('Tab')
  await expect(page.getByRole('dialog').getByRole('button', { name: 'Close' })).toHaveCSS('outline-color', 'rgb(49, 94, 136)')
  for (const passage of await page.getByRole('dialog').locator('blockquote').all()) await expect(passage).toHaveCSS('text-align', 'left')
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
  await page.keyboard.press('Escape')
  await expect(trigger).toBeFocused()
})

test('synthetic delayed publication while Home never navigates and repeated request is single admission', async ({ page }) => {
  let release: (() => void) | undefined
  const calls = await fixture(page, async route => {
    await new Promise<void>(resolve => { release = resolve })
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
      quizAttempt: { id: quizAttempt, status: 'accepted', code: null }, quiz: quiz() }) } })
  })
  await start(page)
  await page.getByRole('button', { name: 'Quiz', exact: true }).click()
  await page.getByRole('button', { name: 'Load saved Quiz' }).evaluate(button => { (button as HTMLButtonElement).click(); (button as HTMLButtonElement).click() })
  await expect.poll(() => !!release).toBeTruthy()
  await page.getByRole('link', { name: 'Home', exact: true }).click()
  release!()
  await expect(page.getByRole('button', { name: 'Continue studying' })).toBeEnabled()
  await expect(page.locator('.quiz-card')).toHaveCount(0)
  await page.getByRole('button', { name: 'Continue studying' }).click()
  await expect(page.getByRole('radio')).toHaveCount(4)
  expect(calls.quiz).toBe(1)
})

for (const code of ['saved-unavailable', 'saved-invalid', 'operation-failed']) test(`synthetic ${code} truthful recovery preserves Summary`, async ({ page }) => {
  const calls = await fixture(page, route => route.fulfill({ json: { status: 'active', session: session({
    attempt: { id: attempt, status: 'accepted' }, summary: summary(), quizAttempt: { id: quizAttempt, status: 'rejected', code } }) } }))
  await start(page)
  await page.getByRole('button', { name: 'Go to Quiz' }).click()
  await page.getByRole('button', { name: 'Load saved Quiz' }).click()
  await expect(page.locator('.study-status')).toContainText(code === 'operation-failed' ? 'operation failed' : 'installation')
  await expect(page.getByRole('button', { name: 'Try again' })).toHaveCount(code === 'operation-failed' ? 1 : 0)
  await page.getByRole('button', { name: 'Summary', exact: true }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
  expect(calls.quiz).toBe(1)
})

test('synthetic wake keeps draft/locked/current identity and sources after validation; ending/reload clear', async ({ page }) => {
  await page.clock.install()
  const calls = await fixture(page)
  await start(page)
  await open(page)
  await page.getByRole('radio').nth(1).check()
  await page.getByRole('button', { name: 'Confirm answer' }).click()
  await page.getByRole('button', { name: 'Next question' }).click()
  await page.getByRole('radio').nth(3).check()
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await expect(page.locator('.quiz-card')).toHaveCount(0)
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('.quiz-progress')).toHaveText('Question 2 of 2')
  await expect(page.getByRole('heading', { name: 'Quiz', exact: true, level: 1 })).toBeFocused()
  await expect(page.getByRole('radio').nth(3)).toBeChecked()
  await page.getByRole('button', { name: 'Previous question' }).click()
  await expect(page.getByRole('radio').nth(1)).toBeDisabled()
  await page.getByRole('button', { name: 'View source', exact: true }).click()
  await page.keyboard.press('Escape')
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Start new session' }).click()
  await expect(page.locator('.quiz-card')).toHaveCount(0)
  await expect.poll(() => calls.end).toBe(1)
  await page.reload()
  await expect(page.getByRole('button', { name: 'Quiz', exact: true })).toBeDisabled()
})

for (const defect of ['malformed', 'wrong-attempt', 'wrong-language', 'bad-membership', 'zero', 'oversized-source', 'blank-prompt', 'blank-explanation', 'blank-option']) test(`synthetic ${defect} result cannot become practice`, async ({ page }) => {
  await fixture(page, async route => {
    const value = quiz()
    if (defect === 'malformed') value.questions[1].options.pop()
    if (defect === 'wrong-language') value.language = 'nb'
    if (defect === 'bad-membership') value.questions[0].sourceIds.push('foreign-source')
    if (defect === 'zero') value.questions = []
    if (defect === 'blank-prompt') value.questions[0].question = ' \t\n'
    if (defect === 'blank-explanation') value.questions[0].explanation = ' \t\n'
    if (defect === 'blank-option') value.questions[0].options[0] = ' \t\n'
    if (defect === 'oversized-source') {
      value.sources = Array.from({ length: 9 }, (_, index) => ({ ...value.sources[0], id: `oversized-${index}`,
        segments: [{ text: 'x'.repeat(30000), highlighted: true }] }))
      value.questions[0].sourceIds = value.sources.slice(0, 8).map(source => source.id)
      value.questions[1].sourceIds = [value.sources[8].id]
    }
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
      quizAttempt: { id: defect === 'wrong-attempt' ? 'z'.repeat(43) : quizAttempt, status: 'accepted', code: null }, quiz: value }) } })
  })
  await start(page)
  await page.getByRole('button', { name: 'Go to Quiz' }).click()
  await page.getByRole('button', { name: 'Load saved Quiz' }).click()
  await expect(page.getByRole('radio')).toHaveCount(0)
  await expect(page.locator('.study-status')).toContainText('local Quiz request failed')
})

test('synthetic pending Quiz response after confirmed ending cannot revive or navigate', async ({ page }) => {
  let release: (() => void) | undefined
  const calls = await fixture(page, async route => {
    await new Promise<void>(resolve => { release = resolve })
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
      quizAttempt: { id: quizAttempt, status: 'accepted', code: null }, quiz: quiz() }) } }).catch(() => {})
  })
  await start(page)
  await page.getByRole('button', { name: 'Go to Quiz' }).click()
  await page.getByRole('button', { name: 'Load saved Quiz' }).click()
  await expect.poll(() => !!release).toBeTruthy()
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Start new session' }).click()
  await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeVisible()
  release!()
  await expect.poll(() => calls.end).toBe(1)
  await expect(page.getByRole('button', { name: 'Quiz', exact: true })).toBeDisabled()
  await expect(page.getByRole('radio')).toHaveCount(0)
})

test('synthetic pending Quiz wake withholds result until explicit validation and does not duplicate loading', async ({ page }) => {
  let release: (() => void) | undefined
  let reads = 0
  const calls = await fixture(page, async route => {
    if (++reads === 1) await new Promise<void>(resolve => { release = resolve })
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
      quizAttempt: { id: quizAttempt, status: 'accepted', code: null }, quiz: quiz() }) } })
  })
  await start(page)
  await page.getByRole('button', { name: 'Go to Quiz' }).click()
  await page.getByRole('button', { name: 'Load saved Quiz' }).click()
  await expect.poll(() => !!release).toBeTruthy()
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  release!()
  await expect(page.getByRole('button', { name: 'Check session' })).toBeVisible()
  await expect(page.getByRole('radio')).toHaveCount(0)
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.getByRole('radio')).toHaveCount(4)
  expect(calls.quiz).toBe(1)
})

for (const serverState of ['accepted', 'loading', 'saved-unavailable', 'saved-invalid', 'operation-failed'] as const)
  test(`synthetic lost Quiz admission acknowledgement plus offline with ${serverState} server state`, async ({ page }) => {
  const calls = await fixture(page)
  let starts = 0, admissions = 0, admitted = false
  let loseAcknowledgement: (() => void) | undefined
  await page.route('**/api/study/quiz', async route => {
    starts++
    if (!admitted || (starts > 1 && serverState === 'operation-failed')) { admissions++; admitted = true }
    if (starts === 1) {
      await new Promise<void>(resolve => { loseAcknowledgement = resolve })
      await route.abort()
    } else await route.fulfill({ json: { status: 'loading', attemptId: quizAttempt, lease } })
  })
  await page.route('**/api/study/session', async route => {
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
      ...(admitted ? { quizAttempt: { id: quizAttempt,
        status: starts > 1 || serverState === 'accepted' ? 'accepted' : serverState === 'loading' ? 'loading' : 'rejected',
        code: starts > 1 || serverState === 'accepted' || serverState === 'loading' ? null : serverState },
        quiz: starts > 1 || serverState === 'accepted' ? quiz() : null } : {}) }) } })
  })
  await start(page)
  const original = await page.locator('.summary-card').innerText()
  await page.getByRole('button', { name: 'Go to Quiz' }).click()
  await page.getByRole('button', { name: 'Load saved Quiz' }).click()
  await expect.poll(() => !!loseAcknowledgement).toBeTruthy()
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  loseAcknowledgement!()
  // The first recovery validates session/lease but must withhold its untracked Quiz.
  await page.getByRole('button', { name: /Check session|Try again/ }).click()
  const installationFailure = serverState === 'saved-unavailable' || serverState === 'saved-invalid'
  await expect(page.locator('.study-status')).toContainText(installationFailure ? 'Check the local demo installation' :
    'Your session is available. Try loading the saved Quiz again.')
  await expect(page.getByRole('radio')).toHaveCount(0)
  expect(starts).toBe(1)
  await page.getByRole('button', { name: 'Summary', exact: true }).click()
  expect(await page.locator('.summary-card').innerText()).toBe(original)
  await page.getByRole('button', { name: 'Go to Quiz' }).click()
  if (installationFailure) {
    await expect(page.getByRole('button', { name: 'Try again', exact: true })).toHaveCount(0)
    await expect(page.getByRole('button', { name: 'Load saved Quiz', exact: true })).toBeDisabled()
    expect(starts).toBe(1)
    return
  }
  await page.getByRole('button', { name: 'Try again', exact: true }).click()
  await expect(page.getByRole('radio')).toHaveCount(4)
  expect(starts).toBe(2)
  expect(admissions).toBe(serverState === 'operation-failed' ? 2 : 1)
  expect(calls.end).toBe(0)
  await page.getByRole('radio').nth(2).check()
  await page.getByRole('button', { name: 'Confirm answer' }).click()
  await page.getByRole('button', { name: 'Next question' }).click()
  await page.getByRole('radio').nth(3).check()
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('.quiz-progress')).toHaveText('Question 2 of 2')
  await expect(page.getByRole('heading', { name: 'Quiz', exact: true, level: 1 })).toBeFocused()
  await expect(page.getByRole('radio').nth(3)).toBeChecked()
  await page.getByRole('button', { name: 'Previous question' }).click()
  await expect(page.getByRole('radio').nth(2)).toBeChecked()
  await expect(page.getByRole('radio').nth(2)).toBeDisabled()
  expect(starts).toBe(2)
})

test('synthetic known Quiz attempt mismatch on validation stays withheld and preserves practice for matching recovery', async ({ page }) => {
  let wrongAttempt = false
  const calls = await fixture(page, async route => {
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
      quizAttempt: { id: wrongAttempt ? 'z'.repeat(43) : quizAttempt, status: 'accepted', code: null }, quiz: quiz() }) } })
  })
  await start(page)
  await open(page)
  await page.getByRole('radio').nth(2).check()
  await page.getByRole('button', { name: 'Confirm answer' }).click()
  await page.getByRole('button', { name: 'Next question' }).click()
  await page.getByRole('radio').nth(3).check()
  wrongAttempt = true
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('.study-status')).toContainText('needs a local connection check')
  await expect(page.getByRole('radio')).toHaveCount(0)
  await expect(page.getByRole('button', { name: 'Try again', exact: true })).toHaveCount(0)
  expect(calls.quiz).toBe(1)
  wrongAttempt = false
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('.quiz-progress')).toHaveText('Question 2 of 2')
  await expect(page.getByRole('heading', { name: 'Quiz', exact: true, level: 1 })).toBeFocused()
  await expect(page.getByRole('radio').nth(3)).toBeChecked()
  await page.getByRole('button', { name: 'Previous question' }).click()
  await expect(page.getByRole('radio').nth(2)).toBeChecked()
  await expect(page.getByRole('radio').nth(2)).toBeDisabled()
  expect(calls.quiz).toBe(1)
})

test('synthetic actual keyboard confirmation focuses the existing feedback and continues through its source action', async ({ page }) => {
  await fixture(page)
  await start(page)
  await open(page)
  await expect(page.getByRole('heading', { name: 'Quiz', exact: true, level: 1 })).toBeFocused()
  await page.getByRole('radio').first().focus()
  await page.keyboard.press('ArrowDown')
  await page.keyboard.press('Tab')
  await expect(page.getByRole('button', { name: 'Confirm answer' })).toBeFocused()
  await page.keyboard.press('Enter')
  await expect(page.getByRole('status', { name: 'Answer feedback' })).toBeFocused()
  await expect(page.locator('.quiz-feedback h2')).toHaveText('Incorrect')
  await page.keyboard.press('Tab')
  await expect(page.getByRole('button', { name: 'View source', exact: true })).toBeFocused()
  await page.keyboard.press('Enter')
  await expect(page.getByRole('dialog', { name: 'Source excerpts' })).toBeVisible()
})

for (const status of ['loading', 'rejected'] as const) test(`synthetic retained Quiz with matching ${status} validation stays withheld until accepted recovery`, async ({ page }) => {
  let accepted = true
  const calls = await fixture(page, async route => {
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
      quizAttempt: { id: quizAttempt, status: accepted ? 'accepted' : status, code: !accepted && status === 'rejected' ? 'operation-failed' : null }, quiz: quiz() }) } })
  })
  await start(page)
  await open(page)
  await page.getByRole('radio').nth(2).check()
  await page.getByRole('button', { name: 'Confirm answer' }).click()
  await page.getByRole('button', { name: 'Next question' }).click()
  await page.getByRole('radio').nth(3).check()
  accepted = false
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('.study-status')).toContainText('needs a local connection check')
  await expect(page.locator('.quiz-card')).toHaveCount(0)
  expect(calls.quiz).toBe(1)
  accepted = true
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.getByRole('heading', { name: 'Quiz', exact: true, level: 1 })).toBeFocused()
  await expect(page.locator('.quiz-progress')).toHaveText('Question 2 of 2')
  await expect(page.getByRole('radio').nth(3)).toBeChecked()
  await page.getByRole('button', { name: 'Previous question' }).click()
  await expect(page.getByRole('radio').nth(2)).toBeChecked()
  await expect(page.getByRole('radio').nth(2)).toBeDisabled()
  expect(calls.quiz).toBe(1)
})

test('synthetic Quiz twenty-read exhaustion stops truthfully and explicit retry resumes the admitted attempt', async ({ page }) => {
  await page.clock.install()
  let ready = false, reads = 0
  const calls = await fixture(page, async route => {
    reads++
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
      quizAttempt: { id: quizAttempt, status: ready ? 'accepted' : 'loading', code: null }, quiz: ready ? quiz() : null }) } })
  })
  await start(page)
  const original = await page.locator('.summary-card').innerText()
  await page.getByRole('button', { name: 'Go to Quiz' }).click()
  await page.getByRole('button', { name: 'Load saved Quiz' }).click()
  await expect.poll(async () => { await page.clock.runFor(250); return reads }).toBe(20)
  await expect(page.locator('.study-status')).toContainText('saved Quiz is taking longer than expected')
  await expect(page.getByRole('button', { name: 'Try again', exact: true })).toBeVisible()
  await page.clock.runFor(1000)
  expect(reads).toBe(20)
  expect(calls.quiz).toBe(1)
  await page.getByRole('button', { name: 'Summary', exact: true }).click()
  expect(await page.locator('.summary-card').innerText()).toBe(original)
  await page.getByRole('button', { name: 'Go to Quiz' }).click()
  ready = true
  await page.getByRole('button', { name: 'Try again', exact: true }).click()
  await expect(page.getByRole('radio')).toHaveCount(4)
  expect(calls.quiz).toBe(2)
  expect(calls.admissions).toBe(1)
  expect(reads).toBe(21)
})

test('synthetic Quiz ten-second read timeout stops truthfully and explicit retry resumes the admitted attempt', async ({ page }) => {
  await page.clock.install()
  let ready = false, reads = 0
  let release: (() => void) | undefined
  const calls = await fixture(page, async route => {
    reads++
    if (!ready) await new Promise<void>(resolve => { release = resolve })
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
      quizAttempt: { id: quizAttempt, status: 'accepted', code: null }, quiz: quiz() }) } }).catch(() => {})
  })
  await start(page)
  const original = await page.locator('.summary-card').innerText()
  await page.getByRole('button', { name: 'Go to Quiz' }).click()
  await page.getByRole('button', { name: 'Load saved Quiz' }).click()
  await expect.poll(() => !!release).toBeTruthy()
  await page.clock.runFor(10000)
  await expect(page.locator('.study-status')).toContainText('local Quiz request failed')
  await expect(page.getByRole('button', { name: 'Try again', exact: true })).toBeVisible()
  await page.clock.runFor(1000)
  expect(reads).toBe(1)
  expect(calls.quiz).toBe(1)
  await page.getByRole('button', { name: 'Summary', exact: true }).click()
  expect(await page.locator('.summary-card').innerText()).toBe(original)
  await page.getByRole('button', { name: 'Go to Quiz' }).click()
  ready = true
  release!()
  await page.getByRole('button', { name: 'Try again', exact: true }).click()
  await expect(page.getByRole('radio')).toHaveCount(4)
  expect(calls.quiz).toBe(2)
  expect(calls.admissions).toBe(1)
  expect(reads).toBe(2)
})
