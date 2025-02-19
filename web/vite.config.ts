import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  root: './', // this ensures Vite looks in the root folder
  publicDir: 'public' // this is default, but make sure it's correct
})
