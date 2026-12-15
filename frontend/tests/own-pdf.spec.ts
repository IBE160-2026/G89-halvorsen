import { test, expect, type Page, type APIRequestContext } from '@playwright/test'
import AxeBuilder from '@axe-core/playwright'

test.beforeEach(async ({ request }) => { await request.post('/__fixture/config', { data: {} }) })
test.afterEach(async ({ request }) => { await request.post('/__fixture/config', { data: {} }) })
async function configure(request: APIRequestContext, scenario: string, delay = 0) { await request.post('/__fixture/config', { data: { scenario, delay } }) }
async function counts(request: APIRequestContext) { return (await request.get('/__fixture/state')).json() }
async function choose(page: Page, request: APIRequestContext, language = 'en', detail = 'brief', fileName = 'Owned useful fixture.pdf', navigate = true) {
  if (navigate) await page.goto('/')
  await expect(page.getByText('Own PDF · Temporary study session')).toBeVisible()
  const pdf = await (await request.get('/__fixture/pdf')).body()
  // Setting files through the driver bypasses the native click, so start the
  // ordinary picker once before supplying the owned device-file fixture.
  await page.locator('#own-document').dispatchEvent('click')
  await page.locator('#own-document').setInputFiles({ name: fileName, mimeType: 'application/pdf', buffer: pdf })
  await page.getByLabel('Study language', { exact: true }).selectOption(language)
  await page.getByLabel('Summary detail', { exact: true }).selectOption(detail)
  await expect(page.getByRole('button', { name: 'Generate Summary', exact: true })).toBeDisabled()
  await page.getByRole('checkbox').check()
}
async function start(page: Page, request: APIRequestContext, language = 'en', detail = 'brief') {
  await choose(page, request, language, detail)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('#summary-title')).toBeVisible()
}
async function inspect(page: Page) {
  const trigger = page.getByRole('button', { name: /View source/ }).first()
  await trigger.click()
  await expect(page.getByRole('dialog').locator('mark')).toHaveText('Owned useful text.')
  await page.keyboard.press('Escape')
  await expect(trigger).toBeFocused()
}
for (const language of ['nb', 'en']) for (const detail of ['brief', 'detailed']) for (const order of ['quiz-first', 'cards-first']) {
  test(`own PDF ${language}/${detail}/${order}: one startup and explicit practice`, async ({ page, request }) => {
    await start(page, request, language, detail)
    await expect(page.locator('.summary-card')).toHaveAttribute('lang', language)
    await expect(page.locator('.document-info').filter({ visible: true })).toContainText('Owned useful fixture.pdf')
    await inspect(page)
    const practice = async (kind: 'quiz' | 'flashcards') => {
      await page.getByRole('button', { name: kind === 'quiz' ? 'Quiz' : 'Flashcards', exact: true }).click()
      let c = await counts(request); expect(c[kind]).toBe(0)
      await page.getByRole('button', { name: kind === 'quiz' ? 'Generate Quiz' : 'Generate Flashcards', exact: true }).click()
      if (kind === 'quiz') {
        await expect(page.locator('#quiz-question')).toHaveText('Owned question?')
        await page.getByRole('radio').nth(1).check()
        await page.getByRole('button', { name: 'Confirm answer', exact: true }).click()
        await inspect(page)
        await page.getByRole('button', { name: 'See results', exact: true }).click()
        await expect(page.locator('#quiz-score')).toHaveText('0/1 correct · 0%')
        await page.getByRole('button', { name: 'Restart same Quiz', exact: true }).click()
        await expect(page.getByRole('radio', { checked: true })).toHaveCount(0)
        await page.getByRole('radio').first().check()
      } else {
        await expect(page.locator('#card-prompt')).toHaveText('Owned card?')
        await page.getByRole('button', { name: 'Reveal answer', exact: true }).click()
        await inspect(page)
        await expect(page.locator('#card-answer')).toBeVisible()
        await page.getByRole('button', { name: 'Finish cards', exact: true }).click()
        await page.getByRole('button', { name: 'Restart the same cards', exact: true }).click()
        await expect(page.getByRole('button', { name: 'Reveal answer', exact: true })).toBeVisible()
      }
    }
    for (const kind of order === 'quiz-first' ? ['quiz', 'flashcards'] as const : ['flashcards', 'quiz'] as const) await practice(kind)
    await page.getByRole('link', { name: 'Home', exact: true }).click()
    await expect(page.locator('.document-info').filter({ visible: true })).toContainText(detail === 'brief' ? 'Brief' : 'Detailed')
    await page.getByRole('button', { name: 'Continue studying', exact: true }).click()
    const c = await counts(request)
    expect([c.registrations, c.uploads, c.preparations, c.summary, c.quiz, c.flashcards, c.dispatches, c.rawCopies]).toEqual([1, 1, 1, 1, 1, 1, 3, 0])
    expect(await page.evaluate(() => [localStorage.length, sessionStorage.length])).toEqual([0, 0])
  })
}

