# 设计令牌规范（Design Tokens & Theming）

基于对 `bilisum.cc.cd`、`musictag.cc.cd`、`shytts.cc.cd`、`shyrun.cc.cd`、`cron.shyapi.de5.net`、`1.shydev.cc.cd` 及 `shiran-theme-toggle` 的实测审查，所有 Web 项目统一采用**三层语义令牌**与**单一主题状态源**。

---

## 1. 令牌分层原则

1. **表面层（Surface）**：`--bg`（页面底色）→ `--surface`（卡片/面板）→ `--surface-2`（内嵌弱底/表头）→ `--soft`（悬停/标签底）。
2. **文本层（Ink）**：`--ink`（主文）→ `--ink-2`（正文/次标题）→ `--muted`（辅助说明）→ `--muted-2`（弱提示/占位符）。
3. **语义色（Semantic）**：`--brand` / `--green` / `--amber` / `--red` / `--purple` / `--cyan`，每种语义色成对提供前景色（`*-ink`）与浅底色（`*-bg`），确保浅色与暗黑模式下对比度均达标（WCAG AA ≥ 4.5:1）。
4. **结构与动效令牌**：圆角（`--radius`）、阴影（`--shadow-xs/sm/md/lg`）、边框（`--line` / `--line-strong`）、布局尺寸（`--sidebar-w` / `--topbar-h`）以及标准缓动曲线。

---

## 2. 多样化结构级 UI 风格体系（对标 `music.shyapi.de5.net`：`data-skin` × `data-mode` 双维正交）

> **禁止只换主色调的敷衍皮肤**：严禁使用仅改 `--bg` / `--brand` 的低质单调皮肤（如旧版「清雅云白 / 深邃极夜 / 碧海青岚 / 暖砂琥珀 / 翡翠森语」）。所有需要多风格或高质感界面的项目，必须采用 **结构级 `data-skin`（5 套完整视觉语言）× `data-mode="light|dark"`（由 `shiran-theme-toggle` 驱动）** 双维正交架构：不同风格在**背景纹理（网格/光晕）、毛玻璃模糊（`--card-blur`）、圆角阶梯、投影层次、边框对比度与强调色**上具有鲜明差异。

### 2.1 五套标准 UI 风格定位与选型指南

| `data-skin` | 风格名称 | 视觉特征（结构级差异） | 适用场景 |
| --- | --- | --- | --- |
| `linear` | **Linear 工程台** | 顶部微弱径向光晕、`9px/12px` 利落圆角、极细 `1px` 边框、内高光微投影、无毛玻璃 | 研发控制台、API 管理、高密度工具台 |
| `bento` | **Apple Music 便当盒** | 三点彩色氛围径向渐变 + **毛玻璃半透明卡片（`blur(18-20px)`）**、`14px/20px` 大圆角、莓红强调色 | 媒体工作台、个人仪表盘、现代消费级面板 |
| `radar` | **可观测指挥大屏** | **工程经纬网格线背景** + 雷达光斑、`6px/8px` 硬朗小圆角、青蓝霓虹描边与发光边框 | 节点监控、流量观测、设备运维大屏 |
| `stripe` | **Stripe 现代清爽台** | 极净中性灰/炭黑基底、清晰中性灰边框、靛蓝商务主色、`10px/14px` 稳重圆角 | SaaS 后台、财务/账单/订阅与配置管理 |
| `salt` | **SaltUI 极净分层（默认推荐）** | **无脏投影（`--shadow: none`）**，纯靠背景明度差分层、`14px` 圆角容器、湖蓝高亮与柔和细分割线 | 长期高频使用的桌面/Web 控制台（耐看零视觉疲劳） |

### 2.2 完整 CSS 令牌模板（直接复制，5 套风格 × 浅色/深色双模）

