import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

export default defineConfig({
  plugins: [react()],
  // No .env files or host environment values are imported into browser code.
  envDir: false,
  envPrefix: [],
  publicDir: false,
  build: { assetsInlineLimit: 0 },
  server: {
    host: '127.0.0.1', port: 5173, strictPort: true,
    cors: { origin: 'http://127.0.0.1:5173' },
    proxy: { '/api': { target: 'http://127.0.0.1:8000' } },
  },
  preview: { host: '127.0.0.1', port: 4173, strictPort: true },
})