test('reselection, double activation, cancel and confirmed ending release startup', async ({ page, request }) => {
  await choose(page, request)
  await page.locator('#own-document').dispatchEvent('click')
  await expect(page.getByRole('checkbox')).not.toBeChecked()
  await expect(page.getByRole('button', { name: 'Generate Summary', exact: true })).toBeDisabled()
  const pdf = await (await request.get('/__fixture/pdf')).body()
  await page.locator('#own-document').setInputFiles({ name: 'Owned useful fixture.pdf', mimeType: 'application/pdf', buffer: pdf })
  await page.getByRole('checkbox').check()
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).evaluate(button => { (button as HTMLButtonElement).click(); (button as HTMLButtonElement).click() })
  await expect(page.locator('#summary-title')).toBeVisible()
  await page.locator('.summary-card').getByRole('button', { name: 'New session', exact: true }).click()
  await page.keyboard.press('Escape')
  await expect(page.locator('.summary-card').getByRole('button', { name: 'New session', exact: true })).toBeFocused()
  expect((await counts(request)).ends).toBe(0)
  await page.locator('.summary-card').getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Start new session', exact: true }).click()
  await expect(page.locator('#own-document')).toBeVisible()
  await expect(page.getByRole('checkbox')).not.toBeChecked()
  expect(await page.locator('#own-document').inputValue()).toBe('')
  expect((await counts(request)).summary).toBe(1)
})

for (const scenario of ['busy-once', 'invalid-once']) test(`${scenario}: manual retry reuses accepted source`, async ({ page, request }) => {
  await configure(request, scenario)
  await choose(page, request)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.getByRole('button', { name: 'Try again', exact: true })).toBeVisible()
  expect((await counts(request)).summary).toBe(1)
  await page.getByRole('button', { name: 'Try again', exact: true }).click()
  await expect(page.locator('#summary-title')).toBeVisible()
  const c = await counts(request)
  expect([c.registrations, c.uploads, c.preparations, c.summary]).toEqual([1, 1, 1, 2])
})

test('setup guidance has no automatic retry or substituted saved success', async ({ page, request }) => {
  await configure(request, 'setup')
  await choose(page, request)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.getByRole('status').filter({ hasText: 'current setup' })).toBeVisible()
  await expect(page.getByRole('button', { name: 'Try again', exact: true })).toHaveCount(0)
  expect((await counts(request)).dispatches).toBe(0)
})

test('damaged PDF fails visibly without publishing fragments or reading it again', async ({ page, request }) => {
  await observeFile(page)
  await choose(page, request)
  await page.locator('#own-document').dispatchEvent('click')
  await page.locator('#own-document').setInputFiles({ name: 'Owned damaged.pdf', mimeType: 'application/pdf', buffer: Buffer.from('%PDF-1.7\nOwned damaged input') })
  await page.getByRole('checkbox').check()
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.getByRole('status').filter({ hasText: 'damaged' })).toBeVisible()
  await releasedFile(page)
  const c = await counts(request); expect([c.summary, c.dispatches, c.rawCopies]).toEqual([0, 0, 0])
})

test('lost generation reply recovers only by GET without another intent', async ({ page, request }) => {
  let lost = false
  await page.route('**/api/study/summary', async route => { await route.fetch(); lost = true; await route.abort() })
  await choose(page, request)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.getByRole('button', { name: 'Check session', exact: true })).toBeVisible()
  await page.getByRole('button', { name: 'Check session', exact: true }).click()
  await expect(page.locator('#summary-title')).toBeVisible()
  expect(lost).toBe(true); expect((await counts(request)).summary).toBe(1)
})

test('late admitted generation reply cannot publish or navigate into a newer startup', async ({ page, request }) => {
  let release!: () => void, admitted!: () => void, first = true
  const gate = new Promise<void>(resolve => { release = resolve })
  const arrived = new Promise<void>(resolve => { admitted = resolve })
  await page.route('**/api/study/summary', async route => {
    const response = await route.fetch()
    if (first) { first = false; admitted(); await gate }
    await route.fulfill({ response }).catch(() => {})
  })
  await choose(page, request)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await arrived
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Start new session', exact: true }).click()
  await expect.poll(async () => (await counts(request)).ends).toBe(1)
  await choose(page, request, 'nb', 'detailed', 'New owned fixture.pdf', false)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('#summary-title')).toBeVisible()
  await page.getByRole('link', { name: 'Home', exact: true }).click()
  release()
  await expect(page.locator('#home-title')).toBeVisible()
  await expect(page.locator('.document-info').filter({ visible: true })).toContainText('New owned fixture.pdf')
  await page.getByRole('button', { name: 'Continue studying', exact: true }).click()
  await expect(page.locator('.summary-card')).toHaveAttribute('lang', 'nb')
  expect((await counts(request)).summary).toBe(2)
})

