# Google Trends 关键词趋势分析（真实数据）

> 采集日期：2026-12-17 ｜ 数据源：Google Trends（经 trendspy API 拉取，原始数据存 `data/trends/*.json`）
> 图表：`docs/trends/*.png` ｜ 复现脚本：`scripts/fetch_trends.py` + `scripts/render_trends.py`

## 数据口径（先读，避免误用）

- Google Trends 返回的是**相对搜索热度 0–100**，不是搜索量，也不是流量。100 = 该批次内的峰值。
- **不同批次的数字不可横向比较**。本分析的对比只在每个批次内部有效。
- 同一批次里量级差距过大时，小词会被压扁（如 `generator` 会把 `diesel generator` 压到 1），所以宽泛词单独拉、同量级词放一批。
- 近 12 个月多数词呈下降，但 5 年长周期是上升的——短期波动可能来自季节性或 Google 采样，**不要据此下"行业衰退"的结论**。

---

## 一、核心结论（对选词的直接影响）

1. **`standby generator` 是定额三词里唯一有规模且在上行的词**：均值 13.8，下半年 9.9→17.5，逆势上涨。`prime generator`(3.2)、`continuous generator`(1.2) 量级小且下滑。
   → **印证第一篇文章选 ESP vs PRP 是对的，但主关键词应押 `standby`，`prime`/`continuous` 作为文内长尾覆盖，不单独立页。**

2. **`generator calculator` 热度远高于 `generator sizing`/`selection`**（48.8 vs 11.5 / 16.2）。
   → **选型工具页的标题和 H1 应主打 "Generator Calculator / Sizing Calculator"，而不是 "Sizing Guide"。** 工具页比文章页更有流量潜力。

3. **痛点词里 ATS 断层领先**：`automatic transfer switch` 59.3，是 `load bank test`(15.2) 的近 4 倍、`wet stacking`(8.2) 的 7 倍。
   → **ATS 应提前到第一批第二篇，优先于湿堆积。** 这与 GSC 真实数据（ATS 占 85% 曝光）完全一致——两个独立数据源交叉验证了同一结论。

4. **`diesel generator` 与 `gas generator` 热度接近**（31.4 vs 34.4），`silent generator` 明显小（6.2）。
   → 柴油/天然气对比内容有需求基础；`silent` 更适合作为限定词（silent diesel generator）而非主题词。

5. **需求地域与预设不同**：`generator price` 在巴基斯坦全球排第 11（价格敏感、需求强），但 `diesel generator` 泛词在印尼仅排 112、土耳其 143——说明非英语市场用本国语搜的比例高。
   → **英文 base 站的正确打法是承接"英语采购商 + 信息型长尾"，本地语种词要等 GSC 验证后再做，不要一上来铺多语。**

---

## 二、相关查询词（rising，真实上涨的长尾）

来自 `related_diesel_generator.json` / `related_generator_sizing.json`：

| 来源词 | 上涨查询（rising） | 我们的覆盖情况 |
|---|---|---|
| diesel generator | `silent diesel generator`, `silent generator`, `diesel generator set`, `diesel electric generator`, `best diesel generator` | ❌ 未覆盖 → 可作为后续文章/类别页 |
| generator sizing | `standby generator sizing`, `backup generator sizing`, `generator sizing guide`, `portable generator sizing` | ✅ 选型工具 + standby 文章已覆盖核心 |

> 说明：`related queries` 触发了 Google 配额限制，只成功拿到这 2 个词的数据。其余词待配额恢复后可用 `scripts/fetch_trends.py` 重跑。

---

## 三、图表索引与解读

| 图表 | 关键读数 |
|---|---|
| `cmp_duty_terms.png` | standby 13.8 / prime 3.2 / continuous 1.2；standby 逆势上行 |
| `cmp_selection.png` | calculator 48.8 远超 sizing 11.5；但三者近半年都回落 |
| `cmp_pain.png` | ATS 59.3 断层第一，但下半年从峰值 100 掉到 ~30；wet stacking 8.2 小众但稳定 |
| `cmp_fuel.png` | diesel 31.4 ≈ gas 34.4；silent 6.2 |
| `longterm_5y.png` | diesel generator 5 年 27.7→42.8 上升；ATS 3.5→6.7 上升 |
| `country_PK/ID/TR.png` | 巴基斯坦 30.4 > 印尼 38.6 > 土耳其 19.5（单词单国，数值为该国内相对值） |
| `geo_generator_price.png` | 巴基斯坦 `generator price` 全球第 11 |

---

## 四、对 KEYWORD_RESEARCH.md 的修正建议

1. 第一篇定额文章：**主词改为 `standby generator`/`standby vs prime generator rating`**，prime/continuous 降为文内覆盖。
2. 选型工具页：**标题/H1 用 "Generator Sizing Calculator"**，抢 `generator calculator` 这个高热度词。
3. 第二篇优先级：**ATS 提前**（TRENDS + GSC 双验证），湿堆积降到第三。
4. 新增观察词（rising）：`silent diesel generator`、`best diesel generator` —— 进观察池，暂不单独建页。
5. 本地化节奏不变：先看英文 GSC 数据，非英语市场的泛词热度低印证了"别急着铺多语"。

---

## 五、数据局限与后续

- 本分析无绝对搜索量/CPC/竞争度（需 Ahrefs/Semrush）。Trends 只回答"相对热度与走势"。
- 相关查询词只拿到 2/4，配额恢复后重跑补全。
- 建议上线 4 周后用本站 GSC 数据与本报告对照，验证"英文信息型长尾"的实际曝光。
