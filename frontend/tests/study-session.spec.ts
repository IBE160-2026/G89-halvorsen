import { expect, test, type Page, type Route } from '@playwright/test'
import type { AcceptedSummary } from '../src/api/types'
import AxeBuilder from '@axe-core/playwright'
import { readFile } from 'node:fs/promises'
import { attempt, handle, hostile, lease, session, summary } from './fixtures/study/synthetic'

const realHandles = new Set<string>()
test.beforeEach(async ({ page }) => {
  page.on('response', async response => {
    if (response.url().endsWith('/api/study/sessions')) {
      try { const body = await response.json(); if (body.status === 'created') realHandles.add(body.sessionHandle) } catch { /* aborted response */ }
    }
  })
})
test.afterEach(async ({ request }) => {
  for (const sessionHandle of realHandles) await request.post('/api/study/end', { headers: { 'X-Study-Session': sessionHandle }, data: {} })
  realHandles.clear()
})
async function choose(page: Page, language = 'en', detail = 'brief') {
  await page.getByLabel('Demo PDF', { exact: true }).selectOption('strategisk-ledelse-v2')
  await page.getByLabel('Study language', { exact: true }).selectOption(language)
  await page.getByLabel('Summary detail', { exact: true }).selectOption(detail)
  await page.getByRole('checkbox').check()
}
async function start(page: Page, language = 'en', detail = 'brief') {
  await page.goto('/')
  await choose(page, language, detail)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.getByRole('heading', { name: 'Summary', exact: true, level: 1 })).toBeVisible()
}
async function end(page: Page) {
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Start new session', exact: true }).click()
  await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeVisible()
}
async function synthetic(page: Page, read?: (route: Route, count: number) => Promise<void>) {
  const calls = { create: 0, start: 0, read: 0, heartbeat: 0, end: 0 }
  await page.route('**/api/study/**', async route => {
    const path = new URL(route.request().url()).pathname.split('/').pop()
    if (path === 'capability') await route.fulfill({ json: { startup: 'saved' } })
    else if (path === 'sessions') { calls.create += 1; await route.fulfill({ json: { status: 'created', sessionHandle: handle, session: session() } }) }
    else if (path === 'summary') { calls.start += 1; await route.fulfill({ json: { status: 'loading', attemptId: attempt, lease } }) }
    else if (path === 'session') {
      calls.read += 1
      if (read) await read(route, calls.read)
      else await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary() }) } })
    } else if (path === 'heartbeat') { calls.heartbeat += 1; await route.fulfill({ json: { status: 'renewed', lease } }) }
    else if (path === 'end') { calls.end += 1; await route.fulfill({ json: { status: 'ended' } }) }
    else await route.abort()
  })
  return calls
}