for (const kind of ['quiz', 'flashcards'] as const) for (const scenario of ['reduced', 'zero', 'malformed-sources']) test(`${scenario} ${kind}: atomic practice acceptance preserves other material`, async ({ page, request }) => {
  await start(page, request)
  const summaryText = await page.locator('.summary-reading').textContent()
  const other = kind === 'quiz' ? 'flashcards' : 'quiz'
  await page.getByRole('button', { name: other === 'quiz' ? 'Quiz' : 'Flashcards', exact: true }).click()
  await page.getByRole('button', { name: other === 'quiz' ? 'Generate Quiz' : 'Generate Flashcards', exact: true }).click()
  if (other === 'quiz') { await expect(page.locator('#quiz-question')).toBeVisible(); await page.getByRole('radio').nth(1).check() }
  else { await expect(page.locator('#card-prompt')).toBeVisible(); await page.getByRole('button', { name: 'Reveal answer', exact: true }).click() }
  await request.post('/__fixture/outcome', { data: { target: kind, scenario } })
  await page.getByRole('button', { name: kind === 'quiz' ? 'Quiz' : 'Flashcards', exact: true }).click()
  await page.getByRole('button', { name: kind === 'quiz' ? 'Generate Quiz' : 'Generate Flashcards', exact: true }).click()
  if (scenario === 'reduced') await expect(page.locator(kind === 'quiz' ? '.quiz-progress' : '.card-progress')).toContainText(kind === 'quiz' ? 'Question 1 of 1' : 'Card 1 of 1')
  else { await expect(page.getByRole('button', { name: 'Try again', exact: true })).toBeVisible(); await expect(page.locator(kind === 'quiz' ? '#quiz-question' : '#card-prompt')).toHaveCount(0) }
  await page.getByRole('button', { name: 'Summary', exact: true }).click()
  expect(await page.locator('.summary-reading').textContent()).toBe(summaryText)
  await page.getByRole('button', { name: other === 'quiz' ? 'Quiz' : 'Flashcards', exact: true }).click()
  if (other === 'quiz') await expect(page.getByRole('radio').nth(1)).toBeChecked()
  else { await expect(page.locator('#card-prompt')).toBeVisible(); await expect(page.getByRole('button', { name: 'Reveal answer', exact: true })).toBeVisible() }
  const c = await counts(request)
  expect([c.registrations, c.uploads, c.preparations, c.summary, c.quiz, c.flashcards, c.dispatches]).toEqual([1, 1, 1, 1, 1, 1, 3])
})

test('320px, zoom, keyboard, dialog focus and axe preserve the approved reader', async ({ page, request }, testInfo) => {
  await page.setViewportSize({ width: 320, height: 800 })
  await page.emulateMedia({ reducedMotion: 'reduce' })
  await choose(page, request, 'en', 'brief', `Owned-${'VeryLong'.repeat(30)}.pdf`)
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true)
  await page.screenshot({ path: testInfo.outputPath('own-home-320.png'), fullPage: true })
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('#summary-title')).toBeFocused()
  await expect(page.locator('.summary-reading')).toHaveCSS('font-size', '17px')
  await expect(page.locator('.summary-reading')).toHaveCSS('line-height', '30.6px')
  await page.screenshot({ path: testInfo.outputPath('own-summary-320.png'), fullPage: true })
  await page.setViewportSize({ width: 1280, height: 900 })
  await page.evaluate(() => { document.documentElement.style.zoom = '2' })
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true)
  await page.evaluate(() => { document.documentElement.style.zoom = '' })
  await page.setViewportSize({ width: 320, height: 800 })
  await inspect(page)
  await page.locator('.summary-card').getByRole('button', { name: 'New session', exact: true }).click()
  await expect(page.getByRole('button', { name: 'Cancel', exact: true })).toBeFocused()
  await page.keyboard.press('Shift+Tab')
  await expect(page.getByRole('button', { name: 'Start new session', exact: true })).toBeFocused()
  await page.screenshot({ path: testInfo.outputPath('own-confirm-320.png') })
  await page.keyboard.press('Escape')
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
  await page.getByRole('button', { name: 'Quiz', exact: true }).click()
  await page.getByRole('button', { name: 'Generate Quiz', exact: true }).click()
  await expect(page.locator('#quiz-question')).toBeVisible()
  await expect(page.locator('.quiz-progress')).toHaveCSS('text-align', 'center')
  await page.screenshot({ path: testInfo.outputPath('own-quiz-320.png'), fullPage: true })
  await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
  await page.getByRole('button', { name: 'Generate Flashcards', exact: true }).click()
  await expect(page.locator('#card-prompt')).toBeVisible()
  await expect(page.locator('.flashcard-face')).toHaveCSS('text-align', 'center')
  await expect(page.locator('.flashcards-page .document-info')).toHaveCSS('text-align', 'center')
  await page.screenshot({ path: testInfo.outputPath('own-cards-320.png'), fullPage: true })
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true)
  await page.getByRole('link', { name: 'Home', exact: true }).click()
  await expect(page.getByRole('button', { name: 'Continue studying', exact: true })).toHaveCSS('min-height', '56px')
  await expect(page.locator('#own-document')).toHaveCount(0)
})

test('lost upload response recovers through read-only preparation status, never a second body', async ({ page, request }) => {
  let uploads = 0
  await page.route('**/api/study/preparations/*/pdf', async route => { uploads++; await route.fetch(); await route.abort() })
  await start(page, request)
  expect(uploads).toBe(1)
  const c = await counts(request)
  expect([c.uploads, c.preparations, c.summary]).toEqual([1, 1, 1])
})

test('registration rejection releases the File and requires fresh acknowledgement', async ({ page, request }) => {
  await observeFile(page)
  await page.route('**/api/study/preparations', route => route.fulfill({ json: { status: 'failed', code: 'capacity' } }))
  await choose(page, request)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.getByRole('status').filter({ hasText: 'busy' })).toBeVisible()
  await expect(page.getByRole('checkbox')).not.toBeChecked()
  await releasedFile(page)
  expect((await counts(request)).uploads).toBe(0)
})

