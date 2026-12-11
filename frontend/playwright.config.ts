import { defineConfig, devices } from '@playwright/test'

// External built native/container servers are owned by the caller; never spawn Vite/API.
const external = process.env.PLAYWRIGHT_EXTERNAL_SERVER === '1'
const ownFixture = process.env.PLAYWRIGHT_OWN_PDF_FIXTURE === '1'
if (ownFixture && !external) throw new Error('Own-PDF fixture tests require an explicitly started external fixture server')

export default defineConfig({
  testDir: './tests',
  testMatch: ownFixture ? '**/own-pdf.spec.ts' : '**/*.spec.ts',
  testIgnore: ownFixture ? [] : ['**/own-pdf.spec.ts'],
  fullyParallel: false,
  workers: 1,
  reporter: 'list',
  use: { baseURL: process.env.PLAYWRIGHT_BASE_URL ?? 'http://127.0.0.1:8000', trace: 'retain-on-failure' },
  projects: [{ name: 'chromium', use: { ...devices['Desktop Chrome'] } }],
  webServer: external ? undefined : [
    {
      command: 'uv run --locked python -m backend.app.main --dev',
      cwd: '..',
      url: 'http://127.0.0.1:8000/api/health', reuseExistingServer: false,
      env: { OPENAI_API_KEY: 'synthetic-unrelated-provider-key-bootstrap-only' },
    },
    {
      command: 'npm run dev', url: 'http://127.0.0.1:5173', reuseExistingServer: false,
      env: {
        OPENAI_API_KEY: 'synthetic-unrelated-provider-key-bootstrap-only',
        VITE_SYNTHETIC_KEY: 'synthetic-unrelated-provider-key-bootstrap-only',
      },
    },
  ],
})
