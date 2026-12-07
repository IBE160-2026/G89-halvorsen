import { expect, test } from '@playwright/test'
import AxeBuilder from '@axe-core/playwright'
import { readFile, writeFile } from 'node:fs/promises'

const syntheticKey = 'synthetic-unrelated-provider-key-bootstrap-only'

for (const path of ['/', '/home']) {
  test(`Home ${path} is honest, accessible and uses local requests only`, async ({ page }, testInfo) => {
    const requests: string[] = []
    const failures: string[] = []
    page.on('request', request => requests.push(request.url()))
    page.on('pageerror', error => failures.push(error.message))
    await page.goto(path)
    await expect(page).toHaveTitle('AI Study Buddy — Saved-content demo')
    await expect(page.getByRole('heading', { level: 1 })).toHaveText('Make studying easier')
    await expect(page.locator('.health').getByRole('status')).toHaveText('Connected — your local API is running.')
    await expect(page.getByRole('link', { name: 'Home', exact: true })).toHaveAttribute('aria-current', 'page')
    for (const label of ['Summary', 'Flashcards', 'Quiz']) {
      await expect(page.getByRole('button', { name: label, exact: true })).toBeDisabled()
    }
    await expect(page.getByRole('heading', { name: 'Choose your saved summary' })).toBeVisible()
    expect(await page.locator('body').innerText()).not.toContain(syntheticKey)
    await expect(page.getByRole('button', { name: 'Check connection' })).toHaveCSS('min-height', '44px')
    await page.getByRole('button', { name: 'Check connection' }).click()
    await expect(page.locator('.health').getByRole('status')).toContainText('Connected')
    const accessibility = await new AxeBuilder({ page }).analyze()
    expect(accessibility.violations).toEqual([])
    await page.screenshot({ path: testInfo.outputPath('home-desktop.png'), fullPage: true })
    expect(failures).toEqual([])
    expect(requests.every(url => new URL(url).origin === new URL(page.url()).origin)).toBeTruthy()
  })
}

test('keyboard order, visible focus, reduced motion and narrow/zoom reflow', async ({ page }, testInfo) => {
  await page.emulateMedia({ reducedMotion: 'reduce' })
  await page.goto('/')
  await page.keyboard.press('Tab')
  await expect(page.getByRole('link', { name: 'Skip to main content' })).toBeFocused()
  await page.keyboard.press('Tab')
  const home = page.getByRole('link', { name: 'Home', exact: true })
  await expect(home).toBeFocused()
  await expect(home).toHaveCSS('outline-width', '3px')
  await page.keyboard.press('Tab')
  await expect(page.getByLabel('Demo PDF', { exact: true })).toBeFocused()
  for (const width of [1440, 1280, 900, 640, 390, 320]) {
    await page.setViewportSize({ width, height: 900 })
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBeTruthy()
    await expect(page.getByRole('button', { name: 'Check connection' })).toBeVisible()
    const card = await page.locator('.welcome-card').boundingBox()
    expect(card).not.toBeNull()
    expect(Math.abs(card!.x + card!.width / 2 - width / 2)).toBeLessThan(2)
    const note = await page.locator('.local-note').boundingBox()
    const health = await page.locator('.health').boundingBox()
    const button = await page.getByRole('button', { name: 'Check connection' }).boundingBox()
    expect(note).not.toBeNull()
    expect(health).not.toBeNull()
    expect(button).not.toBeNull()
    expect(health!.y).toBeGreaterThan(note!.y + note!.height)
    for (const box of [note!, health!, button!]) {
      expect(Math.abs(box.x + box.width / 2 - width / 2)).toBeLessThan(2)
    }
    for (const text of await page.locator('.local-note h3, .local-note p, .health h3, .health p').all()) {
      await expect(text).toHaveCSS('text-align', 'center')
    }
    expect(button!.y + button!.height).toBeLessThanOrEqual(card!.y + card!.height - 16)
    if (width <= 390) {
      for (const item of await page.getByRole('navigation').locator('a, button').all()) {
        await expect(item).toHaveCSS('height', '44px')
      }
    }
    const accessibility = await new AxeBuilder({ page }).analyze()
    expect(accessibility.violations).toEqual([])
    await page.screenshot({ path: testInfo.outputPath(`home-${width}px.png`), fullPage: true })
  }
  await page.screenshot({ path: testInfo.outputPath('home-320px.png'), fullPage: true })
  // 200% text zoom separately exercises longer labels without scaling the viewport.
  await page.evaluate(() => { document.documentElement.style.fontSize = '32px' })
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBeTruthy()
})

test('Home composition shares spare desktop height and preserves the approved identity', async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 2400 })
  await page.goto('/')
  const main = await page.locator('main').boundingBox()
  const composition = await page.locator('.home-composition').boundingBox()
  expect(main).not.toBeNull()
  expect(composition).not.toBeNull()
  expect(main!.height - composition!.height).toBeGreaterThan(100)
  expect(Math.abs(main!.y + main!.height / 2 - composition!.y - composition!.height / 2)).toBeLessThan(2)
  await expect(page.getByRole('heading', { level: 1 })).toHaveCSS('color', 'rgb(23, 26, 25)')
  await expect(page.getByRole('heading', { level: 1 })).toHaveCSS('font-size', '56px')
  await expect(page.locator('.pdf-decoration')).toBeVisible()
  await expect(page.locator('.mini-tool')).toHaveCount(3)
  await expect(page.locator('.upload-cloud')).toHaveCSS('color', 'rgb(224, 174, 38)')
})

test('health failure and malformed contract are reported honestly and recover', async ({ page }) => {
  await page.route('**/api/health', route => route.fulfill({ json: { status: 'ok', private: 'unexpected' } }))
  await page.goto('/')
  await expect(page.locator('.health').getByRole('status')).toContainText('Local API unavailable')
  for (const width of [390, 320]) {
    await page.setViewportSize({ width, height: 844 })
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBeTruthy()
    await expect(page.locator('.health').getByRole('status')).toHaveCSS('text-align', 'center')
  }
  await page.unroute('**/api/health')
  await page.getByRole('button', { name: 'Check connection' }).click()
  await expect(page.locator('.health').getByRole('status')).toContainText('Connected')
})

test('real development proxy and Vite HMR use the single local API', async ({ page }) => {
  test.skip(process.env.PLAYWRIGHT_EXTERNAL_SERVER === '1', 'Vite/HMR is development-only; external mode uses the unchanged built app')
  const requests: string[] = []
  page.on('request', request => requests.push(request.url()))
  await page.goto('http://127.0.0.1:5173/home')
  await expect(page.locator('.health').getByRole('status')).toContainText('Connected')
  const health = await page.request.get('http://127.0.0.1:5173/api/health')
  expect(await health.json()).toEqual({ status: 'ok' })
  const source = new URL('../src/App.tsx', import.meta.url)
  const original = await readFile(source, 'utf8')
  try {
    await writeFile(source, original.replace('Make studying easier', 'HMR synthetic verification'))
    await expect(page.getByRole('heading', { name: 'HMR synthetic verification' })).toBeVisible()
    await expect(page.locator('.health').getByRole('status')).toContainText('Connected')
  } finally {
    await writeFile(source, original)
  }
  await expect(page.getByRole('heading', { name: 'Make studying easier' })).toBeVisible()
  expect(requests.every(url => new URL(url).hostname === '127.0.0.1')).toBeTruthy()
  expect(await page.locator('body').innerText()).not.toContain(syntheticKey)
})
