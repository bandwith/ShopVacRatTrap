import { satteri } from '@astrojs/markdown-satteri';
import starlight from '@astrojs/starlight';
import { defineConfig } from 'astro/config';
import { accessibleChecklists, docsLinks, scrollableTables } from './plugins.mjs';

const base = '/ShopVacRatTrap';
const repo = 'https://github.com/bandwith/ShopVacRatTrap';

export default defineConfig({
  site: 'https://bandwith.github.io',
  base,
  trailingSlash: 'always',
  markdown: {
    processor: satteri({ hastPlugins: [docsLinks(base), scrollableTables, accessibleChecklists] }),
  },
  vite: { server: { fs: { allow: ['..'] } } }, // the guides are in ../docs
  integrations: [
    starlight({
      title: 'ShopVac Rat Trap',
      description:
        'A printed tube trap that starts a shop vacuum when two sensors detect a rodent',
      social: [{ icon: 'github', label: 'GitHub repository', href: repo }],
      editLink: { baseUrl: `${repo}/edit/main/website/` },
      expressiveCode: { defaultProps: { wrap: true } }, // no sideways scrolling at 400% zoom
      markdown: { processedDirs: ['../docs'] },
      sidebar: [
        { label: 'Home', slug: 'index' },
        {
          label: 'Getting Started',
          items: [
            { label: 'Start here', slug: 'getting-started' },
            'getting-started/overview',
            'getting-started/safety',
            'getting-started/options',
            'getting-started/quick-start',
            'getting-started/first-detection',
          ],
        },
        {
          label: 'Hardware',
          items: [
            { label: 'All hardware pages', slug: 'hardware' },
            'hardware/bom',
            'hardware/sourcing',
            'hardware/component-dimensions',
            'hardware/electrical',
            'WIRING_DIAGRAM',
            'hardware/assembly',
            'hardware/sensor-logic',
            'hardware/camera',
          ],
        },
        {
          label: 'Software',
          items: [
            { label: 'All software pages', slug: 'software' },
            'software/installation',
            'software/esphome-config',
            'software/testing',
            'software/home-assistant',
          ],
        },
        {
          label: 'Reference',
          items: [
            { label: 'All reference pages', slug: 'reference' },
            'reference/troubleshooting',
            'reference/faq',
            'reference/glossary',
          ],
        },
        {
          label: 'Contributing',
          items: [
            { label: 'How to contribute', slug: 'contributing' },
            'contributing/development',
            'contributing/code-style',
          ],
        },
      ],
    }),
  ],
});