for (const language of ['nb', 'en']) for (const detail of ['brief', 'detailed']) {
  test(`real approved ${language}/${detail} journey, focus, cancel and synchronous end`, async ({ page }, testInfo) => {
    const requests: string[] = []
    page.on('request', request => requests.push(request.url()))
    const acceptedResponse = page.waitForResponse(async response => response.url().endsWith('/api/study/session') && !!(await response.json()).session?.summary)
    await start(page, language, detail)
    const saved: AcceptedSummary = (await (await acceptedResponse).json()).session.summary
    const explanations = saved.blocks.flatMap(block => block.type === 'prose' ? [block] : block.type === 'list' ? block.items : [])
    const card = page.locator('.summary-card')
    await expect(card).toHaveAttribute('lang', language)
    await expect(card.getByText(detail === 'brief' ? 'Brief' : 'Detailed', { exact: true })).toBeVisible()
    await expect(card.getByText('Strategisk ledelse - demoutgave 2.pdf', { exact: true })).toBeVisible()
    await expect(card.locator('.summary-reading h2').first()).toBeVisible()
    await expect(card.locator('.summary-notices')).toBeVisible()
    await expect(card.locator('.summary-notices')).toHaveAttribute('lang', 'en')
    for (const notice of await card.locator('.summary-notices p').all()) await expect(notice).toHaveAttribute('lang', language)
    const sourceButtons = card.getByRole('button', { name: /^View source for explanation \d+$/ })
    await expect(sourceButtons).toHaveCount(explanations.length)
    // Inspect every explanation in all four real saved variants using only the
    // payload already accepted by the session (no source endpoint).
    const beforeSources = requests.length
    for (const [index, trigger] of (await sourceButtons.all()).entries()) {
      await expect(trigger).toHaveAccessibleName(`View source for explanation ${index + 1}`)
      await expect(trigger).toHaveText('View source')
      await expect(trigger).toHaveAttribute('lang', 'en')
      const explanation = card.locator('.summary-explanation').nth(index)
      await expect(explanation).toHaveAttribute('id', (await trigger.getAttribute('aria-describedby'))!)
      await expect(explanation).toHaveAttribute('lang', language)
      expect(await explanation.textContent()).toBe(explanations[index].content.map(run => run.text).join(''))
      await trigger.click()
      const panel = page.getByRole('dialog', { name: 'Source excerpts' })
      await expect(panel).toBeVisible()
      const sources = explanations[index].sourceIds.map(id => saved.sources.find(source => source.id === id)!)
      await expect(panel.locator('.source-reference')).toHaveCount(sources.length)
      for (const [sourceIndex, source] of sources.entries()) {
        const passage = panel.locator('.source-reference').nth(sourceIndex)
        expect((await passage.locator('.source-original-segment').allTextContents()).join('')).toBe(source.segments.map(segment => segment.text).join(''))
        expect(await passage.locator('mark').allTextContents()).toEqual(source.segments.filter(segment => segment.highlighted).map(segment => segment.text))
        await expect(passage.locator('.source-file')).toContainText(`Physical page ${source.physicalPage}`)
        expect(await passage.locator('.source-file bdi').textContent()).toBe(source.fileName)
        await expect(passage.locator('.source-file bdi')).toHaveAttribute('lang', source.originalLanguage)
        await expect(passage.locator('blockquote')).toHaveAttribute('lang', source.originalLanguage)
        await expect(passage.locator('.source-language')).toHaveText(`Original language: ${source.originalLanguage === 'nb' ? 'Norwegian Bokmål' : 'English'}`)
      }
      await expect(panel.locator('mark').first()).not.toBeEmpty()
      await page.keyboard.press('Escape')
      await expect(trigger).toBeFocused()
    }
    expect(requests.length).toBe(beforeSources)
    await page.getByRole('button', { name: 'Summary', exact: true }).click()
    await expect(page.getByRole('heading', { level: 1 })).toBeFocused()
    await page.evaluate(() => window.scrollTo(0, 450))
    const position = await page.evaluate(() => window.scrollY)
    const body = await card.innerText()
    const requestCount = requests.filter(url => url.includes('/api/study/')).length
    await page.getByRole('link', { name: 'Home', exact: true }).evaluate(link => (link as HTMLAnchorElement).click())
    await expect(page.getByRole('heading', { name: 'Your study session' })).toBeFocused()
    await expect(page.getByRole('combobox')).toHaveCount(0)
    await page.getByRole('button', { name: 'Continue studying' }).click()
    await expect(page.getByRole('heading', { level: 1 })).toBeFocused()
    await expect.poll(() => page.evaluate(() => window.scrollY)).toBe(position)
    expect(requests.filter(url => url.includes('/api/study/')).length).toBe(requestCount)
    await page.getByRole('button', { name: 'New session', exact: true }).click()
    await expect(page.getByRole('button', { name: 'Cancel', exact: true })).toBeFocused()
    await page.keyboard.press('Shift+Tab')
    await expect(page.getByRole('button', { name: 'Start new session', exact: true })).toBeFocused()
    await page.keyboard.press('Escape')
    await expect(page.getByRole('dialog')).toHaveCount(0)
    await expect(page.getByRole('button', { name: 'New session', exact: true })).toBeFocused()
    expect(await card.innerText()).toBe(body)
    await page.getByRole('button', { name: 'New session', exact: true }).click()
    await page.getByRole('button', { name: 'Cancel', exact: true }).click()
    await expect(page.getByRole('button', { name: 'New session', exact: true })).toBeFocused()
    expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
    await page.screenshot({ path: testInfo.outputPath(`real-${language}-${detail}.png`), fullPage: true })
    await end(page)
    await expect(page.getByRole('checkbox')).not.toBeChecked()
    for (const select of await page.getByRole('combobox').all()) await expect(select).toHaveValue('')
    expect(await page.evaluate(() => ({ local: localStorage.length, session: sessionStorage.length }))).toEqual({ local: 0, session: 0 })
    expect(requests.every(url => new URL(url).origin === new URL(page.url()).origin)).toBeTruthy()
    expect(requests.some(url => /upload|provider|model|token|billing|budget|cost/i.test(url))).toBeFalsy()
  })
}

test('startup requires every explicit choice and fresh document acknowledgement; own-file action never opens a file', async ({ page }) => {
  await page.goto('/')
  const generate = page.getByRole('button', { name: 'Generate Summary', exact: true })
  await expect(generate).toBeDisabled()
  await page.getByLabel('Demo PDF', { exact: true }).selectOption('strategisk-ledelse-v2')
  await page.getByRole('checkbox').check()
  await expect(generate).toBeDisabled()
  await page.getByLabel('Study language', { exact: true }).selectOption('nb')
  await expect(generate).toBeDisabled()
  await page.getByLabel('Summary detail', { exact: true }).selectOption('detailed')
  await expect(generate).toBeEnabled()
  await page.getByLabel('Demo PDF', { exact: true }).selectOption('')
  await page.getByLabel('Demo PDF', { exact: true }).selectOption('strategisk-ledelse-v2')
  await expect(page.getByRole('checkbox')).not.toBeChecked()
  await expect(generate).toBeDisabled()
  await page.getByRole('button', { name: 'Use my own PDF' }).click()
  await expect(page.locator('.study-status')).toContainText('No file was opened or read')
  await expect(page.locator('input[type=file]')).toHaveCount(0)
  await expect(page.getByLabel('Demo PDF', { exact: true })).toHaveValue('')
})

