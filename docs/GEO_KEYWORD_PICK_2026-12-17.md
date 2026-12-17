# GEO 选词决策：standby vs prime generator rating (ESP vs PRP)

> 日期：2026-12-17 ｜ 分析目标：GEO（让 AI 引擎引用本站内容），非传统 SEO 流量最大化
> 数据源：`docs/TRENDS_ANALYSIS.md`（Google Trends 真实数据）、`docs/KEYWORD_RESEARCH.md`（GSC/Reddit/行业手册）
> 分析角色：竞品 SEO 与 GEO 情报分析

## 一、执行摘要

**主推词：`standby vs prime generator rating` / `ESP vs PRP`（主词 standby generator，热度 13.8，逆势上行）**

理由：它是唯一同时满足「略微有流量 + 高 AI 引用概率」的词。GEO 的评判单位不是搜索量，而是「AI 回答该问题时是否需要外部来源、以及新站能否进入引用池」。

**备选词：`wet stacking`（8.2）**——证据独家性更高但无权威标准锚点，适合作为第二引用点。

## 二、GEO 选词逻辑（与 SEO 的差异）

| 维度 | SEO | GEO |
|---|---|---|
| 目标 | 排名 + 点击 | 被 AI 引用（ChatGPT / Perplexity / AI Overviews） |
| 量的作用 | 越高越好 | 只需「有人问」，过高反而被巨头垄断引用池 |
| 内容形态 | 覆盖关键词 | 可摘取的答案块（表格、定义句、FAQ） |
| 权威信号 | 外链 | 可溯源标准/数字 + 作者资质 |
| 工具页 | 有价值 | AI 自己算，几乎不引用 |

结论：ATS（59.3）与 generator calculator（48.8）虽量最大，但分别是「品类词被巨头占满」和「工具意图 AI 自答」，GEO 价值低。

## 三、CITE 引用潜力打分（5 分制）

C = 答案可摘取性；I = AI 提问吻合度；T = 权威可溯源性；E = 我方证据独家性。这是实操启发式评分，非行业标准。

| 候选词 | 热度 | C | I | T | E | 总分 | 判断 |
|---|---|---|---|---|---|---|---|
| ESP vs PRP / standby vs prime | 13.8 ↑ | 5 | 5 | 5 | 4 | **19** | 主推 |
| wet stacking | 8.2 | 4 | 4 | 3 | 5 | 16 | 备选 |
| automatic transfer switch | 59.3 | 3 | 4 | 4 | 2 | 13 | 暂缓，等 GSC 曝光 |
| generator calculator | 48.8 | 2 | 3 | 2 | 3 | 10 | 工具页，不做引用目标 |
| silent generator | 6.2 | 3 | 2 | 2 | 2 | 9 | 量太小 |

## 四、主推词的引用优势

1. **问句型意图**：买家向 AI 的真实提问 "why do two 500 kW generators cost differently"，答案必须引用 ISO 8528 的具体数字（≤200 h、24 h 均载 ≤70%、10% 过载 1h/12h）。
2. **答案即结构化数据**：ISO 8528 五种定额（ESP/PRP/LTP/COP/DCP）可在一张表内讲清，AI 可整段摘取。
3. **转化意图内嵌**：比价阶段的买家，一次引用的价值是信任背书而非流量。
4. **已有内容基础**：样板文 `standby-vs-prime-generator-rating.md` 已含 Answer-first 段、五定额表、5 条 FAQ，GEO 改造成本低。

## 五、GEO 改造清单（已于 2026-12-17 全部完成）

- [x] `[slug].astro` 自动从正文 `###` 问句解析生成 `FAQPage` JSON-LD（单一数据源，无重复维护）；文章 schema 从 `Article` 升级为 `TechArticle`，加入 `about`/`citation` 挂 ISO 标准
- [x] 正文显式标注 `ISO 8528-1:2018` + 官方来源链接 `https://www.iso.org/standard/68539.html`（Edition 3，2023 复审确认仍有效）；frontmatter 新增 `standardReference`/`standardUrl` 字段
- [x] 关键结论改写为定义式句子（"Standby power (ESP) is an ISO 8528 rating for emergency use, limited to about 200 operating hours per year at variable load, with no overload capability."）
- [x] 作者资质 visible 化：`authorBio` 字段 + 页面 "Reviewed by" 卡片 + schema author.description（Aider Power = Kangwo Holding 厦门直属营运中心）

**验证证据**：构建通过 6 页；standby 文章 schema 含 Organization/TechArticle/FAQPage，FAQ 5 条，citation/about 均指向 ISO 8528-1:2018；标准链接与定义句 visible；wet-stacking 无 `###` 问句正确降级为无 FAQPage；astro 模板与文章无中文残留。
- [ ] 与 sizing-calculator / wet stacking 内链互导，加强站点实体

## 六、三段式行动计划

- **Immediate**：锁定 ESP vs PRP，补 FAQPage schema 与标准引用；上线后向 ChatGPT / Perplexity 提 "standby vs prime generator rating difference" 实测是否引用本站。
- **Short-term**：wet stacking 按同结构写第二篇（Answer-first + 表格 + FAQ），两篇内链互导。
- **Long-term**：等本站 GSC 出现 ATS 真实曝光后再决定是否切 ATS——用已有曝光换引用，而非零基础硬刚巨头。

## 七、验证方法

GEO 无法用 GSC 直接测。建议每月固定 3 个问句在 ChatGPT（搜索开启）、Perplexity、Google AI Overviews 各测一次，记录：是否被引用、引用的是哪一段、竞品被引用的是谁。连续 2 个月无引用则需重构答案块（更短的定义句 + 更明确的标准号）。
