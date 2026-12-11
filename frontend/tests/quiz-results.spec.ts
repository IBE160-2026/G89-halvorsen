import { expect, test, type Page, type Locator } from '@playwright/test'
import AxeBuilder from '@axe-core/playwright'
import type { StudyController } from '../src/study/useStudySession'
import type { AcceptedQuiz } from '../src/api/types'
import { attempt, handle, hostile, lease, session, sourceSummary, summary } from './fixtures/study/synthetic'

// Owned synthetic score/restart boundaries only; never original-PDF acceptance.
const quizAttempt = 'q'.repeat(43)
async function fixture(page: Page, count: number) {
  const sources = sourceSummary().sources
  const quiz: AcceptedQuiz = { version: 1, id: 'synthetic-results', documentId: 'strategisk-ledelse-v2', language: 'en', actualCount: count,
    questions: Array.from({ length: count }, (_, i) => ({ id: `synthetic-${i}`, question: `Synthetic question ${i + 1}: ${hostile}`,
      options: [`Correct synthetic option ${i + 1}`, `Wrong synthetic option ${i + 1}`, `Third synthetic option ${i + 1}`, `Fourth synthetic option ${i + 1}`],
      correctOptionIndex: 0, explanation: `Synthetic reviewed explanation ${i + 1}: ${hostile}`, sourceIds: sources.map(s => s.id) })),
    sources, notices: [{ code: 'reduced-set', text: `Synthetic reduced test set: ${count} questions. Not approved study material.` }] }
  const calls: string[] = []
  const admissions: unknown[] = [], sessionHandles: (string | undefined)[] = []
  let requested = false, expired = false
  await page.route('**/api/study/**', async route => {
    const path = new URL(route.request().url()).pathname.split('/').pop()!
    calls.push(path)
    if (path === 'sessions') admissions.push(route.request().postDataJSON())
    else if (path !== 'capability') sessionHandles.push(route.request().headers()['x-study-session'])
    if (path === 'capability') await route.fulfill({ json: { startup: 'saved' } })
    else if (path === 'sessions') await route.fulfill({ json: { status: 'created', sessionHandle: handle, session: session() } })
    else if (path === 'summary') await route.fulfill({ json: { status: 'loading', attemptId: attempt, lease } })
    else if (path === 'quiz') { requested = true; await route.fulfill({ json: { status: 'loading', attemptId: quizAttempt, lease } }) }
    else if (path === 'session') await route.fulfill({ json: expired ? { status: 'rejected', code: 'unavailable' } : {
      status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary(),
        ...(requested ? { quizAttempt: { id: quizAttempt, status: 'accepted', code: null }, quiz } : {}) }) } })
    else if (path === 'heartbeat') await route.fulfill({ json: { status: 'renewed', lease } })
    else if (path === 'end') await route.fulfill({ json: { status: 'ended' } })
    else await route.abort()
  })
  await page.goto('/')
  await page.getByLabel('Demo PDF', { exact: true }).selectOption('strategisk-ledelse-v2')
  await page.getByLabel('Study language', { exact: true }).selectOption('en')
  await page.getByLabel('Summary detail', { exact: true }).selectOption('brief')
  await page.getByRole('checkbox').check()
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await page.getByRole('button', { name: 'Go to Quiz', exact: true }).click()
  await page.getByRole('button', { name: 'Load saved Quiz', exact: true }).click()
  await expect(page.getByRole('radio')).toHaveCount(4)
  return { calls, quiz, admissions, sessionHandles, expire: () => { expired = true } }
}
async function complete(page: Page, count: number, correct: number, capture = false) {
  for (let i = 0; i < count; i++) {
    await expect(page.locator('.quiz-results')).toHaveCount(0)
    await expect(page.getByRole('button', { name: 'See results', exact: true })).toHaveCount(0)
    await page.getByRole('radio').nth(i < correct ? 0 : 1).check()
    await expect(page.getByRole('button', { name: 'See results', exact: true })).toHaveCount(0)
    await expect(page.getByRole('button', { name: 'Confirm answer', exact: true })).toBeEnabled()
    await retain(page.getByRole('button', { name: 'Confirm answer', exact: true }), 'confirmTwice')
    if (capture && i === 0) await retain(page.getByRole('button', { name: 'Confirm answer', exact: true }), 'oldConfirm')
    await replay(page, 'confirmTwice', 'confirmTwice')
    await expect(page.getByRole('radio', { checked: true })).toHaveValue(String(i < correct ? 0 : 1))
    await expect(page.getByRole('radio', { checked: true })).toBeDisabled()
    await expect(page.locator('.quiz-feedback h2')).toHaveText(i < correct ? 'Correct' : 'Incorrect')
    if (i < count - 1) await page.getByRole('button', { name: 'Next question', exact: true }).click()
  }
  await expect(page.locator('.quiz-results')).toHaveCount(0)
  if (capture) await retain(page.getByRole('button', { name: 'See results', exact: true }), 'oldComplete')
  await retain(page.getByRole('button', { name: 'See results', exact: true }), 'completeTwice')
  await replay(page, 'completeTwice', 'completeTwice')
  await expect(page.locator('.quiz-score')).toHaveText(`${correct}/${count} correct · ${Math.round(100 * correct / count)}%`)
}
async function retain(locator: Locator, key: string) {
  await locator.evaluate((element, name) => {
    const prop = Object.keys(element).find(k => k.startsWith('__reactProps$'))!
    const props = (element as unknown as Record<string, { onClick: (event: { currentTarget: Element }) => void }>)[prop]
    ;(window as unknown as Record<string, unknown>)[name] = () => props.onClick({ currentTarget: element })
  }, key)
}
async function replay(page: Page, ...keys: string[]) {
  await page.evaluate(names => { for (const name of names) (window as unknown as Record<string, () => void>)[name]() }, keys)
}
// Inspect only retained identity/choices that have no active-session control in the UI.
// This is an owned test hook into the same real controller, never a second store.
async function sessionPreserved(page: Page, capture = false) {
  return page.locator('.quiz-card').evaluate((element, save) => {
    type Fiber = { memoizedProps: { study?: StudyController }; return: Fiber | null; child: Fiber | null; sibling: Fiber | null; stateNode: { current: Fiber } }
    const key = Object.keys(element).find(k => k.startsWith('__reactFiber$'))!
    let fiber = (element as unknown as Record<string, Fiber>)[key]
    while (fiber.return) fiber = fiber.return
    const findStudy = (node: Fiber | null): StudyController | undefined => node
      ? node.memoizedProps?.study ?? findStudy(node.child) ?? findStudy(node.sibling) : undefined
    const state = findStudy(fiber.stateNode.current)!.state, active = state.active!
    const retained = { handle: active.handle, instance: active.instance, language: active.language, detail: active.detail,
      document: state.document, chosenLanguage: state.language, chosenDetail: state.detail, acknowledged: state.acknowledged,
      summary: active.summary, summaryAttempt: active.attempt, quiz: active.quiz, quizAttempt: active.quizAttempt }
    const scope = window as unknown as { quizPreservedSession: typeof retained }
    if (save) scope.quizPreservedSession = retained
    return Object.keys(retained).every(k => retained[k as keyof typeof retained] === scope.quizPreservedSession[k as keyof typeof retained])
  }, capture)
}
async function assertReview(page: Page, quiz: AcceptedQuiz, index: number, selected: number, score: string) {
  const question = quiz.questions[index]
  await expect(page.locator('.quiz-progress')).toHaveText(`Question ${index + 1} of ${quiz.actualCount}`)
  await expect(page.locator('#quiz-question')).toHaveText(question.question)
  await expect(page.locator('.quiz-option span')).toHaveText(question.options)
  await expect(page.getByRole('radio', { checked: true })).toHaveCount(1)
  await expect(page.getByRole('radio', { checked: true })).toHaveValue(String(selected))
  for (const radio of await page.getByRole('radio').all()) await expect(radio).toBeDisabled()
  await expect(page.locator('.quiz-feedback h2')).toHaveText(selected === question.correctOptionIndex ? 'Correct' : 'Incorrect')
  await expect(page.locator('.quiz-feedback p')).toHaveText([
    `Your answer: ${question.options[selected]}`, `Correct answer: ${question.options[question.correctOptionIndex]}`, question.explanation,
  ])
  await expect(page.locator('.quiz-review-label')).toHaveText(`Answer review · ${score}`)
  await expect(page.getByRole('button', { name: 'Confirm answer', exact: true })).toHaveCount(0)
}
async function reviewPresentation(page: Page, quiz: AcceptedQuiz, index: number, selected: number, score: string) {
  await assertReview(page, quiz, index, selected, score)
  const trigger = page.getByRole('button', { name: 'View source', exact: true })
  await trigger.click()
  const references = page.getByRole('dialog').locator('.source-reference')
  await expect(references).toHaveCount(quiz.questions[index].sourceIds.length)
  for (const [i, id] of quiz.questions[index].sourceIds.entries()) {
    const source = quiz.sources.find(s => s.id === id)!
    await expect(references.nth(i).locator('.source-file')).toHaveText(`${source.fileName} · Physical page ${source.physicalPage}`)
    expect(await references.nth(i).locator('.source-original-segment').allTextContents()).toEqual(source.segments.map(s => s.text))
    expect(await references.nth(i).locator('mark').allTextContents()).toEqual(source.segments.filter(s => s.highlighted).map(s => s.text))
  }
  const sources = await references.allTextContents()
  await page.keyboard.press('Escape')
  await expect(trigger).toBeFocused()
  await assertReview(page, quiz, index, selected, score)
  return { question: await page.locator('#quiz-question').textContent(), options: await page.locator('.quiz-option span').allTextContents(),
    explanation: await page.locator('.quiz-feedback p').nth(2).textContent(), sources }
}
for (const [count, correct, percent] of [[8, 6, 75], [9, 6, 67], [1, 0, 0], [1, 1, 100], [3, 3, 100], [3, 0, 0]]) {
  test(`synthetic exact ${correct}/${count}, ${percent}%, immutable review and repeated same-set restart`, async ({ page }) => {
    const { calls, quiz } = await fixture(page, count)
    const identity = await page.getByRole('radio').first().getAttribute('name')
    await complete(page, count, correct, true)
    await expect(page.locator('#quiz-result-title')).toBeFocused()
    await expect(page.locator('#quiz-result-title')).toHaveAccessibleDescription(`${correct}/${count} correct · ${percent}%`)
    await expect(page.locator('.quiz-score')).toHaveText(`${correct}/${count} correct · ${percent}%`)
    await expect(page.locator('.quiz-wrong-list li')).toHaveCount(count - correct)
    if (correct === count) await expect(page.locator('.quiz-results')).toContainText('There are no incorrectly answered questions.')
    await retain(page.getByRole('button', { name: 'Review all answers', exact: true }), 'oldReview')
    await retain(page.getByRole('button', { name: 'Restart same Quiz', exact: true }), 'oldRestart')
    if (correct < count) await page.locator('.quiz-wrong-list button').first().click()
    else await page.getByRole('button', { name: 'Review all answers', exact: true }).click()
    await expect(page.locator('.quiz-progress')).toHaveText(`Question ${correct < count ? correct + 1 : 1} of ${count}`)
    await expect(page.getByRole('radio', { checked: true })).toBeDisabled()
    await expect(page.getByRole('button', { name: 'Confirm answer' })).toHaveCount(0)
    await expect(page.locator('.quiz-feedback')).toContainText('Your answer:')
    await expect(page.locator('.quiz-feedback')).toContainText('Correct answer:')
    await expect(page.locator('.quiz-feedback')).toContainText('Synthetic reviewed explanation')
    const trigger = page.getByRole('button', { name: 'View source', exact: true })
    await retain(trigger, 'oldSource')
    await trigger.click()
    await expect(page.getByRole('dialog').locator('.source-reference')).toHaveCount(3)
    await retain(page.getByRole('dialog').getByRole('button', { name: 'Close', exact: true }), 'oldClose')
    await page.keyboard.press('Escape')
    await expect(trigger).toBeFocused()
    // Reach every completed answer in both directions, preserving the exact locks.
    while (await page.getByRole('button', { name: 'Previous question', exact: true }).count()) {
      await page.getByRole('button', { name: 'Previous question', exact: true }).click()
    }
    const presentations = []
    const score = `${correct}/${count} correct · ${percent}%`
    for (let index = 0; index < count; index++) {
      presentations.push(await reviewPresentation(page, quiz, index, index < correct ? 0 : 1, score))
      if (index < count - 1) await page.getByRole('button', { name: 'Next question', exact: true }).click()
    }
    for (let index = count - 2; index >= 0; index--) {
      await page.getByRole('button', { name: 'Previous question', exact: true }).click()
      await assertReview(page, quiz, index, index < correct ? 0 : 1, score)
    }
    await page.getByRole('button', { name: 'Back to results', exact: true }).click()
    await expect(page.locator('.quiz-score')).toHaveText(`${correct}/${count} correct · ${percent}%`)
    await page.getByRole('button', { name: 'Restart same Quiz', exact: true }).click()
    await expect(page.locator('#quiz-question')).toBeFocused()
    await expect(page.locator('#quiz-question')).toHaveText(quiz.questions[0].question)
    expect(await page.getByRole('radio').first().getAttribute('name')).not.toBe(identity)
    await replay(page, 'oldConfirm', 'oldComplete', 'oldReview', 'oldRestart', 'oldSource', 'oldClose')
    await expect(page.locator('.quiz-results, .quiz-feedback, .quiz-review-label, dialog')).toHaveCount(0)
    await expect(page.getByRole('radio', { checked: true })).toHaveCount(0)
    await expect(page.getByRole('button', { name: 'Confirm answer' })).toBeDisabled()
    await complete(page, count, count)
    await expect(page.locator('.quiz-score')).toHaveText(`${count}/${count} correct · 100%`)
    await page.getByRole('button', { name: 'Review all answers', exact: true }).click()
    for (let index = 0; index < count; index++) {
      expect(await reviewPresentation(page, quiz, index, 0, `${count}/${count} correct · 100%`)).toEqual(presentations[index])
      if (index < count - 1) await page.getByRole('button', { name: 'Next question', exact: true }).click()
    }
    await page.getByRole('button', { name: 'Back to results', exact: true }).click()
    await replay(page, 'oldConfirm', 'oldComplete', 'oldReview', 'oldRestart', 'oldSource', 'oldClose')
    await expect(page.locator('.quiz-score')).toHaveText(`${count}/${count} correct · 100%`)
    expect(calls.filter(c => c === 'quiz')).toHaveLength(1)
    expect(calls.filter(c => c === 'summary')).toHaveLength(1)
    expect(calls.every(c => ['sessions', 'summary', 'session', 'quiz', 'heartbeat'].includes(c))).toBeTruthy()
  })
}

