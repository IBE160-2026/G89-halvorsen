import { expect, test, type Page, type Route } from '@playwright/test'
import AxeBuilder from '@axe-core/playwright'
import type { AcceptedSummary } from '../src/api/types'
import { attempt, handle, lease, session, sourceSummary } from './fixtures/study/synthetic'

async function fixture(page: Page, read?: (route: Route, count: number) => Promise<void>) {
  const content = sourceSummary()
  const calls: string[] = []
  await page.route('**/api/study/**', async route => {
    const path = new URL(route.request().url()).pathname.split('/').pop()!
    calls.push(path)
    if (path === 'capability') await route.fulfill({ json: { startup: 'saved' } })
    else if (path === 'sessions') await route.fulfill({ json: { status: 'created', sessionHandle: handle, session: session() } })
    else if (path === 'summary') await route.fulfill({ json: { status: 'loading', attemptId: attempt, lease } })
    else if (path === 'session') {
      if (read) await read(route, calls.filter(call => call === 'session').length)
      else await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: content }) } })
    } else if (path === 'heartbeat') await route.fulfill({ json: { status: 'renewed', lease } })
    else if (path === 'end') await route.fulfill({ json: { status: 'ended' } })
    else await route.abort()
  })
  return { content, calls }
}
async function start(page: Page) {
  await page.goto('/')
  await page.getByLabel('Demo PDF', { exact: true }).selectOption('strategisk-ledelse-v2')
  await page.getByLabel('Study language', { exact: true }).selectOption('en')
  await page.getByLabel('Summary detail', { exact: true }).selectOption('brief')
  await page.getByRole('checkbox').check()
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
}
const panelFor = (page: Page) => page.getByRole('dialog', { name: 'Source excerpts' })
async function exactPassages(page: Page, content: AcceptedSummary) {
  const panel = panelFor(page)
  await expect(panel.locator('.source-reference')).toHaveCount(content.sources.length)
  for (const [index, source] of content.sources.entries()) {
    const reference = panel.locator('.source-reference').nth(index)
    await expect(reference.getByRole('heading')).toHaveText(`Passage ${index + 1} of ${content.sources.length}`)
    expect(await reference.locator('.source-file bdi').textContent()).toBe(source.fileName)
    await expect(reference.locator('.source-file bdi')).toHaveAttribute('lang', source.originalLanguage)
    await expect(reference.locator('.source-language')).toHaveText(`Original language: ${source.originalLanguage === 'nb' ? 'Norwegian Bokmål' : 'English'}`)
    await expect(reference.locator('.source-file')).toContainText(`Physical page ${source.physicalPage}`)
    await expect(reference.locator('blockquote')).toHaveAttribute('lang', source.originalLanguage)
    expect((await reference.locator('.source-original-segment').allTextContents()).join('')).toBe(source.segments.map(segment => segment.text).join(''))
    expect(await reference.locator('mark').allTextContents()).toEqual(source.segments.filter(segment => segment.highlighted).map(segment => segment.text))
    for (const mark of await reference.locator('mark').all()) await expect(mark).toHaveCSS('font-weight', '700')
    const cues = reference.locator('.source-boundary')
    expect(await cues.allTextContents()).toEqual(source.segments.filter(segment => segment.highlighted).flatMap(() => ['Highlighted excerpt begins.', 'Highlighted excerpt ends.']))
    for (const cue of await cues.all()) await expect(cue).toHaveAttribute('lang', 'en')
  }
}

