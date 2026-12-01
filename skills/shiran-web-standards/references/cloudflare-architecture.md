# Cloudflare 全家桶架构与低占用工程规范

基于 40+ 线上 Cloudflare Workers / Pages 生产实例的长期运行经验，本规范用于指导零服务器成本、高响应速度、极低 KV/D1/DO/R2 读写占用的全栈 Web 应用架构设计。

> **核心原则（最低限度读写 + 可用高性能）**：在保证业务功能完全可用的基础上，追求**最低限度的存储读写次数与最高响应性能**——**尽量不用 KV**（免费仅 1,000 写/日），**能合并就合并**（`batch()` 事务 / 内存聚合定时刷盘），**能用内存或边缘缓存就缓存**，**不做无意义的反复读写与大批量全表扫描**。

---

## 1. 存储与计算选型矩阵

| 数据类型 | 推荐产品 | 原因与免费额度考量 |
| --- | --- | --- |
| 业务数据、配置表 (`kv_meta`)、会话、日志、聚合统计 | **Cloudflare D1 / DO SQLite（默认首选）** | 免费 500 万读/日 + 10 万写/日，单表 `kv_meta` 即可替代 KV 且写入额度高 100 倍；历史不可变数据落库后永久直读 |
| 极低频纯只读静态边缘缓存（尽量不用） | **Cloudflare KV（谨慎引入）** | 免费版仅 **1,000 次写/日** 且 `list()` 极慢计次；**默认尽量不用 KV**，禁止存放高频更新状态、会话或历史数组 |
| 音频/视频/图片/大附件/静态备份归档 | **Cloudflare R2** | 零出口流量费，适合媒体处理、图床、AI 摘要产物归档 |
| 纯前端 SPA / 静态文档 / GitHub Pages 演示 | **Cloudflare Pages** | 无限带宽、Git 自动构建预览，与 Workers API 通过同域路由或自定义域名协同 |
| 需单点强一致状态 / 实时房间 / D1 库数已满 | **Durable Objects (SQLite)** | 内置 SQLite 存储与常驻内存，热配置可内存缓存；注意严格防止全表扫描触发免费读行上限 |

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

## 2.5 SQLite（D1 / DO）防全表扫描与读写放大六大红线

Cloudflare D1 与 Durable Objects SQLite 免费版额度均为 **500 万行读/日 + 10 万行写/日**（**按实际扫描行数计费，而非返回行数**）。以下六条为强制红线：

1. **严禁 `NOT IN (SELECT ...)` 与高频逐条裁剪日志**
   - ❌ 反例（每次写入触发 2 次全表扫描 = 1,000+ 行读/次，多实例每分钟跑一天即爆额）：
     `DELETE FROM logs WHERE id NOT IN (SELECT id FROM logs ORDER BY id DESC LIMIT 500)`
   - ✅ 正解（内存计数每 200 次写或低频 Cron 触发一次，走主键 B-Tree 索引）：
     ```sql
     SELECT id FROM logs ORDER BY id DESC LIMIT 1 OFFSET 500;
     DELETE FROM logs WHERE id <= ?;
     ```
2. **高频路径严禁无索引扫描与 N+1 查询**
   - 所有 `WHERE`、`ORDER BY`、`JOIN` 字段必须建复合索引；禁止在 `for`/`.map()` 循环中逐条 `SELECT`（如批量拉取当日统计应改为单条 `WHERE day = ?` 一次性组装 `Map`）。
   - 禁止在高频路径执行 `SELECT COUNT(*)` 全表计数或前导通配符 `LIKE '%keyword%'`。
3. **热配置内存缓存 + DO 内存热缓冲定时刷盘（Write-Behind，降写 95%+）**
   - **原理与成本**：每个 Durable Object 在全球单点运行且免费自带 **128MB 内存**，读写 JS 内存对象（`Map` / 数组）**完全免费且 0 SQLite 行读写**。
   - **分级持久化规范**：
     - **纯内存态（0 写盘）**：秒/分钟级临时调度队列与短租约（如 1–3 分钟 `queue`/`active`）、常规成功心跳的实时滚动日志（内存环形缓冲保留最近 100–200 条）。
     - **内存聚合 + 定时合并刷盘（每 5–15 分钟 1 次写盘）**：高频统计计数（`daily_stats`、`total_queries`、`total_ok`）、心跳最新时间戳与延迟、调度器 `heartbeat`；接口查询时将内存增量与 SQLite 合并返回，UI 依然 100% 实时。
     - **立即同步落盘**：用户配置/账号凭证增删改、Token 轮换、异常/告警/状态跳变、自动唤醒事件，确保 DO 休眠或发版重启后核心资产 0 丢失。
   - 无状态 Workers 场景使用 `caches.default`（Edge Cache API）缓存只读热数据，减少回源与 D1 读行。
4. **高频 Cron / 心跳上线前必须做读写预算核算**
   - 必算公式：`日读行 = 实例数 × 日频次 × 单次扫描行数`、`日写行 = 实例数 × 日频次 × 单次写入行数`。
   - 红线阈值：在目标最大规模（如 20–50 实例）下，**日读行 < 100 万（20%）、日写行 < 2 万（20%）**；超标则必须合并写入、仅异常/状态变更落明细日志或拉长聚合窗口。
5. **代码审查与单测必须拦截扫描风险**
   - 审查所有 `sql.exec` / `DB.prepare` 语句：关键查询确认走索引（`EXPLAIN QUERY PLAN` 输出 `SEARCH ... USING INDEX` 而非 `SCAN`）。
6. **顶层配额异常友好降级**
   - Worker 顶层 `fetch()` 必须捕获 `Exceeded allowed rows` 等平台限额异常，返回结构化 JSON（503）或中文说明页（含 UTC 00:00 重置提示），禁止裸露 Cloudflare `Error 1101`。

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