async function observeFile(page: Page) {
  await page.addInitScript(() => {
    const original = File.prototype.arrayBuffer
    File.prototype.arrayBuffer = function () {
      const observed = window as unknown as { __ownedFile: WeakRef<File>; __observedLiveFile: boolean }
      observed.__ownedFile = new WeakRef(this)
      observed.__observedLiveFile = observed.__ownedFile.deref() === this
      return original.call(this)
    }
  })
}
async function releasedFile(page: Page) {
  expect(await page.evaluate(() => (window as unknown as { __observedLiveFile: boolean }).__observedLiveFile)).toBe(true)
  expect(await page.evaluate(() => (window as unknown as { __ownedFile: WeakRef<File> }).__ownedFile instanceof WeakRef)).toBe(true)
  await page.requestGC()
  await expect.poll(async () => {
    await page.requestGC()
    return page.evaluate(() => !!(window as unknown as { __ownedFile: WeakRef<File> }).__ownedFile?.deref())
  }).toBe(false)
}

test('accepted extraction releases the browser File while retained sources remain usable', async ({ page, request }) => {
  await observeFile(page)
  await start(page, request)
  await releasedFile(page)
  await inspect(page)
})

test('ending during lost registration clears File before late handle disposal', async ({ page, request }) => {
  await observeFile(page)
  let release!: () => void, registered!: () => void
  const held = new Promise<void>(resolve => { release = resolve })
  const arrived = new Promise<void>(resolve => { registered = resolve })
  await page.route('**/api/study/preparations', async route => {
    const response = await route.fetch(); registered(); await held
    await route.fulfill({ response }).catch(() => {})
  })
  await choose(page, request)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await arrived
  expect(await page.evaluate(() => !!(window as unknown as { __ownedFile: WeakRef<File> }).__ownedFile.deref())).toBe(true)
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Start new session', exact: true }).click()
  await expect(page.locator('#own-document')).toBeVisible()
  await releasedFile(page)
  release()
  await expect.poll(async () => (await counts(request)).ends).toBe(1)
  const c = await counts(request)
  expect([c.uploads, c.preparations, c.summary]).toEqual([0, 0, 0])
})

test('first SourceReady cannot bind saved identity or dispatch a continuation', async ({ page, request }) => {
  await page.route('**/api/study/session', async route => {
    const response = await route.fetch(), body = await response.json()
    body.session.documentId = 'strategisk-ledelse-v2'
    await route.fulfill({ json: body })
  })
  await choose(page, request)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.getByRole('button', { name: 'Check session', exact: true })).toBeVisible()
  expect((await counts(request)).summary).toBe(0)
  await expect(page.locator('#summary-title')).toHaveCount(0)
})

test('late repeated SourceReady after confirmed ending cannot continue into a fresh session', async ({ page, request }) => {
  let release!: () => void, ready!: () => void, held = false
  const released = new Promise<void>(resolve => { release = resolve })
  const arrived = new Promise<void>(resolve => { ready = resolve })
  await page.route('**/api/study/preparations/*', async route => {
    const response = await route.fetch(), body = await response.json()
    if (!held && body.phase === 'source-ready') { held = true; ready(); await released }
    await route.fulfill({ json: body }).catch(() => {})
  })
  await choose(page, request)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await arrived
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Start new session', exact: true }).click()
  await expect.poll(async () => (await counts(request)).ends).toBe(1)
  release()
  await choose(page, request, 'en', 'brief', 'Owned useful fixture.pdf', false)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('#summary-title')).toBeVisible()
  const c = await counts(request)
  expect([c.registrations, c.uploads, c.preparations, c.summary]).toEqual([2, 2, 2, 1])
})

test('heartbeat runs during pending generation and wake reads server expiry', async ({ page, request }) => {
  await configure(request, 'normal', 2)
  await page.clock.install()
  await choose(page, request)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.getByRole('status').filter({ hasText: 'Generating summary' })).toBeVisible()
  await page.clock.fastForward(60000)
  await expect.poll(async () => (await counts(request)).heartbeats).toBe(1)
  await expect(page.locator('#summary-title')).toBeVisible()
  await page.route('**/api/study/session', route => route.fulfill({ json: { status: 'rejected', code: 'unavailable' } }))
  await page.clock.fastForward(80000)
  await page.evaluate(() => window.dispatchEvent(new Event('focus')))
  await expect(page.locator('#own-document')).toBeVisible()
  await expect(page.getByRole('checkbox')).not.toBeChecked()
  await expect(page.locator('#summary-title')).toHaveCount(0)
})

test('unavailable capability fails visibly with no saved substitution', async ({ page, request }) => {
  await page.route('**/api/study/capability', route => route.abort())
  await page.goto('/')
  await expect(page.getByRole('status').filter({ hasText: 'Study setup is unavailable' })).toBeVisible()
  await expect(page.getByRole('button', { name: 'Generate Summary', exact: true })).toBeDisabled()
  expect((await counts(request)).registrations).toBe(0)
})


