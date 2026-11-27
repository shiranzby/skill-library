# Cloudflare 全家桶架构与低占用工程规范

基于 40+ 线上 Cloudflare Workers / Pages 生产实例的长期运行经验，本规范用于指导零服务器成本、高响应速度、极低 KV 写入占用的全栈 Web 应用架构设计。

---

## 1. 存储与计算选型矩阵

| 数据类型 | 推荐产品 | 原因与免费额度考量 |
| --- | --- | --- |
| 历史记录、明细账单、日志、聚合统计、多维对比 | **Cloudflare D1 (SQLite)** | 免费 500 万读/日 + 10 万写/日，支持 SQL 聚合与复合主键 `INSERT OR REPLACE`，历史不可变数据落库后永久直读 |
| 站点配置、用户偏好、短期登录 Session、小索引 | **Cloudflare KV** | 边缘超低延迟读；**严格控制写入频次**（免费仅 1,000 次写/日），禁止高频覆写历史数组 |
| 音频/视频/图片/大附件/静态备份归档 | **Cloudflare R2** | 零出口流量费，适合媒体处理、图床、AI 摘要产物归档 |
| 纯前端 SPA / 静态文档 / GitHub Pages 演示 | **Cloudflare Pages** | 无限带宽、Git 自动构建预览，与 Workers API 通过同域路由或自定义域名协同 |
| 需要强一致状态/实时房间/长连接 | **Durable Objects** | 仅在确需单点强一致或 WebSocket 广播时引入，避免过度设计 |

---

## 2. 不可变历史数据落库 D1 + KV→D1 透明迁移模式

历史已结周期（如过去月份、已完成任务、历史快照）具有**不可变性**：首次拉取落库后永久直读 D1，并将确认为空的周期标记 `is_empty = 1`，避免每次打开页面都重复请求外部上游。

```sql
-- 通用按周期存储表结构（复合主键天然幂等）
CREATE TABLE IF NOT EXISTS monthly_records (
  entity_id TEXT NOT NULL,
  period TEXT NOT NULL,           -- YYYY-MM
  payload_json TEXT,              -- 完整结构化明细
  metric_primary REAL,            -- 常用查询指标直接拆列便于 SQL 聚合
  metric_secondary REAL,
  is_empty INTEGER DEFAULT 0,     -- 1 表示已确认无上游数据，不再重复探测
  updated_at TEXT NOT NULL,
  PRIMARY KEY (entity_id, period)
);

CREATE TABLE IF NOT EXISTS daily_snapshots (
  entity_id TEXT NOT NULL,
  day TEXT NOT NULL,              -- YYYY-MM-DD（按业务时区，如东八区）
  ym TEXT NOT NULL,               -- YYYY-MM，配合索引加速按月查询
  metrics_json TEXT NOT NULL,
  updated_at TEXT NOT NULL,
  PRIMARY KEY (entity_id, day)
);
CREATE INDEX IF NOT EXISTS idx_daily_entity_ym ON daily_snapshots(entity_id, ym);
```

```ts
// KV -> D1 透明一次性迁移与 D1 优先读取模板（支持本地单测无 DB 时自动回退 KV）
export async function getDailySnapshots(env: Env, entityId: string, ym: string) {
  if (env.DB) {
    const { results } = await env.DB.prepare(
      'SELECT day, metrics_json FROM daily_snapshots WHERE entity_id = ? AND ym = ? ORDER BY day ASC'
    ).bind(entityId, ym).all<{ day: string; metrics_json: string }>();
    if (results.length > 0) return results.map(r => ({ day: r.day, ...JSON.parse(r.metrics_json) }));

    // 若 D1 为空但旧 KV 有历史数据，一次性自动迁移并落库
    const legacy = await env.KV.get<Array<{ day: string; [k: string]: unknown }>>(`history:${entityId}:${ym}`, 'json');
    if (legacy && legacy.length > 0) {
      const stmts = legacy.map(item =>
        env.DB!.prepare(
          'INSERT OR REPLACE INTO daily_snapshots (entity_id, day, ym, metrics_json, updated_at) VALUES (?, ?, ?, ?, ?)'
        ).bind(entityId, item.day, ym, JSON.stringify(item), new Date().toISOString())
      );
      await env.DB.batch(stmts);
      return legacy;
    }
    return [];
  }
  return (await env.KV.get<unknown[]>(`history:${entityId}:${ym}`, 'json')) || [];
}
```

---

## 3. 前端防竞态请求（Sequence Guard）与超时保护

切换下拉选项、筛选器或快速点击标签时，旧请求可能晚于新请求返回并覆盖最新界面。所有异步渲染函数必须引入递增序号校验：

```js
let LOAD_SEQ = 0;
async function loadPanelData(params) {
  const seq = ++LOAD_SEQ;
  showLoadingState();
  const data = await fetchJson(`/api/data?${new URLSearchParams(params)}`);
  if (seq !== LOAD_SEQ) return; // 已有更新的请求发出，直接丢弃过期响应
  renderPanel(data);
}
```

后端调用外部上游时，统一使用 `AbortSignal.timeout(ms)`（如 10s–15s）并做结构化错误归类，防止单个慢上游拖死整个并发批次。

---

## 4. Cron 定时任务与可观测性诊断端点

- **双重触发**：同时支持 Cloudflare `triggers.crons` 与外部调度中心 Webhook（如 `/internal/cron`，通过 `X-Cron-Token` + 常量时间比对鉴权）。
- **异步非阻塞**：默认通过 `ctx.waitUntil(...)` 立即返回 `202 Accepted`，避免调度器超时；同时支持 `?sync=1` 供手动诊断同步等待结果。
- **内置连通性诊断端点**：提供 `/api/health`（公开）与 `/api/diagnostics/upstream`（需鉴权），返回上游状态码、耗时与存储模式（`storage: "D1" | "KV"`），极大降低线上排障成本。
- **密钥零丢失部署**：通过 REST API 部署 Worker 时务必携带 `keep_bindings: ["secret_text"]`，避免覆盖已绑定的线上机密变量。