```css
:root {
  /* 布局尺寸与层级 */
  --sidebar-w: 236px;
  --sidebar-rail-w: 66px;
  --topbar-h: 58px;
  --z-topbar: 25; --z-sb-mask: 35; --z-sidebar: 40;
  --z-popover: 60; --z-select-menu: 85; --z-modal: 100; --z-tooltip: 120; --z-toast: 140;

  /* 动效曲线与字体（苹方优先 + 等宽数字） */
  --ease-spring: cubic-bezier(.34, 1.38, .64, 1);
  --ease-out: cubic-bezier(.16, 1, .3, 1);
  --ease-rail: cubic-bezier(.22, 1, .36, 1);
  --font-sans: "PingFang SC", "苹方-简", "Hiragino Sans GB", -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", sans-serif;
  --font-mono: "SF Mono", ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}

/* ==================== A · Linear 工程台 ==================== */
html[data-skin="linear"][data-mode="light"] {
  --bg: #f7f8fa; --bg-mesh: radial-gradient(900px 360px at 50% -10%, rgba(99,102,241,.07), transparent 65%);
  --surface: #ffffff; --surface-2: #f1f3f6; --surface-glass: rgba(255,255,255,.88);
  --ink: #111318; --ink-2: #334155; --muted: #646a73; --muted-2: #94a3b8;
  --line: rgba(17,19,24,.09); --line-strong: rgba(17,19,24,.16);
  --brand: #5e6ad2; --brand-ink: #ffffff; --brand-soft: rgba(94,106,210,.11);
  --green: #0d9468; --green-bg: rgba(13,148,104,.11); --green-ink: #0d9468;
  --amber: #c27803; --amber-bg: rgba(194,120,3,.11);  --amber-ink: #c27803;
  --red: #dc2626;   --red-bg: rgba(220,38,38,.10);    --red-ink: #dc2626;
  --radius: 9px; --radius-lg: 12px;
  --shadow-sm: 0 1px 2px rgba(17,19,24,.04), 0 4px 12px rgba(17,19,24,.03);
  --card-blur: none;
}
html[data-skin="linear"][data-mode="dark"] {
  --bg: #0c0d10; --bg-mesh: radial-gradient(900px 420px at 50% -10%, rgba(120,119,198,.15), transparent 65%);
  --surface: #13151a; --surface-2: #1a1d24; --surface-glass: rgba(19,21,26,.85);
  --ink: #ededef; --ink-2: #cbd5e1; --muted: #8a8f98; --muted-2: #64748b;
  --line: rgba(255,255,255,.08); --line-strong: rgba(255,255,255,.15);
  --brand: #6e7bf2; --brand-ink: #ffffff; --brand-soft: rgba(110,123,242,.15);
  --green-bg: rgba(52,211,153,.13); --green-ink: #34d399;
  --amber-bg: rgba(251,191,36,.13); --amber-ink: #fbbf24;
  --red-bg: rgba(248,113,113,.13);  --red-ink: #f87171;
  --radius: 9px; --radius-lg: 12px;
  --shadow-sm: 0 1px 0 rgba(255,255,255,.04) inset, 0 8px 24px rgba(0,0,0,.35);
  --card-blur: none;
}

/* ==================== B · Apple Music 便当盒 ==================== */
html[data-skin="bento"][data-mode="light"] {
  --bg: #f2f3f8;
  --bg-mesh: radial-gradient(640px 420px at 10% 8%, rgba(250,45,72,.13), transparent 60%), radial-gradient(640px 420px at 90% 10%, rgba(45,212,191,.15), transparent 60%), radial-gradient(700px 480px at 50% 92%, rgba(99,102,241,.12), transparent 65%);
  --surface: rgba(255,255,255,.80); --surface-2: rgba(255,255,255,.94); --surface-glass: rgba(255,255,255,.76);
  --ink: #111827; --ink-2: #334155; --muted: #64748b; --muted-2: #94a3b8;
  --line: rgba(15,23,42,.08); --line-strong: rgba(15,23,42,.14);
  --brand: #fa2d48; --brand-ink: #ffffff; --brand-soft: rgba(250,45,72,.11);
  --green-bg: rgba(16,185,129,.12); --green-ink: #059669;
  --amber-bg: rgba(245,158,11,.13); --amber-ink: #d97706;
  --red-bg: rgba(225,29,72,.11);    --red-ink: #e11d48;
  --radius: 14px; --radius-lg: 20px;
  --shadow-sm: 0 10px 30px rgba(15,23,42,.06), 0 1px 0 rgba(255,255,255,.9) inset;
  --card-blur: blur(18px);
}
html[data-skin="bento"][data-mode="dark"] {
  --bg: #111116;
  --bg-mesh: radial-gradient(640px 420px at 10% 8%, rgba(250,45,72,.18), transparent 60%), radial-gradient(640px 420px at 90% 12%, rgba(45,212,191,.14), transparent 60%), radial-gradient(700px 480px at 50% 92%, rgba(129,140,248,.16), transparent 65%);
  --surface: rgba(28,28,36,.74); --surface-2: rgba(40,40,52,.86); --surface-glass: rgba(24,24,32,.78);
  --ink: #f5f5f7; --ink-2: #d4d4d8; --muted: #a1a1aa; --muted-2: #71717a;
  --line: rgba(255,255,255,.09); --line-strong: rgba(255,255,255,.16);
  --brand: #ff375f; --brand-ink: #ffffff; --brand-soft: rgba(255,55,95,.16);
  --green-bg: rgba(48,209,88,.14);  --green-ink: #30d158;
  --amber-bg: rgba(255,214,10,.14); --amber-ink: #ffd60a;
  --red-bg: rgba(255,69,58,.15);    --red-ink: #ff453a;
  --radius: 14px; --radius-lg: 20px;
  --shadow-sm: 0 12px 32px rgba(0,0,0,.42), 0 1px 0 rgba(255,255,255,.08) inset;
  --card-blur: blur(20px);
}

/* ==================== C · 可观测指挥大屏 Radar ==================== */
html[data-skin="radar"][data-mode="light"] {
  --bg: #f0f5fa;
  --bg-mesh: linear-gradient(rgba(2,132,199,.05) 1px, transparent 1px), linear-gradient(90deg, rgba(2,132,199,.05) 1px, transparent 1px), radial-gradient(900px 420px at 85% 0%, rgba(14,165,233,.12), transparent 60%);
  --surface: #ffffff; --surface-2: #f1f6fb; --surface-glass: rgba(255,255,255,.92);
  --ink: #0c1a2e; --ink-2: #334155; --muted: #536b88; --muted-2: #7c92b0;
  --line: rgba(2,132,199,.18); --line-strong: rgba(2,132,199,.34);
  --brand: #0284c7; --brand-ink: #ffffff; --brand-soft: rgba(2,132,199,.10);
  --green-bg: rgba(5,150,105,.12);  --green-ink: #059669;
  --amber-bg: rgba(217,119,6,.12);  --amber-ink: #d97706;
  --red-bg: rgba(225,29,72,.12);    --red-ink: #e11d48;
  --radius: 6px; --radius-lg: 8px;
  --shadow-sm: 0 2px 10px rgba(12,26,46,.05);
  --card-blur: none;
}
html[data-skin="radar"][data-mode="dark"] {
  --bg: #070b14;
  --bg-mesh: linear-gradient(rgba(56,189,248,.035) 1px, transparent 1px), linear-gradient(90deg, rgba(56,189,248,.035) 1px, transparent 1px), radial-gradient(900px 480px at 80% 0%, rgba(14,165,233,.16), transparent 60%);
  --surface: #0d1424; --surface-2: #121c30; --surface-glass: rgba(13,20,36,.88);
  --ink: #e2e8f0; --ink-2: #cbd5e1; --muted: #7c92b0; --muted-2: #536b88;
  --line: rgba(56,189,248,.18); --line-strong: rgba(56,189,248,.36);
  --brand: #38bdf8; --brand-ink: #04101d; --brand-soft: rgba(56,189,248,.14);
  --green-bg: rgba(34,211,238,.12); --green-ink: #22d3ee;
  --amber-bg: rgba(245,158,11,.14); --amber-ink: #f59e0b;
  --red-bg: rgba(251,113,133,.14);  --red-ink: #fb7185;
  --radius: 6px; --radius-lg: 8px;
  --shadow-sm: 0 0 0 1px rgba(56,189,248,.08), 0 12px 28px rgba(0,0,0,.45);
  --card-blur: none;
}

/* ==================== D · Stripe 现代清爽台 ==================== */
html[data-skin="stripe"][data-mode="light"] {
  --bg: #fafafa; --bg-mesh: radial-gradient(900px 360px at 50% 0%, rgba(79,70,229,.06), transparent 65%);
  --surface: #ffffff; --surface-2: #f4f4f5; --surface-glass: rgba(255,255,255,.92);
  --ink: #18181b; --ink-2: #3f3f46; --muted: #71717a; --muted-2: #a1a1aa;
  --line: #e4e4e7; --line-strong: #d4d4d8;
  --brand: #4f46e5; --brand-ink: #ffffff; --brand-soft: #eef2ff;
  --green-bg: #dcfce7; --green-ink: #15803d;
  --amber-bg: #fef3c7; --amber-ink: #b45309;
  --red-bg: #ffe4e6;   --red-ink: #be123c;
  --radius: 10px; --radius-lg: 14px;
  --shadow-sm: 0 1px 2px rgba(0,0,0,.04), 0 4px 14px rgba(0,0,0,.03);
  --card-blur: none;
}
html[data-skin="stripe"][data-mode="dark"] {
  --bg: #111113; --bg-mesh: radial-gradient(900px 360px at 50% 0%, rgba(129,140,248,.10), transparent 65%);
  --surface: #18181b; --surface-2: #222227; --surface-glass: rgba(24,24,27,.9);
  --ink: #f4f4f5; --ink-2: #d4d4d8; --muted: #a1a1aa; --muted-2: #71717a;
  --line: #27272a; --line-strong: #3f3f46;
  --brand: #818cf8; --brand-ink: #0f1021; --brand-soft: rgba(129,140,248,.16);
  --green-bg: rgba(74,222,128,.13); --green-ink: #4ade80;
  --amber-bg: rgba(251,191,36,.13); --amber-ink: #fbbf24;
  --red-bg: rgba(251,113,133,.13);  --red-ink: #fb7185;
  --radius: 10px; --radius-lg: 14px;
  --shadow-sm: 0 2px 10px rgba(0,0,0,.35);
  --card-blur: none;
}

/* ==================== E · SaltUI 极净分层（无脏阴影，纯明度分层） ==================== */
html[data-skin="salt"][data-mode="light"] {
  --bg: #f7f7f7; --bg-mesh: none;
  --surface: #ffffff; --surface-2: #f0f2f5; --surface-glass: rgba(247,247,247,.88);
  --ink: #1a1c1e; --ink-2: #3f444c; --muted: #6c727a; --muted-2: #9aa0a8;
  --line: rgba(0,0,0,.065); --line-strong: rgba(0,0,0,.12);
  --brand: #1478f0; --brand-ink: #ffffff; --brand-soft: rgba(20,120,240,.10);
  --green-bg: rgba(22,163,74,.10);  --green-ink: #16a34a;
  --amber-bg: rgba(217,119,6,.11);  --amber-ink: #d97706;
  --red-bg: rgba(220,38,38,.10);    --red-ink: #dc2626;
  --radius: 10px; --radius-lg: 14px;
  --shadow-sm: none;
  --card-blur: none;
}
html[data-skin="salt"][data-mode="dark"] {
  --bg: #0c0c0c; --bg-mesh: none;
  --surface: #1a1a1a; --surface-2: #242426; --surface-glass: rgba(12,12,12,.88);
  --ink: #f0f2f5; --ink-2: #cbd5e1; --muted: #8e949c; --muted-2: #636870;
  --line: rgba(255,255,255,.07); --line-strong: rgba(255,255,255,.14);
  --brand: #45a2ff; --brand-ink: #071320; --brand-soft: rgba(69,162,255,.15);
  --green-bg: rgba(74,222,128,.13); --green-ink: #4ade80;
  --amber-bg: rgba(251,191,36,.13); --amber-ink: #fbbf24;
  --red-bg: rgba(248,113,113,.14);  --red-ink: #f87171;
  --radius: 10px; --radius-lg: 14px;
  --shadow-sm: none;
  --card-blur: none;
}

/* 卡片与网格背景应用令牌（radar 自动铺 28px 工程网格） */
body { background-color: var(--bg); background-image: var(--bg-mesh); color: var(--ink); font-family: var(--font-sans); }
html[data-skin="radar"] body { background-size: 28px 28px, 28px 28px, 100% 100%; }
.card { background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius-lg); box-shadow: var(--shadow-sm); backdrop-filter: var(--card-blur); }
.num, .mono { font-variant-numeric: tabular-nums; }
.mono { font-family: var(--font-mono); }
```

