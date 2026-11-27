# 工程维护、测试门禁、开源 README 与 GitHub Pages 演示规范

---

## 1. 推荐项目目录分层（维护视角）

无论项目大小，保持清晰边界，拒绝把所有逻辑揉成单个数千行不可测文件：

```text
project/
├── src/
│   ├── index.ts          # 路由入口、鉴权中间件、Cron 调度
│   ├── types.ts          # 全部领域模型、Env 绑定、API 契约类型
│   ├── lib/              # 存储层(D1/KV/R2)、加密鉴权、通知推送、通用工具
│   ├── services/         # 核心业务逻辑 / 上游适配器（与 HTTP 路由解耦）
│   └── ui/               # 页面 HTML/CSS 模板与客户端交互脚本（或独立前端包）
├── test/                 # Node 原生 node:test 单元测试（加密/解析/路由/DOM ID 校验）
├── scripts/              # 构建与校验脚本
├── docs/ 或 demo/        # GitHub Pages 纯前端本地模拟演示页
├── wrangler.jsonc        # Cloudflare 绑定配置（不含任何明文密钥）
└── README.md             # 开源文档与双栏截图展示
```

---

## 2. 自动化校验门禁（上线前必过）

每次前端或后端改动后，按顺序执行完整门禁，任何一步失败均不得部署：

```powershell
npm run typecheck; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
npm run build;     if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
npm test;          if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
```

### 必含单测：内联脚本语法 + DOM ID 引用 0 缺失检查

SSR 或模板拼接 HTML 时，最隐蔽的回归是「删了 HTML 节点却忘了删 JS 里的 `$('#xxx')` 监听」。在 `test/core.test.mjs` 中固化以下校验，每次 `npm test` 自动拦截：

```js
import test from 'node:test';
import assert from 'node:assert/strict';

test('Dashboard HTML inline script has valid syntax and 0 missing DOM IDs', async () => {
  const html = renderDashboardHtml({ appDomain: 'example.com' });
  const m = html.match(/<script>([\s\S]*?)<\/script>/);
  assert.ok(m, 'inline <script> block must exist');
  const script = m[1];

  // 1. 语法完整性检查（捕获模板字符串转义错误或语法错误）
  new Function(script);

  // 2. 提取 JS 引用的所有 #id（仅匹配带 # 前缀或 getElementById）
  const refs = new Set();
  for (const r of script.matchAll(/(?:\$|qs|querySelector)\(\s*['"]#([a-zA-Z0-9_-]+)['"]\s*\)/g)) refs.add(r[1]);
  for (const r of script.matchAll(/getElementById\(\s*['"]([a-zA-Z0-9_-]+)['"]\s*\)/g)) refs.add(r[1]);

  // 3. 收集静态 HTML 与动态模板中声明的所有 id="..."
  const defined = new Set();
  for (const d of html.matchAll(/\bid=["']([a-zA-Z0-9_-]+)["']/g)) defined.add(d[1]);
  for (const d of script.matchAll(/\bid=["']([a-zA-Z0-9_-]+)["']/g)) defined.add(d[1]);

  const missing = [...refs].filter(id => !defined.has(id));
  assert.deepEqual(missing, [], `Missing DOM IDs referenced by script: ${missing.join(', ')}`);
});
```

---

## 3. 开源仓库 README 标准骨架

参考 `bilibili-video-monitor-push`、`music-tag-cf`、`cloud-mail` 的成熟结构，开源项目 README 统一包含以下模块：

```markdown
<p align="center">
  <img src="images/logo.png" width="76" alt="Logo" />
</p>
<h1 align="center">项目名称 · Project Name</h1>
<p align="center">一句话清晰说明核心价值与技术栈（如基于 Cloudflare Workers + D1 + R2）。</p>
<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-green" />
  <img src="https://img.shields.io/badge/Deploy-Cloudflare%20Workers-orange" />
</p>

🔗 **在线交互演示（GitHub Pages）**：[https://<user>.github.io/<repo>/](https://<user>.github.io/<repo>/)
> 演示站内置完整模拟数据与交互流程（纯前端本地运行，不消耗任何真实 API 额度）。

---

## 界面预览

<table>
  <tr>
    <td align="center" width="50%">
      <b>核心工作台（浅色模式）</b><br/><br/>
      <img src="images/screenshots/main-light.png" width="100%" alt="浅色模式" />
    </td>
    <td align="center" width="50%">
      <b>核心工作台（深色模式）</b><br/><br/>
      <img src="images/screenshots/main-dark.png" width="100%" alt="深色模式" />
    </td>
  </tr>
</table>

## 核心特性
- 按模块分点列出，突出低占用、安全鉴权、多视图、响应式与自定义能力

## 一键部署（Cloudflare 免费额度友好）
- 列出 Wrangler / D1 / KV / R2 绑定命令与环境变量表（绝不写入真实密钥）

## 本地开发与验证
- `npm install` / `npm run dev` / `npm test`
```

---

## 4. GitHub Pages 零额度纯前端演示规范

为开源仓库提供 GitHub Pages 演示站时，遵循以下四条原则：
1. **100% 纯前端运行**：通过拦截前端 `api(path, opts)` 层切入本地 Mock Router，页面与生产版共用同一套 UI 组件与主题样式，零真实后端请求、零 API 额度消耗。
2. **数据丰满真实感**：内置多组覆盖不同状态（正常、警告、多分类、多月历史趋势）的高质量演示数据，开箱即看，无需用户手动配置。
3. **交互全可玩**：支持主题日夜切换、视图版本切换、筛选搜索、弹窗打开、模拟新增/保存（写入 `localStorage` 并提示「演示模式」）。
4. **安全隔离**：演示仓库与静态产物中**绝不包含**任何真实生产域名 Token、邮箱密码、Cookie 或账号敏感信息。
