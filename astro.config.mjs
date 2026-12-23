import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import { copyFile } from 'node:fs/promises';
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
  ],
  build: { format: 'directory' },
});
