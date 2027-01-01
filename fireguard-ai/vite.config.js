import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    host: true,
    proxy: {
      '/api': process.env.VITE_PROXY_BACKEND ?? 'http://localhost:4000',
      '/signup': process.env.VITE_PROXY_BACKEND ?? 'http://localhost:4000',
      '/login': process.env.VITE_PROXY_BACKEND ?? 'http://localhost:4000',
      '/verify-email': process.env.VITE_PROXY_BACKEND ?? 'http://localhost:4000',
      '/forgot-password': process.env.VITE_PROXY_BACKEND ?? 'http://localhost:4000',
      '/reset-password': process.env.VITE_PROXY_BACKEND ?? 'http://localhost:4000',
      '/check-auth': process.env.VITE_PROXY_BACKEND ?? 'http://localhost:4000',
      '/logout': process.env.VITE_PROXY_BACKEND ?? 'http://localhost:4000',
      '/predict': process.env.VITE_PROXY_MODEL ?? 'http://localhost:5000',
      '/predict-grid': process.env.VITE_PROXY_MODEL ?? 'http://localhost:5000',
      '/search': process.env.VITE_PROXY_MODEL ?? 'http://localhost:5000',
    }
  }
})