test('exact multi-page/Unicode/empty-context source associations; repeated Close/Escape preserves reading, focus and accepted material without requests', async ({ page }) => {
  const { calls, content } = await fixture(page)
  await start(page)
  const material = await page.locator('.summary-card').innerText()
  const trigger = page.getByRole('button', { name: /^View source for explanation \d+$/ }).first()
  await expect(trigger).toHaveAccessibleName('View source for explanation 1')
  await expect(trigger).toHaveAccessibleDescription('Synthetic explanation with three separate contributions.')
  await trigger.scrollIntoViewIfNeeded()
  await page.evaluate(() => window.scrollTo(0, 100))
  const position = await page.evaluate(() => scrollY)
  expect(position).toBeGreaterThan(0)
  const requests = [...calls]
  for (const method of ['Close', 'Escape', 'Close']) {
    await trigger.click()
    const panel = panelFor(page)
    await expect(panel).toBeVisible()
    await expect(panel.getByRole('button', { name: 'Close' })).toBeFocused()
    await exactPassages(page, content)
    await page.keyboard.press('Tab')
    await expect(panel.getByRole('button', { name: 'Close' })).toBeFocused()
    await page.keyboard.press('Shift+Tab')
    await expect(panel.getByRole('button', { name: 'Close' })).toBeFocused()
    const bounds = (await panel.boundingBox())!
    await page.mouse.move(bounds.x + bounds.width / 2, bounds.y + bounds.height / 2)
    await page.mouse.wheel(0, 300)
    await expect.poll(() => panel.evaluate(element => element.scrollTop)).toBeGreaterThanOrEqual(299)
    const wheelPosition = await panel.evaluate(element => element.scrollTop)
    expect(await page.evaluate(() => scrollY)).toBe(position)
    await page.keyboard.press('PageDown')
    await expect.poll(() => panel.evaluate(element => element.scrollTop)).toBeGreaterThan(wheelPosition)
    expect(await page.evaluate(() => scrollY)).toBe(position)
    if (method === 'Close') await panel.getByRole('button', { name: 'Close' }).click()
    else await page.keyboard.press('Escape')
    await expect(panel).toHaveCount(0)
    await expect(trigger).toBeFocused()
    expect(await page.evaluate(() => scrollY)).toBe(position)
    expect(await page.locator('.summary-card').innerText()).toBe(material)
    expect(calls).toEqual(requests)
  }
  const listTrigger = page.locator('.summary-reading li').getByRole('button', { name: /^View source for explanation \d+$/ })
  await listTrigger.click()
  await expect(panelFor(page).locator('.source-reference')).toHaveCount(1)
  await expect(panelFor(page).locator('.source-file')).toContainText('Physical page 7')
  await expect(panelFor(page).locator('.source-original-segment')).toHaveText('Only the original excerpt.')
  await page.keyboard.press('Escape')
  await expect(listTrigger).toBeFocused()
  await expect(page.locator('.summary-notices')).toContainText('Synthetic known omissions')
})

test('inert hostile reader desktop/390/320px, long content, enlarged text, focus targets, contrast and reduced motion', async ({ page }, testInfo) => {
  const requests: string[] = []
  const logs: string[] = [], dialogs: string[] = []
  page.on('console', message => logs.push(message.text()))
  page.on('dialog', async dialog => { dialogs.push(dialog.message()); await dialog.dismiss() })
  page.on('request', request => requests.push(request.url()))
  const { content } = await fixture(page)
  await start(page)
  await page.emulateMedia({ reducedMotion: 'reduce' })
  for (const width of [1440, 390, 320]) {
    await page.setViewportSize({ width, height: 900 })
    await page.getByRole('button', { name: /^View source for explanation \d+$/ }).first().click()
    const panel = panelFor(page)
    await exactPassages(page, content)
    await expect(panel.locator('img, a, script, iframe, style')).toHaveCount(0)
    await expect(panel.locator('blockquote').first()).toHaveCSS('text-align', 'left')
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy()
    expect(await panel.evaluate(element => element.scrollWidth <= element.clientWidth)).toBeTruthy()
    const rect = await panel.boundingBox()
    expect(rect!.width).toBeLessThanOrEqual(width <= 540 ? width : 440)
    if (width <= 540) expect(rect!.width).toBe(width)
    const close = panel.getByRole('button', { name: 'Close' })
    const target = await close.boundingBox()
    expect(target!.height).toBeGreaterThanOrEqual(44)
    expect(target!.width).toBeGreaterThanOrEqual(44)
    await page.keyboard.press('Tab')
    await expect(close).toHaveCSS('outline-width', '3px')
    expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([])
    await page.screenshot({ path: testInfo.outputPath(`source-${width}.png`) })
    await panel.evaluate(element => { element.scrollTop = element.scrollHeight })
    expect((await close.boundingBox())!.y).toBeGreaterThanOrEqual(rect!.y)
    await page.screenshot({ path: testInfo.outputPath(`source-long-${width}.png`) })
    await page.keyboard.press('Escape')
  }
  await page.getByRole('button', { name: /^View source for explanation \d+$/ }).first().click()
  await panelFor(page).evaluate(element => {
    for (const child of element.querySelectorAll<HTMLElement>('p, h2, h3, blockquote, button')) child.style.fontSize = `${parseFloat(getComputedStyle(child).fontSize) * 2}px`
  })
  expect(await panelFor(page).evaluate(element => element.scrollWidth <= element.clientWidth)).toBeTruthy()
  await page.screenshot({ path: testInfo.outputPath('source-enlarged-320.png') })
  await expect(page.locator('.app-shell')).toHaveCSS('transition-duration', '0s')
  expect(requests.every(url => new URL(url).origin === new URL(page.url()).origin)).toBeTruthy()
  expect(dialogs).toEqual([])
  expect(logs.some(log => /hostile.invalid|Originalt sitat|LongUnbrokenText/.test(log))).toBeFalsy()
})

