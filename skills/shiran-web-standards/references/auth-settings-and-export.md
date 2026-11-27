# 实用安全、鉴权、设置中心与数据导出规范

适用于所有自托管控制台、个人工作台与团队 SaaS 工具，保证开箱安全、设置丰富且用户对数据拥有完全主权。

---

## 1. 管理员登录鉴权（Workers 原生 Web Crypto 实现）

- **密码存储**：绝不明文存储密码，使用随机 16 字节 `salt` + `SHA-256`（或 `PBKDF2`），比对时采用常量时间字符串比较防止时序攻击。
- **会话机制**：随机 32 字节 Token → 仅将 `sha256(token)` 存入 KV 并绑定 `sessionVersion` 与 `expirationTtl`；浏览器端设置 `HttpOnly; Secure; SameSite=Lax` Cookie。
- **一键全端注销**：修改密码或点击「注销其他设备」时将 `sessionVersion + 1`，所有旧设备会话即时失效，同时为当前设备签发新 Cookie 不踢出本人。

```ts
// 常量时间比较（防时序攻击）
export async function timingSafeEqualStr(a: string, b: string): Promise<boolean> {
  const enc = new TextEncoder();
  const ka = await crypto.subtle.digest('SHA-256', enc.encode(a));
  const kb = await crypto.subtle.digest('SHA-256', enc.encode(b));
  const va = new Uint8Array(ka);
  const vb = new Uint8Array(kb);
  let diff = 0;
  for (let i = 0; i < va.length; i++) diff |= va[i] ^ vb[i];
  return diff === 0 && a.length === b.length;
}

// 加盐哈希
export async function hashPassword(password: string, salt: string): Promise<string> {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(`${salt}:${password}`));
  return [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
}
```

---

## 2. 设置中心标准分栏架构

侧边栏入口统一简洁命名为「**设置**」，内部采用水平弹簧滑块分段（`settings-nav`），推荐 4 个清晰职责分栏：

1. **显示与偏好（Display / Preferences）**：
   - 按业务实体/类别分组的字段显隐复选框（全局默认 + 单项覆盖）；
   - 一键预设（全部开启 / 仅看核心）。
2. **外观与站点品牌（Appearance & Branding）**：
   - 站点品牌名称、副标题/Slogan、Logo 强调色（实时预览）；
   - 默认视图版本（设计版 / 卡片版 / 列表版）、默认打开子标签、默认图表时间跨度；
   - 多套配色主题卡片（点击即时预览）+ 隐私脱敏模式开关；
   - **数据备份区**：一键导出脱敏配置 JSON + 业务汇总 CSV。
3. **账户密码与登录鉴权（Auth & Security）**：
   - 开启/关闭登录鉴权开关、修改管理员用户名与密码（需校验当前密码）；
   - 会话免登录有效期（天）、一键注销其他设备会话、外部 Cron Token 状态指示。
4. **通知推送与告警（Notifications & Alerts）**：
   - 顶部精简复选框控制触发时机（定时汇总、异常告警、阈值预警），去掉花哨 Emoji；
   - 单一下拉/切换选择推送渠道（SMTP 邮箱、Telegram、Bark、企业微信、钉钉、飞书、PushPlus、ServerChan、自定义 Webhook）；
   - **可编辑消息模板 + 点击插入变量标签**（如 `{名称}` `{时间}` `{状态}` `{关键指标}`）+ **实时发送预览面板** + 一键测试推送。

---

## 3. 前端零依赖脱敏导出（JSON & UTF-8 BOM CSV）

```js
// 1. 导出脱敏配置 JSON（严格剥离 credentials / token / password）
function exportSafeConfigJson(config, items) {
  const safe = {
    exportedAt: new Date().toISOString(),
    site: config.site,
    display: config.display,
    items: items.map(({ id, label, group }) => ({ id, label, group })),
  };
  downloadBlob(JSON.stringify(safe, null, 2), `config-backup-${todayStr()}.json`, 'application/json;charset=utf-8');
}

// 2. 导出带 UTF-8 BOM 的 CSV（确保 Windows Excel 打开中文绝不乱码）
function exportSummaryCsv(headers, rows, filenamePrefix = 'export') {
  const escapeCell = (v) => `"${String(v ?? '').replace(/"/g, '""')}"`;
  const csv = '\uFEFF' + [headers, ...rows].map(r => r.map(escapeCell).join(',')).join('\r\n');
  downloadBlob(csv, `${filenamePrefix}-${todayStr()}.csv`, 'text/csv;charset=utf-8');
}

function downloadBlob(content, filename, type) {
  const blob = new Blob([content], { type });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = filename;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1500);
}
```
