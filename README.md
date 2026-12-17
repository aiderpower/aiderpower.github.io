# Genset Guides — 发电机选型知识站

面向海外 Google 的静态内容站：用真实工程参数做选型决策内容，承接高意向长尾流量，用询盘表单转化。基于 Astro，部署到 GitHub Pages，零服务器成本。

## 目录结构

```
src/content/articles/   # 文章（Markdown，带 frontmatter schema）
src/pages/              # 首页、文章列表/详情、选型工具、联系页
src/layouts/            # 统一 SEO 布局（canonical / OG / JSON-LD / Organization）
src/components/         # 询盘表单（双模式）
src/site.config.ts      # 品牌、邮箱、URL、询盘模式（改这里）
astro.config.mjs        # site / base / sitemap（上线前必改）
docs/                   # 关键词研究、询盘接口改造说明
```

## 本地运行

```bash
npm install
npm run dev       # http://localhost:4321
npm run build     # 输出到 dist/
npm run preview   # 预览构建产物
```

## 上线前必做（按顺序）

1. ~~**改 URL**~~ ✅ **已完成**：全部占位符已替换为 `https://aiderpower.github.io`。
   `astro.config.mjs` 的 `SITE`、`src/site.config.ts` 的 `url`、`public/robots.txt` 的 Sitemap、`docs/INQUIRY_API_CORS.md` 的 Origin 白名单均已更新。采用**用户站**方案，`base: ''`。
2. **确认表单收件邮箱**：`src/site.config.ts` 的 `salesEmail`。默认沿用线上 `clara@aider-xm.com`。
3. **激活 FormSubmit**：第一次有人提交表单后，去收件邮箱点确认链接，之后才会转发邮件。
   （可选）在 https://formsubmit.co 用邮箱注册，关掉验证码、自定义自动回复。
4. **建 GitHub 仓库并推送**：

   **用户站**（推荐，URL 最短：`https://<user>.github.io/`）
   - 仓库名必须是 `<user>.github.io`
   - `astro.config.mjs` 里 `base: ''`

   **项目站**（URL：`https://<user>.github.io/genset-guides/`）
   - 任意仓库名，例如 `genset-guides`
   - `astro.config.mjs` 里 `site: 'https://<user>.github.io/genset-guides/'`，`base: '/genset-guides'`

   ✅ **本地已初始化并提交**（分支 `main`，commit `0f51202`，57 个文件，已排除 node_modules/dist）。
   你只需在 GitHub 网页新建仓库 **aiderpower.github.io**（公开、不要勾 README/.gitignore），然后执行最后两步：

   ```bash
   cd /Users/a123456/Documents/projectYang/githubseo
   git remote add origin https://github.com/aiderpower/aiderpower.github.io.git
   git push -u origin main
   ```

   > 本机无 `gh` CLI、无 GitHub 凭证，push 需你在已登录 GitHub 的终端执行（或先装 `gh` 并 `gh auth login`）。
   > 如果 push 时提示远端有初始提交，用 `git pull origin main --allow-unrelated-histories` 合并后再 push。

5. **开 GitHub Pages**：仓库 Settings → Pages → Source 选 `GitHub Actions`。
6. **加部署工作流**：见下方 `.github/workflows/deploy.yml`（已生成）。push 后自动构建部署。
7. **提交 sitemap**：等站点上线，访问 `https://aiderpower.github.io/sitemap-index.xml` 确认可访问，
   在 Google Search Console 用「网址前缀」属性验证站点并提交 sitemap。
   （github.io 在公共后缀列表里，是独立站点，没有域名权重惩罚；但**无法**用网域属性验证。）

## 询盘方案

默认 `INQUIRY.mode = 'formsubmit'`：纯静态、零后端，表单把线索发到邮箱，表单里带来源页面。
若要让线索直接进现有 voltgenax.com 后台，见 `docs/INQUIRY_API_CORS.md`——线上接口当前无 CORS 也无鉴权，直连前必须改造，否则会被浏览器拦截且接口有被刷风险。

## 内容规范（务必遵守）

- **不写价格数字、币种、折扣、成本百分比**。所有价格问题引导到 `/contact/`。
- **技术数字只引用知识库/厂商手册**，标注适用条件；不编造参数、不承诺具体性能。
- 品牌一律 `Aider Power`；身份是 Kangwo Holding 厦门直属营运中心，不写 agency / equipment co., ltd.
- 每篇文章：≥6 个 H2、开头 40–60 词直接回答、≥3 条 FAQ、至少 1 条内链 + 1 条 `/contact/`。
- 新文章放进 `src/content/articles/`，复制现有 frontmatter 字段即可，构建时自动生成路由与 sitemap。

## 已知限制（github.io 的现实）

- **服务条款**：GitHub Pages 条款禁止用于商业经营/电商。本定位是「知识+工具内容站 + 询盘引导」，比直接卖货风险低，但仍是灰区——长期建议绑自有域名（不影响内容，改 `site`/`base` 即可）。
- **无 301 跳转**：GitHub Pages 不支持服务端重定向。上线前把 URL 结构定死，之后别改 slug。
- **无后端**：表单必须走第三方或改造线上接口，见上。
- **抓取慢**：新站 Google 收录需要时间，提交 sitemap + 少量外链（如 Reddit 相关回答、行业目录）能加速。