test('StrictMode and repeated start activation admit one session and one attempt', async ({ page }) => {
  const calls = await synthetic(page)
  await page.goto('/')
  await choose(page)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).evaluate(button => { (button as HTMLButtonElement).click(); (button as HTMLButtonElement).click(); (button as HTMLButtonElement).click() })
  await expect(page.locator('.summary-card')).toBeVisible()
  expect(calls).toMatchObject({ create: 1, start: 1, read: 1 })
})

test('literal hostile text, controlled emphasis and long-text narrow/zoom reflow', async ({ page }, testInfo) => {
  const requests: string[] = []
  page.on('request', request => requests.push(request.url()))
  await synthetic(page, async route => {
    const content = summary()
    content.blocks.push({ type: 'prose', content: [{ text: 'LongUnbrokenText'.repeat(200), emphasis: 'plain' }], sourceIds: ['synthetic-source'] })
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: content }) } })
  })
  await start(page)
  await expect(page.locator('.summary-reading')).toContainText(hostile)
  await expect(page.locator('.summary-reading strong')).toHaveText(' Strong text.')
  await expect(page.locator('.summary-reading em')).toHaveText(' Emphasized text.')
  await expect(page.locator('.summary-reading li')).toHaveText(['Synthetic list itemView source'])
  await expect(page.locator('.summary-notices p')).toHaveText(['Synthetic hostile boundary test. Not approved study material.'])
  await expect(page.locator('.summary-reading img, .summary-reading a, .summary-reading script')).toHaveCount(0)
  await page.emulateMedia({ reducedMotion: 'reduce' })
  await expect(page.locator('.app-shell')).toHaveCSS('transition-duration', '0s')
  for (const width of [1440, 390, 320]) {
    await page.setViewportSize({ width, height: 900 })
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy()
    await expect(page.locator('.summary-reading')).toHaveCSS('text-align', 'left')
    await expect(page.locator('.summary-reading')).toHaveCSS('font-size', '17px')
    await expect(page.locator('.summary-reading')).toHaveCSS('line-height', '30.6px')
    expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
    await page.screenshot({ path: testInfo.outputPath(`summary-long-${width}.png`), fullPage: true })
    await page.getByRole('button', { name: 'New session', exact: true }).click()
    expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
    await page.screenshot({ path: testInfo.outputPath(`dialog-${width}.png`), fullPage: true })
    await page.keyboard.press('Escape')
    await page.getByRole('link', { name: 'Home', exact: true }).click()
    await expect(page.getByRole('button', { name: 'Continue studying' })).toHaveCSS('min-height', '56px')
    await page.screenshot({ path: testInfo.outputPath(`active-home-${width}.png`), fullPage: true })
    await page.getByRole('button', { name: 'Continue studying' }).click()
  }
  const readingSizes = await page.locator('.summary-reading, .summary-reading h2').evaluateAll(elements =>
    elements.map(element => parseFloat(getComputedStyle(element).fontSize)))
  await page.evaluate(() => {
    document.documentElement.style.fontSize = '32px'
    // These reading styles use px, so root-font doubling alone does not enlarge
    // them. Explicitly double the tested fixed reading sizes for this reflow probe.
    for (const element of document.querySelectorAll<HTMLElement>('.summary-reading, .summary-reading h2')) {
      element.style.fontSize = `${parseFloat(getComputedStyle(element).fontSize) * 2}px`
    }
  })
  const enlargedSizes = await page.locator('.summary-reading, .summary-reading h2').evaluateAll(elements =>
    elements.map(element => parseFloat(getComputedStyle(element).fontSize)))
  expect(enlargedSizes).toEqual(readingSizes.map(size => size * 2))
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy()
  expect(requests.every(url => new URL(url).origin === new URL(page.url()).origin)).toBeTruthy()
})

