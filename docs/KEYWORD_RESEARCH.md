# 英文关键词研究 · 发电机选型知识站（第一批）

> 日期：2026-12-17 ｜ 市场：海外 Google，B2B 采购/规格确认意图
> 本清单不编造搜索量。词来自三类**可追溯来源**，标注在每行「依据」列：
> - `GSC` = powerMotor 项目 `docs/gsc-query-research-2026-11-22.md`，voltgenax.com 近 28 天真实查询词
> - `PAIN` = `docs/reddit-pain-points-longtail-plan-2026-12.md`，Reddit 真实讨论提炼的用户语言
> - `HB` = `docs/generator-industry-knowledge-handbook-2026-11-27.md`，行业知识手册中的客户高频异议
>
> 搜索量/SEO 难度需用 Ahrefs / Semrush / Keyword Planner 上线后复核。本表只回答「写什么、为什么、落在哪」。
>
> ⚠️ **2026-12-17 更新**：已补充 Google Trends 真实数据分析，见 `docs/TRENDS_ANALYSIS.md`。
> 关键修正：主词押 `standby generator`（逆势上行）；选型工具标题改用 `generator calculator`（热度 48.8，远超 sizing 11.5）；
> ATS 提前到第二篇（Trends + GSC 双验证）。

---

## 一、选词原则（决定这批词为什么值得写）

1. **不碰城市+服务词、纯品牌词、纯价格词**。前者是门页高危区，后者拼不过厂商官网与 B2B 平台。
2. **优先「信息不对称」词**：客户问得出来、但 30 秒内拼不出答案的问题。这类词既是 SEO 长尾，也是 GEO 引用点。
3. **优先有真实数据支撑的词**：本站能给出具体参数/标准/方法，而不是空谈。写不出来就不选。
4. **一篇深稿覆盖一簇词**，不按词铺页。分类页/FAQ 锚点承载次级词，避免薄内容。

---

## 二、第一批（12 词 → 4 篇深稿 + 1 组 FAQ 锚点）

### 集群 A：定额与功率标注 —— 全行业最大信息不对称（最高优先）

| 关键词 | 意图 | 竞争判断 | 落地页 | 依据 |
|---|---|---|---|---|
| standby vs prime generator rating | 商业/信息 | 中；榜单站有覆盖但少讲 ISO 8528 五种定额 | `/articles/standby-vs-prime-generator-rating/` | HB §2 + 用户原始需求 |
| why do generators with the same kW have different prices | 信息→商业 | 低-中；几乎无人从定额+发动机+寄生负载拆开讲 | 同上（H2 区块） | HB §0/§7 |
| can a prime generator run at full load | 信息 | 低；PRP 24h 平均 ≤70% 是明确可答的事实 | 同上（FAQ） | HB §2/§7 |
| ESP vs PRP generator | 商业/规格 | 低；专业术语词，意图极强 | 同上（H2） | HB §2 |

> **为什么排第一**：手册明确判断「客户买错机的头号原因是把不同 ISO 定额的数字拿来比价」，同一台机 ESP 比 COP 数字大 10–17%。这正是用户最初描述里「备电和常载的区别，为什么同样 kVA 报价差一倍」那一类页面——有真实疑问、有真实数据、有转化价值。样板文章已按此写。

### 集群 B：ATS 自动转换开关 —— GSC 已验证的真实曝光缺口

| 关键词 | 当前表现（voltgenax.com GSC） | 意图 | 落地页 | 依据 |
|---|---|---|---|---|
| automatic transfer switches | 曝光 70，排名 26 | 信息/商业 | `/articles/ats-working-principle-types/` | GSC P1 |
| ats generator | 曝光 47，排名 55 | 商业 | 同上 + 内链 | GSC P1 |
| ats genset system | 排名 1–5，无点击 | 规格 | FAQ 锚点抢 featured snippet | GSC P1 |
| bonded vs floating neutral generator | 库内 0 覆盖 | 信息/安全 | `/faq/#neutral-bonding`（锚点） | PAIN P0 |

> **判断**：GSC 显示 85% 曝光集中在 ATS，而站内只有 1 篇文章承接——典型的「有曝光无内容」。新站应做成 ATS 主题簇（原理/类型、故障维护、ATS+机组配套），全部内链回主文。注意：这是另一站的真实需求信号，可参考选题方向，不可当作本站数据。

### 集群 C：低负载与湿堆积 —— 痛点强、同行写不清

| 关键词 | 意图 | 落地页 | 依据 |
|---|---|---|---|
| what is wet stacking in a diesel generator | 信息 | `/articles/diesel-generator-wet-stacking-low-load/` | PAIN P0 / HB §3 |
| can a diesel generator be too big for the load | 信息 | 同上（H1 问句） | PAIN P0 |
| generator sizing for UPS load | 规格 | `/articles/standby-vs-prime-generator-rating/`（非线性负载 60–75% 降容） | HB §3/§7 |

### 集群 D：启动冲击与选型计算 —— 直接导向选型工具

| 关键词 | 意图 | 落地页 | 依据 |
|---|---|---|---|
| motor starting kva vs running kw generator | 规格 | `/sizing-calculator/` | PAIN P0 / HB §4 |
| how to calculate generator starting surge | 信息 | 选型工具 + 说明段 | PAIN P0 |

---

## 三、明确不做的词（写进内容规范）

| 词类型 | 例子 | 原因 |
|---|---|---|
| 城市+服务 | `generator supplier in Lahore` × N 城市 | 门页/薄内容高危，排列组合一眼可辨 |
| 品牌替换模板 | `Cummins generator price` / `Perkins generator price` 批量换品牌 | 同模板换词，10 秒可辨 |
| 纯功率页 | `100kw generator` / `200kw generator` 只换数字 | 薄内容；功率应作为文章内 H2 或筛选维度 |
| 纯价格词 | `500kw generator price` 单独成页 | 站内硬规则：不报数字价格，引导询盘 |
| AI 无脑系列 | `XX generator pros and cons` 批量生成 | 无真实信息增量 |

---

## 四、发布节奏（遵守「枢纽深化优先」纪律）

- 每次只上 **1 个集群**（1 篇深稿 + 对应 FAQ 锚点），观察 2–4 周 GSC 曝光/位置再决定下一簇。
- 顺序：A（定额，主词 standby）→ B（ATS，Trends 59.3 + GSC 85% 双验证）→ C（湿堆积）→ D（启动冲击）。
- 观察池（rising，暂不建页）：`silent diesel generator`、`best diesel generator`（来自 Google Trends rising queries）。
- 英文 base 先发；出现真实曝光后再做本地化，不提前批量翻译。
- 每篇上线后 IndexNow 推送 Bing / Yandex，Google 侧靠 sitemap + GSC 手动提交。

---

## 五、复测清单（上线后补）

- [ ] GSC 建站后 4 周导出真实查询词，与本报告对照，验证选词命中率
- [ ] Ahrefs/Semrush 复核每个词的 KD 与搜索量，替换明显低估/高估项
- [ ] 记录每个词的排名、曝光、点击和询盘来源（表单 sourceContext 已带 page 字段）