### 2.3 给 AI 的 UI 风格与品牌设计直抄提示词（Prompt）

新建或重构 Web 控制台时，可直接附带以下提示词（或由 Agent 直接按此执行）：

```text
请严格遵循 shiran-web-standards 设计规范开发本 Web 控制台：
1. 风格架构：采用对标 music.shyapi.de5.net 的「data-skin（linear / bento / radar / stripe / salt）× data-mode（light / dark）」双维正交令牌体系，禁止只改几个色值的单调皮肤。5 套风格必须在背景纹理（mesh/网格）、圆角阶梯、投影与毛玻璃（--card-blur）上有真实结构差异，且设置页支持实时点击切换预览。
2. 日夜切换：未明确指定时默认接入 shiran-theme-toggle 第四版（v4.0）；页面过长会卡顿时接入优化的第五版（v5.0），严禁自行手搓粗糙切换按钮。
3. 控件统一：严禁使用浏览器原生 <select> 展开菜单，全站统一使用符合当前皮肤圆角与表面色的自定义美化选择框（.cselect）。
4. 品牌与通知：设置中心「外观与品牌」必须支持自定义更换品牌名称、副标题与 Logo（SVG/图片URL/强调色）；凡涉及状态监控、定时任务或告警的控制台，必须配备多渠道通知推送（含可编辑变量模板、实时预览与一键测试）。
```

---

## 3. 首屏防闪烁脚本与 `shiran-theme-toggle` 接入契约

### 3.1 `<head>` 首屏防白屏闪烁（必须在样式加载前执行）

```html
<script>
(() => {
  let skin = 'salt', mode = '';
  try {
    skin = localStorage.getItem('app_skin_v1') || 'salt';
    mode = localStorage.getItem('app_mode_v1') || '';
  } catch {}
  if (mode !== 'light' && mode !== 'dark') {
    mode = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  document.documentElement.dataset.skin = skin;
  document.documentElement.dataset.mode = mode;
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