for (const negative of ['missing', 'invalid-reference', 'malformed', 'wrong-document', 'wrong-variant', 'wrong-attempt', 'wrong-instance']) {
  test(`withholds entire ${negative} saved result with honest manual recovery`, async ({ page }) => {
    await synthetic(page, async route => {
      const accepted = summary()
      const view = session({ summary: accepted, attempt: { id: attempt, status: 'accepted' } })
      if (negative === 'missing') view.attempt = { id: attempt, status: 'rejected', code: null }
      if (negative === 'invalid-reference') accepted.blocks.push({ type: 'prose', content: [{ text: 'Must never publish partial content', emphasis: 'plain' }], sourceIds: ['missing-source'] })
      if (negative === 'wrong-document') accepted.documentId = 'other-document'
      if (negative === 'wrong-variant') accepted.detail = 'detailed'
      if (negative === 'wrong-attempt') view.attempt!.id = 'z'.repeat(43)
      if (negative === 'wrong-instance') view.documentInstanceId = 'z'.repeat(43)
      await route.fulfill({ json: negative === 'malformed' ? { status: 'active', session: { ...view, private: 'unexpected' } } : { status: 'active', session: view } })
    })
    await page.goto('/')
    await choose(page)
    await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
    await expect(page.locator('.study-status')).toContainText(negative === 'missing' ? 'could not be verified' : 'local study request failed')
    await expect(page.locator('.summary-card')).toHaveCount(0)
    await expect(page.locator('.study-status')).not.toContainText('Loading')
    if (negative === 'missing') await expect(page.getByRole('button', { name: 'Try again' })).toHaveCount(0)
  })
}

test('capacity and unavailable assets never substitute or retry automatically', async ({ page }, testInfo) => {
  let count = 0
  await page.route('**/api/study/sessions', route => { count += 1; return route.fulfill({ status: 409, json: { status: 'rejected', code: count === 1 ? 'capacity' : 'saved-unavailable' } }) })
  await page.goto('/')
  await choose(page)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('.study-status')).toContainText('Both local study spaces are occupied')
  expect(count).toBe(1)
  for (const width of [1440, 390, 320]) {
    await page.setViewportSize({ width, height: 900 })
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy()
    if (width <= 390) await expect(page.locator('.study-status')).toHaveCSS('text-align', 'center')
    expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
    await page.screenshot({ path: testInfo.outputPath(`capacity-status-${width}.png`), fullPage: true })
  }
  await page.getByRole('button', { name: 'Try again' }).click()
  await expect(page.locator('.study-status')).toContainText('Check the local demo installation')
  await expect(page.getByRole('button', { name: 'Try again' })).toHaveCount(0)
  expect(count).toBe(2)
})

test('network retry is manual and reuses the admitted session', async ({ page }, testInfo) => {
  let release: (() => void) | undefined
  const calls = await synthetic(page, async (route, count) => {
    if (count === 1) { await route.abort(); return }
    await new Promise<void>(resolve => { release = resolve })
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary() }) } })
  })
  await page.goto('/')
  await choose(page)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.getByRole('button', { name: 'Try again' })).toBeVisible()
  expect(calls.start).toBe(1)
  await page.getByRole('button', { name: 'Try again' }).click()
  await expect.poll(() => calls.read).toBe(2)
  for (const width of [1440, 390, 320]) {
    await page.setViewportSize({ width, height: 900 })
    await expect(page.locator('.study-status')).toContainText('Loading saved summary')
    if (width <= 390) await expect(page.locator('.study-status')).toHaveCSS('text-align', 'center')
    expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
    await page.screenshot({ path: testInfo.outputPath(`saved-loading-${width}.png`), fullPage: true })
  }
  release!()
  await expect(page.locator('.summary-card')).toBeVisible()
  expect(calls.create).toBe(1)
  expect(calls.start).toBe(2)
})

test('ending disposes delayed admission and late read; delayed end never blocks empty fresh Home', async ({ page }) => {
  let releaseCreate: (() => void) | undefined
  let endCalls = 0
  await page.route('**/api/study/sessions', async route => {
    await new Promise<void>(resolve => { releaseCreate = resolve })
    await route.fulfill({ json: { status: 'created', sessionHandle: handle, session: session() } })
  })
  await page.route('**/api/study/end', async route => { endCalls += 1; await route.fulfill({ json: { status: 'ended' } }) })
  await page.goto('/')
  await choose(page)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect.poll(() => !!releaseCreate).toBeTruthy()
  await end(page)
  releaseCreate!()
  await expect.poll(() => endCalls).toBe(1)
  await expect(page.getByRole('checkbox')).not.toBeChecked()
  await expect(page.locator('.summary-card')).toHaveCount(0)
  await page.unroute('**/api/study/sessions')
  let releaseRead: (() => void) | undefined
  await synthetic(page, async route => {
    await new Promise<void>(resolve => { releaseRead = resolve })
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary() }) } }).catch(() => {})
  })
  await choose(page)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect.poll(() => !!releaseRead).toBeTruthy()
  await page.route('**/api/study/end', route => new Promise<void>(resolve => { setTimeout(() => { void route.fulfill({ json: { status: 'ended' } }).catch(() => {}).finally(resolve) }, 500) }))
  await end(page)
  releaseRead!()
  await expect(page.getByRole('checkbox')).not.toBeChecked()
  await expect(page.locator('.summary-card')).toHaveCount(0)
})

test('bounded polling stops without automatic new attempts', async ({ page }) => {
  const calls = await synthetic(page, async route => route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'loading' } }) } }))
  await page.goto('/')
  await choose(page)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('.study-status')).toContainText('taking longer', { timeout: 12000 })
  expect(calls.read).toBe(20)
  expect(calls.start).toBe(1)
})

