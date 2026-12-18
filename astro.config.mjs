import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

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
  ],
  build: { format: 'directory' },
});