test('ending a held heartbeat releases its lock without changing the next session heartbeat owner', async ({ page, request }) => {
  await page.clock.install()
  let releaseOld!: () => void, releaseNew!: () => void, heartbeats = 0
  const oldGate = new Promise<void>(resolve => { releaseOld = resolve })
  const newGate = new Promise<void>(resolve => { releaseNew = resolve })
  await page.route('**/api/study/heartbeat', async route => {
    heartbeats++
    const ordinal = heartbeats, response = await route.fetch()
    if (ordinal === 1) await oldGate
    if (ordinal === 2) await newGate
    await route.fulfill({ response }).catch(() => {})
  })
  await start(page, request)
  await page.clock.fastForward(60000)
  await expect.poll(() => heartbeats).toBe(1)
  await page.locator('.summary-card').getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Start new session', exact: true }).click()
  await expect.poll(async () => (await counts(request)).ends).toBe(1)
  await choose(page, request, 'en', 'brief', 'Owned useful fixture.pdf', false)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('#summary-title')).toBeVisible()
  await page.clock.fastForward(60000)
  await expect.poll(() => heartbeats).toBe(2)
  releaseOld()
  await page.clock.runFor(1000)
  expect(heartbeats).toBe(2)
  await expect(page.locator('#summary-title')).toBeVisible()
  const renewed = page.waitForResponse('**/api/study/heartbeat')
  releaseNew()
  await renewed
  await page.clock.fastForward(60000)
  await expect.poll(() => heartbeats).toBe(3)
  await expect(page.locator('#summary-title')).toBeVisible()
})


test('manual retry from another view targets only the failed Summary operation', async ({ page, request }) => {
  await configure(request, 'busy-once')
  await choose(page, request)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.getByRole('button', { name: 'Try again', exact: true })).toBeVisible()
  await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
  await page.getByRole('button', { name: 'Generate Flashcards', exact: true }).click()
  await expect(page.locator('#card-prompt')).toBeVisible()
  await page.getByRole('button', { name: 'Try again', exact: true }).click()
  await expect(page.getByRole('button', { name: 'Summary', exact: true })).toBeEnabled()
  await expect(page.locator('#card-prompt')).toBeVisible()
  await expect(page.locator('#summary-title')).not.toBeVisible()
  const c = await counts(request)
  expect([c.summary, c.flashcards, c.registrations, c.uploads]).toEqual([2, 1, 1, 1])
})

for (const kind of ['summary', 'quiz', 'flashcards'] as const) test(`lost ${kind} admission loading then accepted uses GET-only recovery`, async ({ page, request }) => {
  if (kind !== 'summary') await start(page, request)
  let lost = false, firstRecovery = true, recoveryHandle = ''
  await page.route(`**/api/study/${kind}`, async route => { await route.fetch(); lost = true; await route.abort() })
  await page.route('**/api/study/session', async route => {
    const response = await route.fetch(), body = await response.json()
    if (lost && firstRecovery) {
      recoveryHandle = route.request().headers()['x-study-session']
      const attribute = kind === 'summary' ? 'attempt' : kind === 'quiz' ? 'quizAttempt' : 'flashcardAttempt'
      if (body.session?.[attribute]) { firstRecovery = false; body.session[attribute].status = 'loading'; body.session[attribute].code = null; body.session[kind] = null }
    }
    await route.fulfill({ json: body })
  })
  if (kind === 'summary') { await choose(page, request); await page.getByRole('button', { name: 'Generate Summary', exact: true }).click() }
  else { await page.getByRole('button', { name: kind === 'quiz' ? 'Quiz' : 'Flashcards', exact: true }).click(); await page.getByRole('button', { name: kind === 'quiz' ? 'Generate Quiz' : 'Generate Flashcards', exact: true }).click() }
  await page.getByRole('button', { name: 'Check session', exact: true }).click()
  await expect(page.getByRole('status').filter({ hasText: 'still running' })).toBeVisible()
  await expect.poll(async () => {
    const body = await (await request.get('/api/study/session', { headers: { 'X-Study-Session': recoveryHandle } })).json()
    return body.session[kind === 'summary' ? 'attempt' : kind === 'quiz' ? 'quizAttempt' : 'flashcardAttempt'].status
  }).toBe('accepted')
  await page.getByRole('button', { name: 'Check session', exact: true }).click()
  await expect(page.locator(kind === 'summary' ? '#summary-title' : kind === 'quiz' ? '#quiz-question' : '#card-prompt')).toBeVisible()
  const c = await counts(request)
  expect(c[kind]).toBe(1); expect(c.dispatches).toBe(kind === 'summary' ? 1 : 2)
})

