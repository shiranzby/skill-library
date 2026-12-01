# 设计令牌规范（Design Tokens & Theming）

基于对 `bilisum.cc.cd`、`musictag.cc.cd`、`shytts.cc.cd`、`shyrun.cc.cd`、`cron.shyapi.de5.net`、`1.shydev.cc.cd` 及 `shiran-theme-toggle` 的实测审查，所有 Web 项目统一采用**三层语义令牌**与**单一主题状态源**。

---

## 1. 令牌分层原则

1. **表面层（Surface）**：`--bg`（页面底色）→ `--surface`（卡片/面板）→ `--surface-2`（内嵌弱底/表头）→ `--soft`（悬停/标签底）。
2. **文本层（Ink）**：`--ink`（主文）→ `--ink-2`（正文/次标题）→ `--muted`（辅助说明）→ `--muted-2`（弱提示/占位符）。
3. **语义色（Semantic）**：`--brand` / `--green` / `--amber` / `--red` / `--purple` / `--cyan`，每种语义色成对提供前景色（`*-ink`）与浅底色（`*-bg`），确保浅色与暗黑模式下对比度均达标（WCAG AA ≥ 4.5:1）。
4. **结构与动效令牌**：圆角（`--radius`）、阴影（`--shadow-xs/sm/md/lg`）、边框（`--line` / `--line-strong`）、布局尺寸（`--sidebar-w` / `--topbar-h`）以及标准缓动曲线。

---

## 2. 通用 CSS 令牌与多套商业皮肤模板

直接复制作为全局样式起点，通过 `html[data-theme="..."]` 一键切换日夜与多套配色：

```css
:root {
  /* 布局尺寸 */
  --sidebar-w: 236px;
  --sidebar-rail-w: 66px;
  --topbar-h: 58px;

  /* 圆角阶梯 */
  --r-xs: 6px;
  --r-sm: 8px;
  --r-md: 11px;
  --r-lg: 14px;
  --r-pill: 999px;

  /* 标准层级 (z-index 阶梯，禁止随意写 99999) */
  --z-topbar: 25;
  --z-sb-mask: 35;
  --z-sidebar: 40;
  --z-popover: 60;
  --z-select-menu: 85;
  --z-modal: 100;
  --z-tooltip: 120;
  --z-toast: 140;

  /* 动效曲线（跨项目高频验证） */
  --ease-spring: cubic-bezier(.34, 1.38, .64, 1); /* 滑块/胶囊切换 */
  --ease-out: cubic-bezier(.16, 1, .3, 1);         /* 弹窗/菜单入场 */
  --ease-rail: cubic-bezier(.22, 1, .36, 1);       /* 侧边栏展开收缩 */

  /* 字体与数字对齐（苹方优先） */
  --font-sans: "PingFang SC", "苹方-简", "Hiragino Sans GB", -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", sans-serif;
  --font-mono: "SF Mono", ui-monospace, SFMono-Regular, Consolas, "Liberation Mono", monospace;

  /* 默认主题：清雅云白 (cloud) */
  --bg: #f3f5fa;
  --surface: #ffffff;
  --surface-2: #f8fafc;
  --soft: #eef2f7;
  --input-bg: #ffffff;
  --sidebar-bg: #ffffff;
  --topbar-bg: rgba(255, 255, 255, .86);

  --ink: #0f172a;
  --ink-2: #334155;
  --muted: #64748b;
  --muted-2: #94a3b8;

  --line: #e2e8f0;
  --line-strong: #cbd5e1;

  --brand: #2563eb;
  --brand-2: #4f46e5;
  --brand-soft: #eff6ff;
  --brand-line: rgba(37, 99, 235, .28);

  --green: #16a34a; --green-bg: #dcfce7; --green-ink: #15803d;
  --amber: #d97706; --amber-bg: #fef3c7; --amber-ink: #b45309;
  --red: #dc2626;   --red-bg: #fee2e2;   --red-ink: #b91c1c;
  --purple: #7c3aed;--purple-bg: #ede9fe;--purple-ink: #6d28d9;
  --cyan: #0891b2;  --cyan-bg: #cffafe;  --cyan-ink: #0e7490;

  --shadow-xs: 0 1px 2px rgba(15, 23, 42, .04);
  --shadow-sm: 0 2px 8px -2px rgba(15, 23, 42, .06);
  --shadow-md: 0 8px 24px -6px rgba(15, 23, 42, .10);
  --shadow-lg: 0 18px 42px -12px rgba(15, 23, 42, .18);
}

/* 深邃极夜 (midnight / dark) */
html[data-theme="midnight"],
html[data-theme="dark"] {
  --bg: #0b1120;
  --surface: #111a2e;
  --surface-2: #16223a;
  --soft: #1e2d4a;
  --input-bg: #0f172a;
  --sidebar-bg: #0f172a;
  --topbar-bg: rgba(15, 23, 42, .84);

  --ink: #f1f5f9;
  --ink-2: #cbd5e1;
  --muted: #94a3b8;
  --muted-2: #64748b;

  --line: rgba(148, 163, 184, .16);
  --line-strong: rgba(148, 163, 184, .28);

  --brand: #3b82f6;
  --brand-2: #6366f1;
  --brand-soft: rgba(59, 130, 246, .16);
  --brand-line: rgba(59, 130, 246, .36);

  --green-bg: rgba(22, 163, 74, .18); --green-ink: #4ade80;
  --amber-bg: rgba(217, 119, 6, .18); --amber-ink: #fbbf24;
  --red-bg: rgba(220, 38, 38, .20);   --red-ink: #f87171;
  --purple-bg: rgba(124, 58, 237, .2);--purple-ink: #c4b5fd;
  --cyan-bg: rgba(8, 145, 178, .2);   --cyan-ink: #67e8f9;

  --shadow-sm: 0 2px 10px rgba(0, 0, 0, .35);
  --shadow-md: 0 10px 28px rgba(0, 0, 0, .48);
  --shadow-lg: 0 20px 48px rgba(0, 0, 0, .62);
}

/* 可选扩展皮肤：碧海青岚 (ocean) / 暖砂琥珀 (warm) / 翡翠森语 (emerald) */
html[data-theme="ocean"]   { --bg: #edf6fc; --brand: #0284c7; --brand-2: #0ea5e9; --brand-soft: #e0f2fe; }
html[data-theme="warm"]    { --bg: #f8f5ef; --surface: #fffdf9; --brand: #d97706; --brand-2: #ea580c; --brand-soft: #fef3c7; }
html[data-theme="emerald"] { --bg: #eff8f4; --brand: #059669; --brand-2: #10b981; --brand-soft: #d1fae5; }

/* 数值排版必须开启等宽数字，防止刷新时左右抖动 */
.num, .mono { font-variant-numeric: tabular-nums; }
.mono { font-family: var(--font-mono); }
```