for (const width of [1280, 390, 320]) test(`synthetic results/review ${width}px reflow, keyboard, retained navigation, Cancel and wake`, async ({ page }) => {
  await page.setViewportSize({ width, height: 850 })
  const { calls, admissions, sessionHandles } = await fixture(page, 2)
  expect(await sessionPreserved(page, true)).toBeTruthy()
  const originalSummary = await page.locator('.summary-card').textContent()
  const originalSettings = await page.locator('.quiz-card .document-info').textContent()
  await complete(page, 2, 1)
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy()
  await page.locator('.quiz-wrong-list button').click()
  await expect(page.locator('#quiz-question')).toBeFocused()
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
  await page.getByRole('button', { name: 'Previous question', exact: true }).click()
  await expect(page.locator('.quiz-feedback h2')).toHaveText('Correct')
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
  await page.getByRole('button', { name: 'Next question', exact: true }).click()
  await page.getByRole('button', { name: 'Summary', exact: true }).click()
  await page.getByRole('button', { name: 'Go to Quiz', exact: true }).click()
  await expect(page.locator('.quiz-progress')).toHaveText('Question 2 of 2')
  await expect(page.locator('.quiz-review-label')).toContainText('1/2 correct · 50%')
  await page.getByRole('link', { name: 'Home', exact: true }).click()
  await page.getByRole('button', { name: 'Continue studying', exact: true }).click()
  await expect(page.locator('.quiz-progress')).toHaveText('Question 2 of 2')
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Cancel', exact: true }).click()
  await expect(page.locator('.quiz-review-label')).toContainText('1/2 correct · 50%')
  const source = page.getByRole('button', { name: 'View source', exact: true })
  await source.click()
  for (const excerpt of await page.getByRole('dialog').locator('blockquote').all()) await expect(excerpt).toHaveCSS('text-align', 'left')
  await page.getByRole('dialog').getByRole('button', { name: 'Close', exact: true }).click()
  await expect(source).toBeFocused()
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await expect(page.locator('.quiz-card')).toHaveCount(0)
  await page.getByRole('button', { name: 'Check session', exact: true }).click()
  await expect(page.locator('.quiz-review-label')).toContainText('1/2 correct · 50%')
  await expect(page.locator('.quiz-progress')).toHaveText('Question 2 of 2')
  await page.getByRole('button', { name: 'Back to results', exact: true }).click()
  await expect(page.locator('.quiz-score')).toHaveText('1/2 correct · 50%')
  await page.getByRole('link', { name: 'Home', exact: true }).click()
  await page.getByRole('button', { name: 'Continue studying', exact: true }).click()
  await expect(page.locator('.quiz-score')).toHaveText('1/2 correct · 50%')
  await page.getByRole('button', { name: 'Restart same Quiz', exact: true }).click()
  expect(await sessionPreserved(page)).toBeTruthy()
  expect(await page.locator('.quiz-card .document-info').textContent()).toBe(originalSettings)
  await page.getByRole('radio').nth(2).check()
  await page.getByRole('button', { name: 'Confirm answer', exact: true }).click()
  await page.getByRole('button', { name: 'Next question', exact: true }).click()
  await page.getByRole('radio').nth(3).check()
  const restartedIdentity = await page.getByRole('radio').first().getAttribute('name')
  await page.getByRole('button', { name: 'Summary', exact: true }).click()
  expect(await page.locator('.summary-card').textContent()).toBe(originalSummary)
  await page.getByRole('button', { name: 'Go to Quiz', exact: true }).click()
  await page.getByRole('link', { name: 'Home', exact: true }).click()
  await page.getByRole('button', { name: 'Continue studying', exact: true }).click()
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Cancel', exact: true }).click()
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await expect(page.locator('.quiz-card')).toHaveCount(0)
  await page.getByRole('button', { name: 'Check session', exact: true }).click()
  await expect(page.locator('.quiz-progress')).toHaveText('Question 2 of 2')
  await expect(page.getByRole('radio').nth(3)).toBeChecked()
  await expect(page.getByRole('radio').nth(3)).toBeEnabled()
  expect(await page.getByRole('radio').first().getAttribute('name')).toBe(restartedIdentity)
  await expect(page.locator('.quiz-feedback, .quiz-results, .quiz-review-label')).toHaveCount(0)
  expect(await sessionPreserved(page)).toBeTruthy()
  expect(await page.locator('.quiz-card .document-info').textContent()).toBe(originalSettings)
  await page.getByRole('button', { name: 'Previous question', exact: true }).click()
  await expect(page.getByRole('radio').nth(2)).toBeChecked()
  await expect(page.getByRole('radio').nth(2)).toBeDisabled()
  await page.getByRole('button', { name: 'Next question', exact: true }).click()
  await expect(page.getByRole('radio').nth(3)).toBeChecked()
  expect(admissions).toEqual([{ documentId: 'strategisk-ledelse-v2', language: 'en', detail: 'brief', acknowledged: true }])
  expect(sessionHandles.every(value => value === handle)).toBeTruthy()
  expect(calls.filter(c => c === 'sessions')).toHaveLength(1)
  await retain(page.getByRole('button', { name: 'Confirm answer', exact: true }), 'oldConfirm')
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Start new session', exact: true }).click()
  await replay(page, 'oldConfirm')
  await expect(page.locator('.quiz-card')).toHaveCount(0)
  await page.reload()
  await expect(page.getByRole('button', { name: 'Quiz', exact: true })).toBeDisabled()
  expect(calls.filter(c => c === 'quiz')).toHaveLength(1)
})

