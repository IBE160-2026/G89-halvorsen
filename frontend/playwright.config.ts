import { defineConfig, devices } from '@playwright/test'

export default defineConfig({
  testDir: './tests',
  fullyParallel: false,
  workers: 1,
  reporter: 'list',
  use: { baseURL: 'http://127.0.0.1:8000', trace: 'retain-on-failure' },
  projects: [{ name: 'chromium', use: { ...devices['Desktop Chrome'] } }],
  webServer: [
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
