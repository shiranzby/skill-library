---
name: shiran-web-standards
description: >-
  Universal full-stack engineering, design token, UI/UX interaction, Cloudflare
  Workers/Pages/D1/KV/R2 architecture, security/settings, maintainability,
  README, and GitHub Pages demo standards synthesized across 40+ production
  Cloudflare web apps and repositories. Use when designing, building, auditing,
  or polishing any modern web console, SaaS tool, dashboard, or static demo.
---

# Shiran Web 全栈设计、令牌与工程规范

本 Skill 综合审查了线上 40+ Cloudflare Workers/Pages 生产站点（涵盖 `bilisum.cc.cd`、`musictag.cc.cd`、`shytts.cc.cd`、`shyrun.cc.cd`、`cron.shyapi.de5.net`、`shynav.cc.cd`、`shydoc.cc.cd`、`shymail.cc.cd`、`shw.us.ci`、`1.shydev.cc.cd` 等）及多个本地工程仓库（含 `shiran-theme-toggle`）的共性实践，提炼出一套**面向通用 Web 应用（控制台、工具台、监控大屏、内容工作台、SaaS 工具）**的跨项目工程与审美标准。

> **定位原则**：本规范强调**普遍性、可维护性与低资源占用**。已有项目若存在明确的既有视觉/技术约束，优先兼容宿主契约；新建或重构项目默认遵循本套标准。

---

## 1. 按需加载参考文档（Progressive Disclosure）

不要一次性臆测实现细节，根据当前任务阶段按需阅读 `references/` 下的对应规范与代码演示：

| 任务场景 | 参考文档 | 核心内容 |
| --- | --- | --- |
| 主题配色、CSS 变量、字体、层级、日夜切换 | [references/design-tokens.md](references/design-tokens.md) | 三层语义令牌、5 套精选皮肤、`z-index` 阶梯、等宽数字、`shiran-theme-toggle` 接入契约 |
| 侧边栏、下拉框、弹窗、动效、拖拽、响应式、图表 | [references/components-and-interactions.md](references/components-and-interactions.md) | Logo 点击折叠侧边栏、弹簧滑块、自定义下拉框、弹窗四大铁律、多视图等高网格、3D-XYZ 交互图 |
| 后端架构、存储选型、低 KV 占用、并发与定时 | [references/cloudflare-architecture.md](references/cloudflare-architecture.md) | Workers/Pages/D1/KV/R2 选型矩阵、不可变历史落库 D1、KV→D1 迁移、防竞态请求、诊断端点 |
| 登录鉴权、设置中心、推送模板、数据导入导出 | [references/auth-settings-and-export.md](references/auth-settings-and-export.md) | 加盐哈希与会话版本全端注销、设置中心通用分栏、多渠道通知与变量预览、脱敏 JSON/CSV 导出 |
| 代码维护、测试门禁、开源 README、Pages 演示 | [references/delivery-readme-and-pages.md](references/delivery-readme-and-pages.md) | 工程目录分层、`new Function()` + DOM ID 0 缺失单测、README 双栏截图骨架、零额度 Pages 演示 |

---

## 2. 六大通用工程红线（所有项目默认生效）