test('synthetic expired completed result is withheld and cleared without revival', async ({ page }) => {
  const { expire } = await fixture(page, 1)
  await complete(page, 1, 1)
  await retain(page.getByRole('button', { name: 'Review all answers', exact: true }), 'expiredReview')
  expire()
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await replay(page, 'expiredReview')
  await expect(page.locator('.quiz-card')).toHaveCount(0)
  // The stale callback may already initiate the normal local validation.
  await expect(page.getByRole('button', { name: 'Quiz', exact: true })).toBeDisabled()
  await expect(page.getByRole('heading', { name: 'Choose your saved summary', exact: true })).toBeVisible()
})

for (const state of ['results', 'restarted'] as const) test(`synthetic reload directly from active ${state} restores empty startup`, async ({ page }) => {
  const { calls } = await fixture(page, 2)
  await complete(page, 2, 1)
  if (state === 'restarted') {
    await page.getByRole('button', { name: 'Restart same Quiz', exact: true }).click()
    await page.getByRole('radio').nth(1).check()
    await page.getByRole('button', { name: 'Confirm answer', exact: true }).click()
    await page.getByRole('button', { name: 'Next question', exact: true }).click()
    await page.getByRole('radio').nth(3).check()
  } else await expect(page.locator('.quiz-score')).toHaveText('1/2 correct · 50%')
  await page.reload()
  await expect(page.getByRole('heading', { name: 'Choose your saved summary', exact: true })).toBeVisible()
  await expect(page.getByLabel('Demo PDF', { exact: true })).toHaveValue('')
  await expect(page.getByLabel('Study language', { exact: true })).toHaveValue('')
  await expect(page.getByLabel('Summary detail', { exact: true })).toHaveValue('')
  await expect(page.getByRole('checkbox')).not.toBeChecked()
  await expect(page.getByRole('button', { name: 'Generate Summary', exact: true })).toBeDisabled()
  await expect(page.getByRole('button', { name: 'Quiz', exact: true })).toBeDisabled()
  await expect(page.getByRole('button', { name: 'Continue studying', exact: true })).toHaveCount(0)
  await expect(page.locator('.quiz-card, .summary-card, .quiz-score, .quiz-feedback, .quiz-review-label')).toHaveCount(0)
  expect(calls.filter(c => c === 'sessions')).toHaveLength(1)
  expect(calls.filter(c => c === 'quiz')).toHaveLength(1)
})