for (const reason of ['offline', 'wake', 'heartbeat failure']) {
  test(`${reason} clears sources; equivalent local validation never restores excerpts automatically or generates again`, async ({ page }) => {
    await page.clock.install()
    const { calls } = await fixture(page)
    await start(page)
    await page.getByRole('button', { name: /^View source for explanation \d+$/ }).first().click()
    if (reason === 'heartbeat failure') {
      await page.route('**/api/study/heartbeat', route => route.abort())
      await page.clock.runFor(60000)
    } else if (reason === 'offline') await page.evaluate(() => window.dispatchEvent(new Event('offline')))
    else {
      await page.evaluate(() => {
        Object.defineProperty(document, 'visibilityState', { configurable: true, value: 'hidden' })
        document.dispatchEvent(new Event('visibilitychange'))
        Object.defineProperty(document, 'visibilityState', { configurable: true, value: 'visible' })
        document.dispatchEvent(new Event('visibilitychange'))
      })
    }
    await expect(panelFor(page)).toHaveCount(0)
    if (reason !== 'wake') {
      await expect(page.getByRole('button', { name: 'Check session' })).toBeVisible()
      await page.getByRole('button', { name: 'Check session' }).click()
    }
    await expect(page.locator('.summary-card')).toBeVisible()
    await expect(panelFor(page)).toHaveCount(0)
    await page.getByRole('button', { name: /^View source for explanation \d+$/ }).first().click()
    await expect(panelFor(page)).toBeVisible()
    expect(calls.filter(call => call === 'sessions')).toHaveLength(1)
    expect(calls.filter(call => call === 'summary')).toHaveLength(1)
    expect(calls.filter(call => call === 'session')).toHaveLength(2)
  })
}

for (const reason of ['expired lease', 'backend restart']) {
  test(`${reason} removes open source and focuses empty Home without revival`, async ({ page }) => {
    await page.clock.install()
    const { calls } = await fixture(page)
    await start(page)
    await page.getByRole('button', { name: /^View source for explanation \d+$/ }).first().click()
    if (reason === 'expired lease') {
      await page.evaluate(() => {
        Object.defineProperty(document, 'visibilityState', { configurable: true, value: 'hidden' })
        document.dispatchEvent(new Event('visibilitychange'))
      })
      await page.clock.runFor(1800000)
      await expect(panelFor(page)).toHaveCount(0)
    }
    await page.route('**/api/study/session', route => route.fulfill({ json: { status: 'rejected', code: 'unavailable' } }))
    await page.evaluate(() => {
      Object.defineProperty(document, 'visibilityState', { configurable: true, value: 'visible' })
      window.dispatchEvent(new Event('offline'))
    })
    await page.getByRole('button', { name: 'Check session' }).click()
    await expect(panelFor(page)).toHaveCount(0)
    await expect(page.locator('.summary-card')).toHaveCount(0)
    await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeFocused()
    await expect(page.getByRole('checkbox')).not.toBeChecked()
    expect(calls.filter(call => call === 'summary')).toHaveLength(1)
    await page.evaluate(() => window.dispatchEvent(new Event('focus')))
    await expect(page.locator('mark')).toHaveCount(0)
  })
}

