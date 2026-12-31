// Opens every built page and fails on accessibility errors and broken internal links
import { globSync, readFileSync } from 'node:fs';
import { preview } from 'astro';
import { chromium } from 'playwright';

const axe = readFileSync(new URL(import.meta.resolve('axe-core/axe.min.js')), 'utf8');
const server = await preview({ root: import.meta.dirname, logLevel: 'error' });
const origin = `http://localhost:${server.port}`;
const pages = globSync('**/index.html', { cwd: `${import.meta.dirname}/dist` }).map(
  (file) => `${origin}/ShopVacRatTrap/${file.replace(/index\.html$/, '')}`,
);
const browser = await chromium.launch();
const errors = new Set();
const ids = new Map();
const links = [];

const views = [
  { colorScheme: 'light', viewport: { width: 1280, height: 900 } },
  { colorScheme: 'dark', viewport: { width: 320, height: 800 } }, // 320 px = 400% zoom
];
async function check(url, view) {
  const page = await browser.newPage(view);
  await page.goto(url);
  // The site makes wide code blocks focusable when the browser is idle
  await page.evaluate(() => new Promise((done) => requestIdleCallback(() => setTimeout(done, 300))));
  await page.evaluate(axe);
  const { violations } = await page.evaluate(() =>
    window.axe.run({
      runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'],
    }),
  );
  for (const { id, help, nodes } of violations) {
    for (const { html } of nodes) {
      // Starlight's search button: its name leaves out only the shortcut, "Ctrl K"
      if (id === 'label-content-name-mismatch' && html.includes('data-open-modal')) continue;
      errors.add(`${url} (${view.colorScheme}): ${id}: ${help}: ${html.slice(0, 200)}`);
    }
  }
  const seen = await page.evaluate(() => ({
    ids: [...document.querySelectorAll('[id]')].map((e) => e.id),
    links: [...document.links].map((a) => a.href),
    wide: document.documentElement.scrollWidth > innerWidth,
  }));
  if (seen.wide) errors.add(`${url} (${view.colorScheme}): page scrolls sideways`);
  ids.set(url, seen.ids);
  links.push(...seen.links.map((link) => [url, link]));
  await page.close();
}
const jobs = views.flatMap((view) => pages.map((url) => [url, view]));
const worker = async () => {
  for (let job; (job = jobs.pop()); ) await check(...job);
};
await Promise.all([worker(), worker(), worker(), worker()]);
for (const [url, link] of links) {
  if (!link.startsWith(origin)) continue;
  const [target, hash] = link.split('#');
  if (!ids.get(target)) errors.add(`${url}: no page ${link}`);
  else if (hash && !ids.get(target).includes(decodeURIComponent(hash))) {
    errors.add(`${url}: no heading ${link}`);
  }
}
await browser.close();
await server.stop();
console.log([...errors].join('\n') || `${pages.length} pages: no errors`);
process.exit(errors.size || !pages.length ? 1 : 0);
