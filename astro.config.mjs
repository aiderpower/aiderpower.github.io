import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import { copyFile, mkdir, readdir, readFile, writeFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';

// Astro 5 的 @astrojs/sitemap 只生成 sitemap-index.xml + sitemap-0.xml，
// 而 GSC / 常规工具默认找 /sitemap.xml。构建后补一份纯 urlset 副本，
// 让 sitemap.xml / sitemap-index.xml / sitemap-0.xml 三个路径都能提交成功。
const sitemapAlias = () => ({
  name: 'sitemap-xml-alias',
  hooks: {
    'astro:build:done': async ({ dir }) => {
      const out = fileURLToPath(dir);
      await copyFile(join(out, 'sitemap-0.xml'), join(out, 'sitemap.xml'));
    },
  },
});

// Publish each Markdown article as a clean, directly readable .md file plus an
// llms.txt index. One source of truth, two delivery surfaces: HTML (with schema)
// for crawlers and AI answers, raw Markdown for humans and AI agents.
const staticMdDelivery = () => ({
  name: 'static-md-delivery',
  hooks: {
    'astro:build:done': async ({ dir }) => {
      const out = fileURLToPath(dir);
      const srcDir = fileURLToPath(new URL('./src/content/articles', import.meta.url));
      const mdOut = join(out, 'md');
      const files = (await readdir(srcDir)).filter((f) => f.endsWith('.md')).sort();
      const entries = [];

      for (const file of files) {
        const raw = await readFile(join(srcDir, file), 'utf8');
        const fm = raw.match(/^---\r?\n([\s\S]*?)\r?\n---/)?.[1] ?? '';
        if (/^draft:\s*true\s*$/m.test(fm)) continue;

        const field = (key) =>
          fm.match(new RegExp(`^${key}:\\s*(.+)$`, 'm'))?.[1]
            .trim().replace(/^["']|["']$/g, '') ?? '';

        const slug = file.replace(/\.md$/, '');
        await mkdir(mdOut, { recursive: true });
        await writeFile(join(mdOut, `${slug}.md`), raw, 'utf8');
        entries.push({
          slug,
          title: field('title').replace(/[[\]]/g, '\\$&') || slug,
          description: field('description'),
          date: field('publishDate'),
        });
      }

      entries.sort((a, b) => b.date.localeCompare(a.date));
      const lines = [
        '# Aider Power — Genset Guides',
        '',
        "> Engineering reference content for generator buyers and specifiers. Technical data is indicative; final ratings follow the engine manufacturer's published documentation for the exact unit.",
        '',
        '- Entity: Aider Power (Organization @id: https://voltgenax.com/#organization)',
        '- Related site (same entity): https://voltgenax.com/',
        `- Canonical site: ${SITE}`,
        '',
        '## Articles',
        '',
        ...entries.map((e) => {
          const html = new URL(`/articles/${e.slug}/`, SITE).href;
          const md = new URL(`/md/${e.slug}.md`, SITE).href;
          const desc = e.description ? `: ${e.description}` : '';
          return `- [${e.title}](${html}) (Markdown: ${md})${desc}`;
        }),
        '',
      ];
      await writeFile(join(out, 'llms.txt'), lines.join('\n'), 'utf8');
    },
  },
});

// ---------------------------------------------------------------------------
// 部署目标：GitHub Pages（<user>.github.io 用户站，或 <user>.github.io/<repo> 项目站）
//
// 【必改】site：换成你的最终站点地址。用户站写成 https://<user>.github.io/；
//         项目站写成 https://<user>.github.io/<repo>/（末尾带斜杠）。
//         site 决定 sitemap / canonical / OG URL，上线前务必确认。
// 【必改】base：项目站要写 '/<repo>'，用户站留空 ''。
// ---------------------------------------------------------------------------
const SITE = 'https://aiderpower.github.io/';
const BASE = '';

export default defineConfig({
  site: SITE,
  base: BASE,
  trailingSlash: 'always',
  integrations: [
    sitemap({
      // sitemap 会按 site + base 自动生成正确 URL
      serialize: (item) => item,
      // 感谢页是提交后落地页，无需被搜索引擎索引
      filter: (page) => !page.includes('/thank-you'),
    }),
    sitemapAlias(),
    staticMdDelivery(),
  ],
  build: { format: 'directory' },
});