test('heartbeat is text-free, independent of interaction; blur alone keeps reading', async ({ page }) => {
  const calls = await synthetic(page)
  await page.clock.install()
  await start(page)
  await page.evaluate(() => window.dispatchEvent(new Event('blur')))
  await expect(page.locator('.summary-card')).toBeVisible()
  const heartbeat = page.waitForRequest('**/api/study/heartbeat')
  await page.clock.runFor(60000)
  expect((await heartbeat).postDataJSON()).toEqual({})
  await expect.poll(() => calls.heartbeat).toBe(1)
  await expect(page.locator('.summary-card')).toBeVisible()
})

test('uncertain disconnect hides retained material; manual check restores without generation; confirmed expiry clears', async ({ page }) => {
  let unavailable = false
  let disconnected = false
  const calls = await synthetic(page, async route => {
    if (disconnected) { await route.abort(); return }
    await route.fulfill({ json: unavailable ? { status: 'rejected', code: 'unavailable' } : { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary() }) } })
  })
  await start(page)
  disconnected = true
  await page.evaluate(() => { window.dispatchEvent(new Event('offline')); window.dispatchEvent(new Event('online')) })
  await expect(page.locator('.summary-card')).toHaveCount(0)
  await expect(page.getByRole('button', { name: 'Check session' })).toBeVisible()
  disconnected = false
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
  expect(calls.start).toBe(1)
  unavailable = true
  await page.evaluate(() => { window.dispatchEvent(new Event('offline')); window.dispatchEvent(new Event('focus')) })
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeVisible()
  await expect(page.getByRole('checkbox')).not.toBeChecked()
})

test('suspended clock/wake validates before reuse and confirmed expiry clears', async ({ page }) => {
  await page.clock.install()
  let rejected = false
  const calls = await synthetic(page, async route => route.fulfill({ json: rejected ? { status: 'rejected', code: 'unavailable' } :
    { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary() }) } }))
  await start(page)
  rejected = true
  await page.clock.setSystemTime(new Date(Date.now() + 31 * 60000))
  await page.evaluate(() => window.dispatchEvent(new Event('focus')))
  await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeVisible()
  expect(calls.heartbeat).toBe(0)
  expect(calls.start).toBe(1)
})

test('reload and two real tabs never share identities or settings; cost files remain unchanged', async ({ page, context }) => {
  const costs = new URL('../../.local/ai-study-buddy-costs/costs.json', import.meta.url)
  const before = await readFile(costs).catch(() => null)
  await start(page, 'nb', 'brief')
  const other = await context.newPage()
  await start(other, 'en', 'detailed')
  await expect(page.locator('.summary-card')).toHaveAttribute('lang', 'nb')
  await expect(other.locator('.summary-card')).toHaveAttribute('lang', 'en')
  await end(other)
  await expect(page.locator('.summary-card')).toBeVisible()
  await page.reload()
  await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeVisible()
  await expect(page.getByRole('checkbox')).not.toBeChecked()
  await expect(page.getByRole('combobox').first()).toHaveValue('')
  expect(await page.evaluate(async () => ({ local: localStorage.length, session: sessionStorage.length,
    databases: (await indexedDB.databases()).length, workers: (await navigator.serviceWorker.getRegistrations()).length }))).toEqual({ local: 0, session: 0, databases: 0, workers: 0 })
  expect(await readFile(costs).catch(() => null)).toEqual(before)
})

test('failed validation preserves the accepted bundle and reading position; later acceptance while Home never forces navigation', async ({ page }) => {
  let mode: 'accepted' | 'fail' | 'delay' = 'accepted'
  let release: (() => void) | undefined
  const calls = await synthetic(page, async route => {
    if (mode === 'fail') { await route.abort(); return }
    if (mode === 'delay') await new Promise<void>(resolve => { release = resolve })
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary() }) } })
  })
  await start(page)
  const accepted = await page.locator('.summary-card').innerText()
  await page.evaluate(() => window.scrollTo(0, 200))
  const position = await page.evaluate(() => scrollY)
  mode = 'fail'
  await page.evaluate(() => { window.dispatchEvent(new Event('offline')); window.dispatchEvent(new Event('online')) })
  await expect(page.getByRole('button', { name: 'Check session' })).toBeVisible()
  await expect(page.locator('.summary-card')).toHaveCount(0)
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('.study-status')).toContainText('needs a local connection check')
  mode = 'accepted'
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
  expect(await page.locator('.summary-card').innerText()).toBe(accepted)
  await expect.poll(() => page.evaluate(() => scrollY)).toBe(position)
  mode = 'fail'
  await page.evaluate(() => { window.dispatchEvent(new Event('offline')); window.dispatchEvent(new Event('online')) })
  await expect(page.getByRole('button', { name: 'Check session' })).toBeVisible()
  mode = 'delay'
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect.poll(() => !!release).toBeTruthy()
  await page.getByRole('link', { name: 'Home', exact: true }).click()
  release!()
  await expect(page.getByRole('button', { name: 'Continue studying' })).toBeEnabled()
  await expect(page.getByRole('heading', { name: 'Your study session' })).toBeVisible()
  await expect(page.locator('.summary-card')).toBeHidden()
  await page.getByRole('button', { name: 'Continue studying' }).click()
  expect(await page.locator('.summary-card').innerText()).toBe(accepted)
  expect(calls.create).toBe(1)
  expect(calls.start).toBe(1)
})

