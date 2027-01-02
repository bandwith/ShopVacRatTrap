import { existsSync } from 'node:fs';

const docs = new URL('../docs/', import.meta.url);

// The guides link to each other as files, so that the links also work on GitHub
export const docsLinks = (base) => ({
  name: 'docs-links',
  element: {
    filter: ['a'],
    visit(node, ctx) {
      const [, file, hash = ''] =
        /^(?![a-z]+:)([^#]+\.md)(#.*)?$/.exec(node.properties.href ?? '') ?? [];
      if (!file) return;
      const target = new URL(file, ctx.fileURL);
      if (!target.href.startsWith(docs.href) || !existsSync(target)) {
        throw new Error(`${ctx.fileURL.pathname}: no guide at ${file}`);
      }
      const page = target.href.slice(docs.href.length).replace(/(^|\/)index\.md$|\.md$/, '/');
      ctx.setProperty(node, 'href', `${base}/${page.replace(/^\//, '')}${hash}`);
    },
  },
});

// On a phone, wide tables scroll sideways. This lets a keyboard scroll them too.
export const scrollableTables = {
  name: 'scrollable-tables',
  element: {
    filter: ['table'],
    visit: (node, ctx) => ctx.setProperty(node, 'tabIndex', 0),
  },
};

// A checkbox needs a label for screen readers, and a reader can tick it during the test
export const accessibleChecklists = {
  name: 'accessible-checklists',
  element: {
    filter: ['li'],
    visit(node) {
      const box = node.children.find((c) => c.tagName === 'input');
      if (!box) return;
      const { disabled, ...properties } = box.properties;
      const children = node.children.map((c) => (c === box ? { ...box, properties } : c));
      return { ...node, children: [{ type: 'element', tagName: 'label', properties: {}, children }] };
    },
  },
};