for (const kind of ['summary', 'quiz', 'flashcards'] as const) for (const failure of ['preliminary-get', 'undelivered-post']) test(`confirmed non-admission ${kind}/${failure} offers only explicit retry`, async ({ page, request }) => {
  if (kind !== 'summary') await start(page, request)
  let failed = false, sessionReads = 0
  if (failure === 'undelivered-post') await page.route(`**/api/study/${kind}`, async route => { if (!failed) { failed = true; await route.abort() } else await route.continue() })
  else await page.route('**/api/study/session', async route => {
    sessionReads++
    // Initial Summary has one SourceReady identity GET before its preliminary GET.
    if (!failed && sessionReads === (kind === 'summary' ? 2 : 1)) { failed = true; await route.abort() } else await route.continue()
  })
  if (kind === 'summary') { await choose(page, request); await page.getByRole('button', { name: 'Generate Summary', exact: true }).click() }
  else { await page.getByRole('button', { name: kind === 'quiz' ? 'Quiz' : 'Flashcards', exact: true }).click(); await page.getByRole('button', { name: kind === 'quiz' ? 'Generate Quiz' : 'Generate Flashcards', exact: true }).click() }
  await page.getByRole('button', { name: 'Check session', exact: true }).click()
  await expect(page.getByRole('status').filter({ hasText: 'was not admitted' })).toBeVisible()
  const before = await counts(request)
  expect(before[kind]).toBe(0)
  await page.getByRole('button', { name: 'Try again', exact: true }).click()
  await expect(page.locator(kind === 'summary' ? '#summary-title' : kind === 'quiz' ? '#quiz-question' : '#card-prompt')).toBeVisible()
  const after = await counts(request)
  expect(after[kind]).toBe(1); expect([after.registrations, after.uploads, after.preparations]).toEqual([1, 1, 1])
})

test('preparation read failure Check session resumes status without another upload', async ({ page, request }) => {
  let failed = false
  await page.route('**/api/study/preparations/*', async route => { if (!failed) { failed = true; await route.abort() } else await route.continue() })
  await choose(page, request)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await page.getByRole('button', { name: 'Check session', exact: true }).click()
  await expect(page.locator('#summary-title')).toBeVisible()
  const c = await counts(request); expect([c.registrations, c.uploads, c.preparations, c.summary]).toEqual([1, 1, 1, 1])
})

test('capability timeout shows unavailable guidance and cannot accept a late reply', async ({ page }) => {
  await page.clock.install()
  let release!: () => void
  const gate = new Promise<void>(resolve => { release = resolve })
  await page.route('**/api/study/capability', async route => { await gate; await route.fulfill({ json: { startup: 'own-pdf' } }).catch(() => {}) })
  await page.goto('/')
  await page.clock.fastForward(10001)
  await expect(page.getByRole('status').filter({ hasText: 'Study setup is unavailable' })).toBeVisible()
  release()
  await expect(page.locator('#own-document')).toHaveCount(0)
  await expect(page.getByRole('button', { name: 'Generate Summary', exact: true })).toBeDisabled()
})

test('Flashcards keeps pending preparation and terminal Summary setup guidance visible', async ({ page, request }) => {
  await configure(request, 'setup')
  let release!: () => void, seen!: () => void, held = false
  const gate = new Promise<void>(resolve => { release = resolve })
  const arrived = new Promise<void>(resolve => { seen = resolve })
  await page.route('**/api/study/preparations/*', async route => {
    if (!held) { held = true; seen(); await gate }
    await route.continue().catch(() => {})
  })
  await choose(page, request)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await arrived
  await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
  await expect(page.getByRole('button', { name: 'Generate Flashcards', exact: true })).toBeDisabled()
  await expect(page.getByRole('status').filter({ hasText: 'still being prepared' })).toBeVisible()
  release()
  await expect(page.getByRole('status').filter({ hasText: 'current setup' })).toBeVisible()
  await expect(page.getByRole('button', { name: 'Try again', exact: true })).toHaveCount(0)
  expect((await counts(request)).flashcards).toBe(0)
})

test('ended preparation final delay cannot clear a newer File or startup state', async ({ page, request }) => {
  await page.addInitScript(() => {
    const timeout = window.setTimeout.bind(window)
    let delays = 0
    window.setTimeout = ((handler: TimerHandler, delay?: number, ...args: unknown[]) => {
      if (delay === 250) {
        delays++
        if (delays === 270) {
          window.setTimeout = timeout
          ;(window as unknown as { __finishOldPreparation: () => void }).__finishOldPreparation = () => { if (typeof handler === 'function') handler(...args) }
          return timeout(() => {}, 600000)
        }
        return timeout(handler, 0, ...args)
      }
      return timeout(handler, delay, ...args)
    }) as typeof window.setTimeout
  })
  let firstAttempt = ''
  await page.route('**/api/study/preparations/*', async route => {
    const response = await route.fetch(), body = await response.json()
    firstAttempt ||= body.attemptId
    if (body.attemptId === firstAttempt) Object.assign(body, { phase: 'extracting', pageCount: null, notices: [], code: null, recovery: null })
    await route.fulfill({ json: body }).catch(() => {})
  })
  await choose(page, request)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect.poll(() => page.evaluate(() => typeof (window as unknown as { __finishOldPreparation?: () => void }).__finishOldPreparation), { timeout: 15000 }).toBe('function')
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Start new session', exact: true }).click()
  await expect.poll(async () => (await counts(request)).ends).toBe(1)
  await choose(page, request, 'en', 'brief', 'New selected fixture.pdf', false)
  await page.evaluate(() => (window as unknown as { __finishOldPreparation: () => void }).__finishOldPreparation())
  await expect(page.getByRole('button', { name: 'Check session', exact: true })).toHaveCount(0)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('#summary-title')).toBeVisible()
  expect((await counts(request)).summary).toBe(1)
})


