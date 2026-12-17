# 询盘接入线上系统：CORS 改造说明

## 背景

线上询盘接口 `POST https://voltgenax.com/api/inquiries` 目前**只允许同源调用**。实测跨域预检：

```
curl -X OPTIONS https://voltgenax.com/api/inquiries \
  -H "Origin: https://aiderpower.github.io" \
  -H "Access-Control-Request-Method: POST"
# → HTTP 405，无 Access-Control-Allow-Origin 头
```

静态站如果用 `INQUIRY.mode = 'api'` 直接从浏览器 fetch 这个接口，会被浏览器同源策略拦截。要在静态站直连线上接口，必须给线上接口加 CORS。

## 方案对比（先看清代价）

| 方案 | 线索去向 | 改动量 | 风险 | 建议 |
|---|---|---|---|---|
| A. FormSubmit（当前默认） | 邮箱 | 零 | 依赖第三方；首次需邮箱确认 | **先用它跑通** |
| B. 改线上接口加 CORS | 现有 D1 后台统一管理 | 改生产代码 + 重新部署 | 开放一个公开写接口 | 需要统一线索管理时再用 |
| C. 自建轻量 API（Cloudflare Worker） | 自有库 | 中 | 要维护密钥与部署 | 长期、量起来后考虑 |

> ⚠️ 方案 B 会让一个公开可写的接口对白名单来源开放。CORS 不是鉴权——它只挡浏览器，挡不住脚本伪造 POST。线上接口目前**没有任何鉴权**（见 `src/app/api/inquiries/route.ts`），一旦跨域开放，任何人都能朝你的询盘库写垃圾数据。因此如果走 B，**必须**同时加上 honeypot + 速率限制 + 来源 token。

## 方案 B 的线上接口改造（示例）

在 `powerMotor/frontend/src/app/api/inquiries/route.ts` 增加：

```ts
const ALLOWED_ORIGINS = new Set([
  'https://aiderpower.github.io',
  'https://voltgenax.com',
]);

function corsHeaders(origin: string | null): HeadersInit {
  return origin && ALLOWED_ORIGINS.has(origin)
    ? {
        'Access-Control-Allow-Origin': origin,
        'Access-Control-Allow-Methods': 'POST, OPTIONS',
        'Access-Control-Allow-Headers': 'Content-Type',
        Vary: 'Origin',
      }
    : {};
}

export async function OPTIONS(request: NextRequest) {
  const origin = request.headers.get('origin');
  const headers = corsHeaders(origin);
  if (!('Access-Control-Allow-Origin' in headers)) {
    return new NextResponse(null, { status: 403 });
  }
  return new NextResponse(null, { status: 204, headers });
}

// POST 里，在返回前把 corsHeaders 合并进 NextResponse.json 的第二个参数
```

再补最小防护：

1. **Honeypot**：本站表单已带 `_honey` 隐藏字段；线上 `POST` 里若 `body._honey` 非空，直接返回成功但不入库。
2. **速率限制**：按 IP 在 Workers KV / D1 里记录 5 分钟内提交次数，超限返回 429。
3. **来源 token**：本站表单带一个固定 `source: 'github-pages-guides'`；线上可对该来源单独限流，不接受产品 ID 数组等敏感字段。

改完重新部署线上站点，然后在 `src/site.config.ts` 把 `INQUIRY.mode` 改为 `'api'`。

## 验证

```bash
curl -X OPTIONS https://voltgenax.com/api/inquiries \
  -H "Origin: https://aiderpower.github.io" \
  -H "Access-Control-Request-Method: POST" \
  -H "Access-Control-Request-Headers: content-type" -i
# 期望：HTTP 204 且含 Access-Control-Allow-Origin
```