// Deliberately retain React callbacks as labelled synthetic delayed-work controls.
// A browser event alone cannot invoke a detached trigger after React removes it.
async function retainClick(page: Page, selector: string, name: string) {
  await page.locator(selector).first().evaluate((element, key) => {
    const propsKey = Object.keys(element).find(candidate => candidate.startsWith('__reactProps$'))!
    const props = (element as unknown as Record<string, { onClick: (event: { currentTarget: Element }) => void }>)[propsKey]
    ;(window as unknown as Record<string, unknown>)[key] = () => props.onClick({ currentTarget: element })
  }, name)
}
async function delayedClick(page: Page, name: string) {
  await page.evaluate(key => { (window as unknown as Record<string, () => void>)[key]() }, name)
}

test('obsolete close cannot close a newer inspection; ended/restarted same IDs cannot revive old sources or steal focus', async ({ page }) => {
  const { calls } = await fixture(page)
  await start(page)
  await retainClick(page, '.source-link', 'oldOpen')
  await page.getByRole('button', { name: /^View source for explanation \d+$/ }).first().click()
  await retainClick(page, '.source-heading button', 'oldClose')
  await page.keyboard.press('Escape')
  const listTrigger = page.locator('.summary-reading li .source-link')
  await listTrigger.click()
  await delayedClick(page, 'oldClose')
  await expect(panelFor(page).locator('.source-reference')).toHaveCount(1)
  await page.keyboard.press('Escape')
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Start new session', exact: true }).click()
  await delayedClick(page, 'oldOpen')
  await delayedClick(page, 'oldClose')
  await expect(panelFor(page)).toHaveCount(0)
  await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeFocused()
  await page.getByLabel('Demo PDF', { exact: true }).selectOption('strategisk-ledelse-v2')
  await page.getByLabel('Study language', { exact: true }).selectOption('en')
  await page.getByLabel('Summary detail', { exact: true }).selectOption('brief')
  await page.getByRole('checkbox').check()
  await page.getByRole('button', { name: 'Generate Summary', exact: true }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
  await delayedClick(page, 'oldOpen')
  await expect(panelFor(page)).toHaveCount(0)
  await page.getByRole('button', { name: /^View source for explanation \d+$/ }).first().click()
  await delayedClick(page, 'oldClose')
  await expect(panelFor(page).locator('.source-reference')).toHaveCount(3)
  expect(calls.filter(call => call === 'summary')).toHaveLength(2)
})

test('changed accepted result on validation supersedes old pointers even with the same ID; delayed validation after end is ignored', async ({ page }) => {
  let release: (() => void) | undefined
  const content = sourceSummary()
  await fixture(page, async (route, count) => {
    if (count === 3) await new Promise<void>(resolve => { release = resolve })
    const changed = structuredClone(content)
    if (count > 1) changed.sources[0].segments[1].text = 'Synthetic replacement original'
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: changed }) } }).catch(() => {})
  })
  await start(page)
  await retainClick(page, '.source-link', 'oldOpen')
  await page.getByRole('button', { name: /^View source for explanation \d+$/ }).first().click()
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await expect(panelFor(page)).toHaveCount(0)
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect(page.locator('.summary-card')).toBeVisible()
  await delayedClick(page, 'oldOpen')
  await expect(panelFor(page)).toHaveCount(0)
  await page.getByRole('button', { name: /^View source for explanation \d+$/ }).first().click()
  await expect(panelFor(page).locator('mark').first()).toHaveText('Synthetic replacement original')
  await page.evaluate(() => window.dispatchEvent(new Event('offline')))
  await page.getByRole('button', { name: 'Check session' }).click()
  await expect.poll(() => !!release).toBeTruthy()
  await page.getByRole('button', { name: 'New session', exact: true }).click()
  await page.getByRole('button', { name: 'Start new session', exact: true }).click()
  release!()
  await expect(panelFor(page)).toHaveCount(0)
  await expect(page.locator('.summary-card')).toHaveCount(0)
  await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeFocused()
})