### 2.1 低占用、尽量不用 KV 与最低限度读写红线（维护与成本视角）
- **核心准则**：在保证可用的基础上做到**最低限度的读写消耗与最高性能**——**尽量不用 KV**、**能合并就合并**、**能用内存/边缘缓存就缓存**、**不做无意义的反复读写**。
- **尽量不用 KV**：Cloudflare 免费版 KV 仅 1,000 写/日，极易爆额；**结构化数据、配置与会话默认统一落 D1 或 DO SQLite**（仅纯只读低频边缘缓存才考虑 KV），大对象走 R2。
- **能合并合并、严禁大批量扫描**：Cron/心跳/鉴权路径中禁止 `NOT IN (SELECT ...)`、无索引 `WHERE`/`ORDER BY`、`LIKE '%x%'`、`COUNT(*)` 全表计数及循环内 N+1 查询；多条写入合并为 `batch()`，批量读取一次拉回并在内存组装 `Map`；日志裁剪必须「低频批量 + 主键范围删除」。
- **上线前读写预算核算**：按 `实体数 × 日触发次数 × 单次(读行/写行)` 核算，必须严格 `< 免费额度 20%`（D1/DO 免费版：500 万读/日、10 万写/日）；高频采集按自然日聚合或仅异常/变更落明细。
- **DO 内存热缓冲 + 定时合并刷盘（Write-Behind）**：Durable Object 自带免费单实例内存，高频成功心跳、统计累加、临时队列/租约、常规滚动日志均优先写 DO 内存（0 行读写），按 **5–15 分钟**批量合并刷入 SQLite；仅凭证/配置变更、异常告警、状态跳变立即落盘，可将单项目 DO 写入压低 **95%+**，让单个免费账号轻松容纳数十个生产项目。
- 不可变历史记录与已确认空周期（`is_empty = 1`）落库后永久直读，热配置与会话优先在内存或 `caches.default`（Edge Cache API）缓存，避免无意义反复查库或高频拉取上游。

### 2.2 统一视觉令牌、日夜主题切换与禁止原生选择框（设计视角）
- **多样化结构级风格（对标 `music.shyapi.de5.net`，严禁敷衍配色皮肤）**：所有需要多风格或高质感界面的项目，采用 **`data-skin`（`linear` / `bento` / `radar` / `stripe` / `salt` 5 套结构级风格）× `data-mode`（`light` / `dark`）** 双维正交令牌体系（在背景纹理/网格、毛玻璃模糊、圆角、投影与对比度上有真实结构差异），并附 AI 提示词模板（见 [design-tokens.md](references/design-tokens.md)）；**严禁**使用仅换主色调的敷衍皮肤（如「清雅云白 / 深邃极夜 / 碧海青岚 / 暖砂琥珀 / 翡翠森语」）。
- **单一令牌源**：颜色、背景层、边框、阴影、圆角、缓动曲线全部通过 `:root` / `html[data-skin][data-mode]` CSS 变量定义，禁止在组件内硬编码孤立色值。
- **日夜主题切换（强制复用自有仓库，严禁自造粗糙按钮）**：
  - 仓库位置：`F:\WorkSpace\Myproject\06-监控与效率应用\日夜主题切换\shiran-theme-toggle`（GitHub：`shiranzby/Day-night-toggle-button`）。
  - **未明确指定版本时，默认优先使用第四版（`v4.0/index.html`）**：因为 v4.0 的太阳/月亮/云朵胶囊与全屏揭示动画观感最佳，严禁自行随便做一个粗糙的日夜切换控件替代。
  - **页面过长会卡顿时，切换为第五版（`v5.0/`）**：当页面文档过长、DOM 节点繁多导致 v4.0 切换掉帧卡顿时，改用性能优化的第五版（`components/` + `adapters/flow-wave.js`，按 `AI-INTEGRATION.md` 接入并配 `pageSize: 'long'` 与 `data-theme-static`）。
- **严禁使用浏览器原生选择框**：全站所有下拉/选择框不可直接裸露使用原生 `<select>` 菜单，必须统一封装为符合当前设计风格与主题令牌的自定义选择框（`.cselect`，见 [components-and-interactions.md](references/components-and-interactions.md)），完整继承圆角、表面色、边框、品牌高亮与过渡动画。
- **唯一主题状态源**：全站统一使用 `document.documentElement.dataset.theme`（或宿主既有单一 store），首屏 `<head>` 内联脚本提前写入，杜绝首屏白屏闪烁。

### 2.3 流畅过渡与交互铁律（实用体验视角）
- **侧边栏简洁折叠**：点击左上角品牌 Logo 区域直接展开/收起侧边栏（窄轨图标模式），不堆砌多余的 `<` 按钮。
- **弹簧滑块动效**：侧边栏导航（`nav-slider`）、分段开关（`seg-switch`）与卡片内部标签栏统一采用弹簧曲线 `cubic-bezier(.34,1.38,.64,1)`，面板内容带左右方向过渡。
- **弹窗四大铁律**：
  1. 仅当 `pointerdown` 与 `click/pointerup` 均落在遮罩层空白处才关闭（拖动选字越出弹窗卡片绝不误关）；
  2. 任意弹窗支持 `ESC` 关闭；
  3. 进出遵循「从哪来回哪去」对称过渡动画；
  4. 长内容/移动端在弹窗内部平滑滚动并隐藏原生滚动条。
