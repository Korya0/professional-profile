// @ts-check
import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';

// Deployed to GitHub Pages from the professional-profile repo.
export default defineConfig({
  site: 'https://korya0.github.io',
  base: '/professional-profile',
  vite: {
    plugins: [tailwindcss()],
  },
});