test('synthetic missing and nonmember explanation pointers preserve the active accepted bundle with safe recovery', async ({ page }) => {
  await fixture(page)
  await start(page)
  const body = await page.locator('.summary-card').innerText()
  // Deliberate in-memory corruption only: normal malformed bundles are already
  // withheld by controller/contract tests before this component is published.
  await page.locator('.source-link').first().evaluate(element => {
    type Props = { summary?: AcceptedSummary; onSource?: (explanation: unknown, trigger: Element) => void }
    type Fiber = { return?: Fiber; memoizedProps: Props }
    const key = Object.keys(element).find(candidate => candidate.startsWith('__reactFiber$'))!
    let fiber = (element as unknown as Record<string, Fiber>)[key]
    while (!fiber.memoizedProps.summary) fiber = fiber.return!
    fiber.memoizedProps.onSource!({ sourceIds: ['unicode-source'] }, element)
  })
  await expect(panelFor(page)).toHaveCount(0)
  expect(await page.locator('.summary-card').innerText()).toBe(body)
  await page.locator('.source-link').first().evaluate(element => {
    type Fiber = { return?: Fiber; memoizedProps: { summary?: AcceptedSummary } }
    const key = Object.keys(element).find(candidate => candidate.startsWith('__reactFiber$'))!
    let fiber = (element as unknown as Record<string, Fiber>)[key]
    while (!fiber.memoizedProps.summary) fiber = fiber.return!
    const block = fiber.memoizedProps.summary!.blocks[1]
    if (block.type === 'prose') block.sourceIds[0] = 'missing-source'
  })
  await page.getByRole('button', { name: /^View source for explanation \d+$/ }).first().click()
  await expect(panelFor(page)).toHaveCount(0)
  await expect(page.locator('.study-status:visible')).toContainText('saved source material is unavailable')
  expect(await page.locator('.summary-card').innerText()).toBe(body)
  // The separate valid explanation remains inspectable; no session is cleared.
  await page.locator('.summary-reading li .source-link').click()
  await expect(panelFor(page).locator('.source-file')).toContainText('Physical page 7')
  await page.keyboard.press('Escape')
  await expect(page.locator('.study-status:visible')).toHaveCount(0)
  expect(await page.locator('.summary-card').innerText()).toBe(body)
})

test('current panel Close at elapsed lease withholds immediately before wake timers and validates without reopening', async ({ page }) => {
  await page.clock.install()
  const { calls } = await fixture(page)
  await start(page)
  await page.getByRole('button', { name: /^View source for explanation \d+$/ }).first().click()
  // Advance wall time only: no scheduled expiry or wake handler has run yet.
  await page.clock.setSystemTime(new Date(Date.now() + 1800001))
  await panelFor(page).getByRole('button', { name: 'Close' }).click()
  await expect(panelFor(page)).toHaveCount(0)
  await expect(page.locator('.summary-card')).toBeVisible()
  expect(calls.filter(call => call === 'session')).toHaveLength(2)
  expect(calls.filter(call => call === 'summary')).toHaveLength(1)
})


test('undetermined own-source language preserves original lang and highlights', async ({ page }) => {
  const content = sourceSummary()
  content.sources = content.sources.map(source => ({ ...source, originalLanguage: 'und' as const }))
  await fixture(page, async route => {
    await route.fulfill({ json: { status: 'active', session: session({ attempt: { id: attempt, status: 'accepted' }, summary: content }) } })
  })
  await start(page)
  await page.getByRole('button', { name: /^View source for explanation \d+$/ }).first().click()
  const references = panelFor(page).locator('.source-reference')
  for (const [index, source] of content.sources.entries()) {
    const reference = references.nth(index)
    await expect(reference.locator('.source-language')).toHaveText('Original language: Undetermined')
    await expect(reference.locator('.source-file bdi')).toHaveAttribute('lang', 'und')
    await expect(reference.locator('blockquote')).toHaveAttribute('lang', 'und')
    expect(await reference.locator('mark').allTextContents()).toEqual(source.segments.filter(segment => segment.highlighted).map(segment => segment.text))
    expect((await reference.locator('.source-original-segment').allTextContents()).join('')).toBe(source.segments.map(segment => segment.text).join(''))
  }
})