test('no-attempt admission can be revalidated and manually retried without accepting untracked results', async ({ page }) => {
  let attempts = 0
  const calls = await synthetic(page, async route => {
    await route.fulfill({ json: { status: 'active', session: attempts === 1 ? session() :
      session({ attempt: { id: attempt, status: 'accepted' }, summary: summary() }) } })
  })
  await page.route('**/api/study/summary', async route => {
    attempts += 1
    if (attempts === 1) {
      // The service never received this request; revalidation legitimately has no attempt.
      await route.abort()
    } else await route.fulfill({ json: { status: 'loading', attemptId: attempt, lease } })
  })
  await page.goto('/')
  await choose(page)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.getByRole('button', { name: 'Try again' })).toBeVisible()
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('.study-status')).toContainText('Your session is available')
  await page.getByRole('button', { name: 'Try again' }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
  expect(calls.create).toBe(1)
  expect(attempts).toBe(2)
})

test('a genuinely delayed renewal cannot add its network round trip to the local lease', async ({ page }) => {
  await page.clock.install()
  let release: (() => void) | undefined
  await synthetic(page)
  await page.route('**/api/study/heartbeat', async route => {
    await new Promise<void>(resolve => { release = resolve })
    await route.fulfill({ json: { status: 'renewed', lease: { heartbeatIntervalMs: 60000, remainingMs: 1000 } } })
  })
  await start(page)
  await page.clock.runFor(60000)
  await expect.poll(() => !!release).toBeTruthy()
  // Longer than the reported remaining duration but shorter than the 10s request bound.
  await page.clock.runFor(2000)
  release!()
  await expect(page.getByRole('button', { name: 'Check session' })).toBeVisible()
  await expect(page.locator('.summary-card')).toHaveCount(0)
})

test('explicit Home during the first delayed read wins over initial Summary destination intent', async ({ page }) => {
  let release: (() => void) | undefined
  const calls = await synthetic(page, async route => {
    await new Promise<void>(resolve => { release = resolve })
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary() }) } })
  })
  await page.goto('/')
  await choose(page)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect.poll(() => !!release).toBeTruthy()
  await page.getByRole('link', { name: 'Home', exact: true }).click()
  await expect(page.getByRole('heading', { name: 'Your study session' })).toBeFocused()
  release!()
  await expect(page.getByRole('button', { name: 'Continue studying' })).toBeEnabled()
  await expect(page.getByRole('heading', { name: 'Your study session' })).toBeFocused()
  await expect(page.locator('.summary-card')).toBeHidden()
  await page.getByRole('button', { name: 'Continue studying' }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
  await expect(page.getByRole('heading', { level: 1 })).toBeFocused()
  expect(calls).toMatchObject({ create: 1, start: 1, read: 1 })
})

test('queued focus callbacks cannot change superseded view intent or an ended/new generation', async ({ page }) => {
  await synthetic(page)
  await start(page)
  await expect(page.getByRole('heading', { level: 1 })).toBeFocused()
  // Hold actual application RAF callbacks so older callbacks can be delivered
  // after later navigation and after a fully ended/new session generation.
  await page.evaluate(() => {
    const scope = window as typeof window & {
      heldFocusFrames: FrameRequestCallback[]; originalFrame: typeof requestAnimationFrame
    }
    scope.heldFocusFrames = []
    scope.originalFrame = window.requestAnimationFrame
    window.requestAnimationFrame = callback => scope.heldFocusFrames.push(callback)
  })
  await page.getByRole('link', { name: 'Home', exact: true }).evaluate(link => (link as HTMLAnchorElement).click())
  await expect(page.getByRole('heading', { name: 'Your study session' })).toBeVisible()
  await page.getByRole('button', { name: 'Continue studying' }).evaluate(button => (button as HTMLButtonElement).click())
  await expect(page.locator('.summary-card')).toBeVisible()
  const position = await page.evaluate(() => {
    document.getElementById('summary-title')!.focus({ preventScroll: true })
    window.scrollTo(0, 100)
    return scrollY
  })
  expect(position).toBeGreaterThan(0)
  await page.evaluate(() => {
    const scope = window as typeof window & { heldFocusFrames: FrameRequestCallback[] }
    scope.heldFocusFrames.shift()!(performance.now())
  })
  expect(await page.evaluate(() => scrollY)).toBe(position)
  await expect(page.getByRole('heading', { level: 1 })).toBeFocused()
  await page.getByRole('button', { name: 'New session', exact: true }).evaluate(button => (button as HTMLButtonElement).click())
  await page.getByRole('button', { name: 'Start new session', exact: true }).evaluate(button => (button as HTMLButtonElement).click())
  await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeVisible()
  await page.evaluate(() => {
    const scope = window as typeof window & { originalFrame: typeof requestAnimationFrame }
    window.requestAnimationFrame = scope.originalFrame
  })
  await choose(page)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
  await expect(page.getByRole('heading', { level: 1 })).toBeFocused()
  const newPosition = await page.evaluate(() => { scrollTo(0, 100); return scrollY })
  await page.evaluate(() => {
    const scope = window as typeof window & { heldFocusFrames: FrameRequestCallback[] }
    for (const callback of scope.heldFocusFrames.splice(0)) callback(performance.now())
  })
  expect(await page.evaluate(() => scrollY)).toBe(newPosition)
  await expect(page.getByRole('heading', { level: 1 })).toBeFocused()
})