test('synthetic results and review real Tab/Shift+Tab/Enter/Space journey', async ({ page }) => {
  await fixture(page, 3)
  await complete(page, 3, 1)
  const title = page.getByRole('heading', { name: 'Quiz results', exact: true })
  await expect(title).toBeFocused()
  await expect(title).toHaveAccessibleDescription('1/3 correct · 33%')
  await page.keyboard.press('Tab')
  await expect(page.locator('.quiz-wrong-list button').first()).toBeFocused()
  await page.keyboard.press('Shift+Tab')
  await expect(page.getByRole('button', { name: 'New session', exact: true })).toBeFocused()
  await page.keyboard.press('Tab')
  await page.keyboard.press('Enter')
  await expect(page.locator('#quiz-question')).toBeFocused()
  await expect(page.locator('.quiz-progress')).toHaveText('Question 2 of 3')
  await expect(page.locator('#quiz-question')).toBeFocused()
  await page.keyboard.press('Tab')
  await expect(page.getByRole('button', { name: 'View source', exact: true })).toBeFocused()
  await page.keyboard.press('Tab')
  await expect(page.getByRole('button', { name: 'Previous question', exact: true })).toBeFocused()
  await page.keyboard.press('Space')
  await expect(page.locator('#quiz-question')).toBeFocused()
  await expect(page.locator('.quiz-progress')).toHaveText('Question 1 of 3')
  await page.keyboard.press('Tab')
  await page.keyboard.press('Tab')
  await expect(page.getByRole('button', { name: 'Next question', exact: true })).toBeFocused()
  await page.keyboard.press('Enter')
  await expect(page.locator('.quiz-progress')).toHaveText('Question 2 of 3')
  await expect(page.locator('#quiz-question')).toBeFocused()
  await page.keyboard.press('Tab')
  await page.keyboard.press('Tab')
  await page.keyboard.press('Tab')
  await expect(page.getByRole('button', { name: 'Next question', exact: true })).toBeFocused()
  await page.keyboard.press('Space')
  await expect(page.locator('.quiz-progress')).toHaveText('Question 3 of 3')
  await expect(page.locator('#quiz-question')).toBeFocused()
  await page.keyboard.press('Tab')
  await page.keyboard.press('Tab')
  await page.keyboard.press('Tab')
  await expect(page.getByRole('button', { name: 'Back to results', exact: true })).toBeFocused()
  await page.keyboard.press('Enter')
  await expect(title).toBeFocused()
  await expect(title).toHaveAccessibleDescription('1/3 correct · 33%')
  await page.keyboard.press('Tab')
  await page.keyboard.press('Tab')
  await page.keyboard.press('Tab')
  await page.keyboard.press('Tab')
  await expect(page.getByRole('button', { name: 'Restart same Quiz', exact: true })).toBeFocused()
  await page.keyboard.press('Space')
  await expect(page.locator('#quiz-question')).toBeFocused()
  await expect(page.locator('.quiz-progress')).toHaveText('Question 1 of 3')
  await expect(page.getByRole('radio', { checked: true })).toHaveCount(0)
  await expect(page.getByRole('button', { name: 'Confirm answer', exact: true })).toBeDisabled()
})
