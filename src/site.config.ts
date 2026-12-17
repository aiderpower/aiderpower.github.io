// ---------------------------------------------------------------------------
// 站点级配置。所有外链、品牌口径、询盘端点集中在这里，改一处即可。
// ---------------------------------------------------------------------------

export const SITE = {
  // 与 astro.config.mjs 的 site 保持一致
  url: 'https://aiderpower.github.io',
  // Shared organization entity id across both sites (voltgenax.com + this one).
  // Anchored on the authoritative main site so both properties resolve to ONE
  // entity for Google E-E-A-T / AI citation. Keep this value stable forever —
  // an @id is an identifier, not a URL that should follow this site's domain.
  orgId: 'https://voltgenax.com/#organization',
  // Cross-site identity link: points to the product/main site of the same entity.
  orgSameAs: 'https://voltgenax.com/',
  brand: 'Aider Power',
  // 对外身份口径：Kangwo Holding 厦门直属营运中心。禁止写成 equipment co., ltd. / agency
  identity: 'Xiamen operations center of Kangwo Holding',
  salesEmail: 'clara@aider-xm.com',
  title: 'Generator Sizing & Selection Guide | Aider Power',
  description:
    'Engineering guides for sizing, rating and specifying diesel generators — standby vs prime, wet stacking, ATS, load banks and application-specific selection.',
};

// ---------------------------------------------------------------------------
// 询盘落地方式（二选一）
//
// mode: 'formsubmit'  —— 推荐先跑通。第三方表单服务，零后端、零注册，
//                        POST 直接把线索发到 salesEmail 邮箱，静态站立即可用。
//
// mode: 'api'         —— 线索直接进现有 voltgenax.com 后台（D1 inquiries 表）。
//                        前提：先给线上 /api/inquiries 加 CORS 白名单，见
//                        docs/INQUIRY_API_CORS.md。否则浏览器跨域会被拦截。
// ---------------------------------------------------------------------------
export const INQUIRY = {
  mode: 'formsubmit' as 'formsubmit' | 'api',

  // formsubmit.co：第一次提交后去邮箱点一次确认链接即可生效（免费，无广告）
  formsubmitEndpoint: `https://formsubmit.co/${SITE.salesEmail}`,
  thanksPath: '/contact/?sent=1',

  // 线上系统接口。切到 api 模式前必须完成 CORS 改造。
  apiEndpoint: 'https://voltgenax.com/api/inquiries',
};