for (const kind of ['protected', 'damaged', 'too-large']) {
  test(`manual PDF ${kind}: visible actionable failure and no false Continue`, async ({ page, request, baseURL }) => {
    await page.goto(new URL('/', 'http://localhost:' + new URL(baseURL!).port).href)
    await expect(page).toHaveURL(/http:\/\/127\.0\.0\.1:/)
    const raw = kind === 'damaged' ? Buffer.from('%PDF-1.7\nowned damaged fixture')
      : kind === 'too-large' ? Buffer.alloc(10485761, 32)
      : await (await request.get('/__fixture/pdf?kind=protected')).body()
    const chooser = page.waitForEvent('filechooser')
    await page.locator('#own-document').click()
    await (await chooser).setFiles({ name: `${kind}.pdf`, mimeType: 'application/pdf', buffer: raw })
    await page.getByLabel('Study language', { exact: true }).selectOption('nb')
    await page.getByLabel('Summary detail', { exact: true }).selectOption('brief')
    if (kind === 'too-large') {
      await expect(page.getByRole('status').filter({ hasText: '10 MiB' })).toBeVisible()
      await expect(page.getByRole('button', { name: 'Generate Summary', exact: true })).toBeDisabled()
      expect((await counts(request)).registrations).toBe(0)
      const replacement = page.waitForEvent('filechooser')
      await page.locator('#own-document').click()
      await (await replacement).setFiles({ name: 'upload-ok.pdf', mimeType: 'application/pdf', buffer: await (await request.get('/__fixture/pdf')).body() })
      await expect(page.getByRole('status').filter({ hasText: '10 MiB' })).toHaveCount(0)
      await expect(page.getByRole('checkbox')).not.toBeChecked()
      await expect(page.getByRole('button', { name: 'Generate Summary', exact: true })).toBeDisabled()
      await page.getByRole('checkbox').check()
      await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
      await expect(page.locator('#summary-title')).toBeVisible()
      await page.getByRole('button', { name: 'Quiz', exact: true }).click()
      await page.getByRole('button', { name: 'Generate Quiz', exact: true }).click()
      await expect(page.locator('#quiz-question')).toHaveText('Owned question?')
      await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
      await page.getByRole('button', { name: 'Generate Flashcards', exact: true }).click()
      await expect(page.locator('#card-prompt')).toHaveText('Owned card?')
    } else {
      await page.getByRole('checkbox').check()
      await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
      await expect(page.getByRole('status').filter({ hasText: kind === 'protected' ? 'password' : 'damaged' })).toBeVisible()
      await expect(page.getByText('No study material is available to continue yet.', { exact: false })).toBeVisible()
      await expect(page.getByRole('button', { name: 'Continue studying', exact: true })).toBeDisabled()
      expect((await counts(request)).dispatches).toBe(0)
    }
  })
}

const failureGuidance = [
  ['context-limit', 'current input limits'],
  ['cost-limit', 'current cost checks'],
  ['accounting', 'cost tracking could not be verified'],
  ['setup', 'current setup'],
  ['setup-admitted', 'current setup'],
] as const
for (const [scenario, message] of failureGuidance) for (const kind of ['summary', 'quiz', 'flashcards'] as const) {
  test(`${kind} ${scenario}: distinct guidance, no repeat, existing Summary preserved`, async ({ page, request }) => {
    await page.clock.install()
    if (kind === 'summary') {
      await configure(request, scenario)
      await choose(page, request)
    } else {
      await start(page, request)
      await request.post('/__fixture/outcome', { data: { scenario, target: kind } })
      await page.getByRole('button', { name: kind === 'quiz' ? 'Quiz' : 'Flashcards', exact: true }).click()
    }
    const before = await counts(request)
    await page.getByRole('button', { name: `Generate ${kind === 'summary' ? 'Summary' : kind === 'quiz' ? 'Quiz' : 'Flashcards'}`, exact: true }).click()
    const status = page.getByRole('status').filter({ hasText: message })
    await expect(status).toBeVisible()
    await expect(status).toContainText('study material is preserved')
    if (scenario.startsWith('setup')) await expect(status).toContainText('unverified cost tracking')
    await expect(page.getByRole('button', { name: 'Try again', exact: true })).toHaveCount(0)
    if (scenario.startsWith('context-')) {
      await expect(status).toContainText('Use New session to try a shorter PDF')
      await expect(status).not.toContainText('service setup')
    }
    const after = await counts(request)
    expect(after[kind]).toBe(before[kind] + 1)
    expect(after.dispatches).toBe(before.dispatches)
    expect(after.numeric).toEqual(before.numeric)
    // Neither waiting nor moving to another study view retries a blocked action.
    await page.clock.fastForward(10000)
    if (kind !== 'summary') {
      await page.getByRole('button', { name: 'Summary', exact: true }).click()
      await expect(page.locator('#summary-title')).toBeVisible()
      await inspect(page)
      await page.getByRole('button', { name: kind === 'quiz' ? 'Quiz' : 'Flashcards', exact: true }).click()
      await expect(page.getByRole('status').filter({ hasText: message })).toBeVisible()
    }
    const final = await counts(request)
    expect(final[kind]).toBe(after[kind])
    expect(final.dispatches).toBe(before.dispatches)
  })
}