---

## 3. 首屏防闪烁脚本与 `shiran-theme-toggle` 接入契约

### 3.1 `<head>` 首屏防白屏闪烁（必须在样式加载前执行）

```html
<script>
(() => {
  const key = 'app_theme_v1';
  let t = '';
  try { t = localStorage.getItem(key) || ''; } catch {}
  if (!t) t = matchMedia('(prefers-color-scheme: dark)').matches ? 'midnight' : 'cloud';
  document.documentElement.dataset.theme = t;
})();
</script>
```

### 3.2 接入自有日夜切换组件（`shiran-theme-toggle`）选型与四条边界

当项目需要日夜主题切换时，**严禁自行随便手搓一个粗糙的切换按钮或纯文字/普通图标开关**，必须复用自有仓库 `F:\WorkSpace\Myproject\06-监控与效率应用\日夜主题切换\shiran-theme-toggle`（GitHub：`https://github.com/shiranzby/Day-night-toggle-button`）：

- **版本选型铁律**：
  1. **默认使用第四版（`v4.0/index.html`）**：当用户未明确指定版本时，默认采用 **v4.0**，保留其太阳/月亮/云朵胶囊与全屏揭示动效的最佳观感。
  2. **长页面/卡顿场景改用第五版（`v5.0/`）**：当页面内容过长、节点繁多导致 v4.0 动画卡顿时，改用性能优化的 **v5.0**（先读仓库 `AI-INTEGRATION.md` 与 `SOUL.md`，使用 `components/theme-button.js`、`components/theme-controller.js` 与 `adapters/flow-wave.js`）。
- **接入四条边界（v5.0 / 宿主已有 store 时）**：
  1. **唯一写入者**：若宿主已有主题 store（或 `data-theme` 控制器），只接入 `components/theme-button.js` 监听 `change` 的 `event.detail` 与 `event.point`，禁止两个控制器同时改 DOM。
  2. **长文页面必须声明 `pageSize: 'long'`**：不盲目对超长文档触发整页 View Transition 或收集 `*`，给固定侧边栏/抽屉标记 `data-theme-static`。
  3. **点击坐标来源**：直接读取本次 `change` 事件携带的 `event.point`（视口 CSS 坐标），不靠晚到的全局 `click` 猜测。
  4. **降低动态效果尊重**：检测 `prefers-reduced-motion: reduce` 时降级为即时换色。