- **防竞态刷新**：切换筛选条件、下拉框或标签触发异步请求时，必须使用递增序号（`reqSeq`）丢弃过期响应，确保界面即时准确。

### 2.4 全比例自适应与移动端一等公民（响应式视角）
- 内容区取消死板 `max-width` 截断，在 50% 缩放、2K/4K 超宽屏及 390px 手机端均自适应网格列数。
- 卡片同排严格等高，内部内容区 `flex: 1` 撑满，消除无意义留白。
- 桌面端顶栏搜索框自适应铺满、实时输入过滤（不加冗余确认按钮）；移动端顶栏精简保留品牌 Logo 抽屉触发器 + 实时搜索 + 短文案操作按钮。

### 2.5 设置中心、品牌自定义、通知设计、安全鉴权与数据主权（实用与安全视角）
- 导航简洁命名为「**设置**」，按职责清晰分栏（显示与偏好、外观与品牌、账户与鉴权、通知与告警、数据备份）。
- **品牌名字与 Logo 必须可更换（必选）**：设置中心「外观与品牌」必须支持实时修改并持久化**站点品牌名称、副标题/Slogan、Logo（支持图片 URL / 自定义 SVG / 预设图标与强调色）**，同步更新侧边栏、登录页、页面 `<title>` 与 Favicon。
- **必要的项目都要做通知设计（必选）**：凡涉及定时监控、状态变更、异常告警、任务完成的 Web 控制台，必须配备完整通知模块（触发时机勾选 + 多渠道推送 + 可编辑变量模板 + 实时预览 + 一键测试）。
- 管理类应用默认配备完整鉴权：加盐哈希密码、HttpOnly + Secure + SameSite Cookie、支持修改账密/会话天数与 `sessionVersion` 一键注销全端会话。
- 内置隐私脱敏开关与一键导出（脱敏配置 JSON + 业务汇总 CSV），且绝不在代码、日志或聊天中泄露明文密钥。

### 2.6 工程验证门禁与开源交付（维护与发布视角）
- 每次改动交付前必须依次通过：**类型检查 (`typecheck`) → 构建 (`build`) → 单元测试 (`test`) → 内联脚本语法检查 (`new Function`) → DOM ID 引用 0 缺失校验 → 线上真实接口与存储验证**。
- 开源仓库 README 统一包含：居中品牌头、Badges、GitHub Pages 在线演示入口、HTML `<table>` 双栏浅/深色高清截图、核心特性、一键部署与免费额度说明；GitHub Pages 演示页纯前端本地 Mock 运行，零 API 额度消耗。

---

## 3. 新项目启动快速检查表

1. **定存储与算额度**：默认首选 **D1 / DO SQLite**（尽量不用 KV，除非纯只读低频静态缓存）；媒体/大对象走 R2；**上线前必须核对高频 SQL 索引与每日读写行预算（< 免费额度 20%）**。
2. **定令牌**：复制 [design-tokens.md](references/design-tokens.md) 的三层变量骨架与多套皮肤，配好首屏防闪烁脚本。
3. **定框架壳**：搭好「Logo 点击折叠侧边栏 + 自适应顶栏 + 多视图网格 + 自定义下拉框 + 四大铁律弹窗」（见 [components-and-interactions.md](references/components-and-interactions.md)）。
4. **定设置与鉴权**：接入 PBKDF2/SHA-256 鉴权、品牌自定义、隐私脱敏与 JSON/CSV 导出（见 [auth-settings-and-export.md](references/auth-settings-and-export.md)）。
5. **定门禁与演示**：写入自动化 DOM ID & 语法校验单测，补齐 README 双栏截图与纯前端 Mock 演示页（见 [delivery-readme-and-pages.md](references/delivery-readme-and-pages.md)）。