test('context rejection permits a confirmed new session and a fresh explicit generation', async ({ page, request }) => {
  await configure(request, 'context-limit')
  await choose(page, request)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.getByRole('status').filter({ hasText: 'current input limits' })).toBeVisible()
  expect((await counts(request)).dispatches).toBe(0)
  await page.getByRole('button', { name: 'New session', exact: true }).first().click()
  await page.getByRole('button', { name: 'Start new session', exact: true }).click()
  await request.post('/__fixture/outcome', { data: { scenario: 'normal', target: 'summary' } })
  await choose(page, request, 'en', 'brief', 'Owned useful fixture.pdf', false)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('#summary-title')).toBeVisible()
  const c = await counts(request)
  expect([c.registrations, c.uploads, c.preparations, c.summary, c.dispatches]).toEqual([2, 2, 2, 2, 1])
})

test('blocked accounting stays explained across functions and a new session', async ({ page, request }) => {
  await start(page, request)
  await request.post('/__fixture/outcome', { data: { scenario: 'accounting', target: 'quiz' } })
  await page.getByRole('button', { name: 'Quiz', exact: true }).click()
  await page.getByRole('button', { name: 'Generate Quiz', exact: true }).click()
  await expect(page.getByRole('status').filter({ hasText: 'cost tracking could not be verified' })).toBeVisible()
  const before = await counts(request)
  await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
  const response = page.waitForResponse(reply => reply.url().endsWith('/api/study/flashcards') && reply.request().method() === 'POST')
  await page.getByRole('button', { name: 'Generate Flashcards', exact: true }).click()
  expect((await (await response).json()).code).toBe('setup-required')
  await expect(page.getByRole('status').filter({ hasText: 'cost tracking could not be verified' })).toBeVisible()
  const after = await counts(request)
  expect(after.flashcards).toBe(before.flashcards + 1)
  expect(after.dispatches).toBe(before.dispatches)
  expect(after.numeric).toEqual(before.numeric)
  await page.getByRole('button', { name: 'New session', exact: true }).first().click()
  await page.getByRole('button', { name: 'Start new session', exact: true }).click()
  await choose(page, request, 'en', 'brief', 'Owned useful fixture.pdf', false)
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.getByRole('status').filter({ hasText: 'current setup or unverified cost tracking' })).toBeVisible()
  const final = await counts(request)
  expect(final.dispatches).toBe(before.dispatches)
  expect(final.numeric).toEqual(before.numeric)
})

test('confirmed Quiz answer survives a context-limited Flashcards request', async ({ page, request }) => {
  await start(page, request)
  await page.getByRole('button', { name: 'Quiz', exact: true }).click()
  await page.getByRole('button', { name: 'Generate Quiz', exact: true }).click()
  await expect(page.locator('#quiz-question')).toBeVisible()
  await page.getByRole('radio').first().check()
  await page.getByRole('button', { name: 'Confirm answer', exact: true }).click()
  await expect(page.locator('.quiz-feedback')).toContainText('Correct')
  await request.post('/__fixture/outcome', { data: { scenario: 'context-limit', target: 'flashcards' } })
  await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
  await page.getByRole('button', { name: 'Generate Flashcards', exact: true }).click()
  await expect(page.getByRole('status').filter({ hasText: 'current input limits' })).toBeVisible()
  await page.getByRole('button', { name: 'Quiz', exact: true }).click()
  await expect(page.getByRole('radio').first()).toBeChecked()
  await expect(page.locator('.quiz-feedback')).toContainText('Correct')
  await expect(page.getByRole('button', { name: 'Confirm answer', exact: true })).toHaveCount(0)
  await inspect(page)
  const c = await counts(request)
  expect([c.quiz, c.flashcards, c.dispatches]).toEqual([1, 1, 2])
})

test('Flashcard position and content survive a context-limited Quiz request', async ({ page, request }) => {
  await start(page, request)
  await request.post('/__fixture/outcome', { data: { scenario: 'two-cards', target: 'flashcards' } })
  await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
  await page.getByRole('button', { name: 'Generate Flashcards', exact: true }).click()
  await page.getByRole('button', { name: 'Next card', exact: true }).click()
  await page.getByRole('button', { name: 'Reveal answer', exact: true }).click()
  await expect(page.locator('#card-answer')).toHaveText('Owned second answer.')
  await request.post('/__fixture/outcome', { data: { scenario: 'context-limit', target: 'quiz' } })
  await page.getByRole('button', { name: 'Quiz', exact: true }).click()
  await page.getByRole('button', { name: 'Generate Quiz', exact: true }).click()
  await expect(page.getByRole('status').filter({ hasText: 'current input limits' })).toBeVisible()
  await page.getByRole('button', { name: 'Flashcards', exact: true }).click()
  // Approved navigation conceals the answer but keeps the current card position.
  await expect(page.locator('#card-prompt')).toHaveText('Owned second card?')
  await expect(page.getByText('Card 2 of 2 · Front', { exact: true })).toBeVisible()
  await expect(page.locator('#card-answer')).toHaveCount(0)
  await page.getByRole('button', { name: 'Reveal answer', exact: true }).click()
  await expect(page.locator('#card-answer')).toHaveText('Owned second answer.')
  await inspect(page)
  const c = await counts(request)
  expect([c.quiz, c.flashcards, c.dispatches]).toEqual([1, 1, 2])
})