async function visibility(page: Page, value: 'hidden' | 'visible') {
  await page.evaluate(state => {
    Object.defineProperty(document, 'visibilityState', { configurable: true, get: () => state })
    document.dispatchEvent(new Event('visibilitychange'))
  }, value)
}

for (const interruption of ['disconnect', 'visibility'] as const) {
  test(`review: ${interruption} during pending saved start retains returned attempt for manual validation`, async ({ page }) => {
    let release: (() => void) | undefined
    const calls = await synthetic(page)
    let attempts = 0
    await page.route('**/api/study/summary', async route => {
      attempts += 1
      await new Promise<void>(resolve => { release = resolve })
      await route.fulfill({ json: { status: 'loading', attemptId: attempt, lease } })
    })
    await page.goto('/')
    await choose(page)
    await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
    await expect.poll(() => !!release).toBeTruthy()
    if (interruption === 'disconnect') await page.evaluate(() => window.dispatchEvent(new Event('offline')))
    else { await visibility(page, 'hidden'); await visibility(page, 'visible') }
    await expect(page.locator('.summary-card')).toHaveCount(0)
    release!()
    await expect(page.getByRole('button', { name: 'Check session' })).toBeVisible()
    expect(calls.read).toBe(0)
    await page.getByRole('button', { name: 'Check session' }).click()
    await expect(page.locator('.summary-card')).toBeVisible()
    expect(attempts).toBe(1)
    expect(calls).toMatchObject({ create: 1, read: 1 })
  })
}

test('review: visibility wake during outstanding read withholds that material until validated', async ({ page }) => {
  let release: (() => void) | undefined
  const calls = await synthetic(page, async (route, count) => {
    if (count === 1) await new Promise<void>(resolve => { release = resolve })
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary() }) } })
  })
  await page.goto('/')
  await choose(page)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect.poll(() => !!release).toBeTruthy()
  await visibility(page, 'hidden')
  await visibility(page, 'visible')
  release!()
  await expect(page.getByRole('button', { name: 'Check session' })).toBeVisible()
  await expect(page.locator('.summary-card')).toHaveCount(0)
  expect(calls.read).toBe(1)
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
  expect(calls).toMatchObject({ create: 1, start: 1, read: 2 })
})

test('review: hide/show before admission does not suppress quiet heartbeat', async ({ page }) => {
  await page.clock.install()
  const calls = await synthetic(page)
  await page.goto('/')
  await visibility(page, 'hidden')
  await visibility(page, 'visible')
  await choose(page)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
  await page.clock.runFor(60000)
  await expect.poll(() => calls.heartbeat).toBe(1)
  expect(calls.read).toBe(1)
  await expect(page.locator('.summary-card')).toBeVisible()
})

test('review: confirmed invalidity returns reader focus and scroll to empty Home', async ({ page }) => {
  await page.clock.install()
  await synthetic(page)
  await page.route('**/api/study/heartbeat', route => route.fulfill({ json: { status: 'rejected', code: 'unavailable' } }))
  await start(page)
  await page.evaluate(() => { document.getElementById('summary-title')!.focus(); scrollTo(0, 250) })
  await page.clock.runFor(60000)
  await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeFocused()
  expect(await page.evaluate(() => scrollY)).toBe(0)
  await expect(page.getByRole('checkbox')).not.toBeChecked()
})

test('review: pending Home confirmation closes when first acceptance changes its visible destination', async ({ page }) => {
  let release: (() => void) | undefined
  await synthetic(page, async route => {
    await new Promise<void>(resolve => { release = resolve })
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary() }) } })
  })
  await page.goto('/')
  await choose(page)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect.poll(() => !!release).toBeTruthy()
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await expect(page.getByRole('dialog')).toBeVisible()
  release!()
  await expect(page.getByRole('dialog')).toHaveCount(0)
  await expect(page.getByRole('heading', { name: 'Summary', exact: true, level: 1 })).toBeFocused()
  await expect(page.locator('.summary-card')).toBeVisible()
})

