import { copyFile, mkdir } from 'node:fs/promises';
import { projects } from '../src/data/portfolio.js';

await copyFile('dist/index.html', 'dist/404.html');
// GitHub Pages otherwise delivers valid client routes as HTTP 404.
for (const route of ['work', ...projects.map(({slug}) => `work/${slug}`)]) {
  await mkdir(`dist/${route}`, { recursive: true });
  await copyFile('dist/index.html', `dist/${route}/index.html`);
}