test('review: expired Summary confirmation closes and returns focus to empty Home', async ({ page }) => {
  await page.clock.install()
  await synthetic(page)
  await page.route('**/api/study/heartbeat', route => route.fulfill({ json: { status: 'rejected', code: 'unavailable' } }))
  await start(page)
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await expect(page.getByRole('button', { name: 'Cancel', exact: true })).toBeFocused()
  await page.clock.runFor(60000)
  await expect(page.getByRole('dialog')).toHaveCount(0)
  await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeFocused()
  expect(await page.evaluate(() => scrollY)).toBe(0)
  await expect(page.getByRole('checkbox')).not.toBeChecked()
})

for (const property of ['constructor', '__proto__', 'toString', 'hasOwnProperty']) {
  test(`review: JSON-owned ${property} is rejected as an extra schema property`, async ({ page }) => {
    await synthetic(page, async route => {
      const view = session({ attempt: { id: attempt, status: 'accepted' }, summary: summary() })
      // Define an actual own JSON property, including __proto__ (not its setter).
      Object.defineProperty(view, property, { enumerable: true, value: { unexpected: true } })
      await route.fulfill({ body: JSON.stringify({ status: 'active', session: view }), contentType: 'application/json' })
    })
    await page.goto('/')
    await choose(page)
    await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
    await expect(page.locator('.study-status')).toContainText('local study request failed')
    await expect(page.locator('.summary-card')).toHaveCount(0)
  })
}

test('review: admission timeout retry survives a late original admission and ends only its handle', async ({ page }) => {
  await page.clock.install()
  const newHandle = 'n'.repeat(43)
  let admissions = 0
  let release: (() => void) | undefined
  const ended: string[] = []
  await synthetic(page)
  await page.route('**/api/study/sessions', async route => {
    admissions += 1
    const old = admissions === 1
    if (old) await new Promise<void>(resolve => { release = resolve })
    await route.fulfill({ json: { status: 'created', sessionHandle: old ? handle : newHandle,
      session: session({ documentInstanceId: (old ? 'd' : 'n').repeat(43) }) } })
  })
  await page.route('**/api/study/session', route => route.fulfill({ json: { status: 'active', session:
    session({ documentInstanceId: 'n'.repeat(43), attempt: { id: attempt, status: 'accepted' }, summary: summary() }) } }))
  await page.route('**/api/study/end', async route => {
    ended.push(route.request().headers()['x-study-session'])
    await route.fulfill({ json: { status: 'ended' } })
  })
  await page.goto('/')
  await choose(page)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect.poll(() => !!release).toBeTruthy()
  await page.clock.runFor(10000)
  await expect(page.locator('.study-status')).toContainText('did not respond')
  await page.getByRole('button', { name: 'Try again' }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
  release!()
  await expect.poll(() => ended).toEqual([handle])
  await expect(page.locator('.summary-card')).toBeVisible()
  expect(admissions).toBe(2)
  const heartbeat = page.waitForRequest('**/api/study/heartbeat')
  // Admission already advanced 10s; stop at the next 60s heartbeat rather
  // than also advancing its network timeout before the route can respond.
  await page.clock.runFor(50000)
  expect((await heartbeat).headers()['x-study-session']).toBe(newHandle)
  await expect(page.locator('.summary-card')).toBeVisible()
})

test('review: unreachable end keeps fresh empty Home and rejects late material', async ({ page }) => {
  let release: (() => void) | undefined
  await synthetic(page, async route => {
    await new Promise<void>(resolve => { release = resolve })
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: summary() }) } }).catch(() => {})
  })
  let endCalls = 0
  await page.route('**/api/study/end', async route => { endCalls += 1; await route.abort() })
  await page.goto('/')
  await choose(page)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect.poll(() => !!release).toBeTruthy()
  await end(page)
  await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeFocused()
  for (const select of await page.getByRole('combobox').all()) await expect(select).toHaveValue('')
  await expect(page.getByRole('checkbox')).not.toBeChecked()
  release!()
  await expect.poll(() => endCalls).toBe(1)
  await expect(page.locator('.summary-card')).toHaveCount(0)
  await expect(page.getByRole('checkbox')).not.toBeChecked()
})

test('review: heartbeat transport failure alone hides material until manual recovery without generation', async ({ page }) => {
  await page.clock.install()
  const calls = await synthetic(page)
  await page.route('**/api/study/heartbeat', route => route.abort())
  await start(page)
  await page.clock.runFor(60000)
  await expect(page.locator('.summary-card')).toHaveCount(0)
  await expect(page.getByRole('button', { name: 'Summary', exact: true })).toBeDisabled()
  await expect(page.getByRole('button', { name: 'Continue studying' })).toBeDisabled()
  await expect(page.getByRole('button', { name: 'Check session' })).toBeVisible()
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
  expect(calls).toMatchObject({ create: 1, start: 1, read: 2 })
})
