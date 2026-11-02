---
name: hyperos
description: Design, implement, or review HyperOS informed interfaces, cards, components, spacing, radii, typography, light/dark styles, adaptation, and API wiring using versioned Mijia APK tokens, official Xiaomi guidelines, and call-chain evidence. Applies to mobile, Rust desktop, and web adaptations; distinguish native home cards, HyperOS plugin UI, and historical SDK styles. Do not treat it as a generic Xiaomi HiUI theme or authorization to access accounts or operate devices.
---

# HyperOS 设计与工程

把设备、状态和直接控制组织成清晰的家庭界面。保留用户选定的技术栈，用有来源的语义令牌和组件行为做实现。此技能是独立研究与原创归纳，不代表小米官方发布的设计系统。

## 先确定哪一层

| 要做什么 | 先读 |
| --- | --- |
| 理解整体风格、页面层级、品类面板 | [设计语言](references/design-language.md)、[官方规范](references/official-guidelines.md) |
| 取颜色、圆角、字号、间距、Rust/CSS变量 | [设计令牌](references/design-tokens.md)、[令牌JSON](tokens/mijia-hyperos.tokens.json) |
| 首页原生卡片、产品图、卡内直调 | [原生首页证据](references/native-home-cards.md)、[组件](references/components.md) |
| 插件导航、开关、滑块、弹窗、禁用状态 | [组件](references/components.md) |
| MIoT属性、RPC、事件、异步状态与多语言 | [API与状态](references/api-and-state.md) |
| Rust桌面/Web、窗口化、自定义网格与媒体 | [跨端适配](references/platform-adaptation.md) |
| 重新逆向一个APK或确认某数值 | [逆向流程](references/reverse-engineering.md)、[来源](references/sources.md) |
| 交付与验收 | [验证](references/validation.md)、[当前核验记录](references/research-verification.md) |

## 证据约定

- `apk-static`：APK **11.8.707 / 110817071** 的资源或代码。存在不等于当前页面正在使用；调用链、资源和运行画面是不同证据。
- `official-current`：2026-11-02 可访问官方网页；页面仍可能引用旧规范。
- `official-legacy`：2020-10-15插件PDF、固定旧SDK等历史资料。
- `runtime`：指定构建在目标宿主中的实际画面或交互。本包没有运行原米家APK。
- `adaptation`：独立产品的工程建议。不要将它写成小米强制规则。

当前原生首页、HyperOS插件、遗留青色SDK是三套可共存的层级。先选对应来源，再用令牌；不要把旧 `#32BAC0`、新 `accentBlueFill` 和首页卡片材料拼成一个“全局品牌色”。

## 实施约束

1. 记录目标平台、窗口、输入方式、主题、字体缩放和具体页面。保留既有产品状态、设备身份、权限与存储边界。
2. 颜色用语义名；保留normal/pressed/disabled及light/dark。**原生ARGB与RN RGBA的alpha位置相反**。源码里的`xm`是米家宿主协议，不能传进CSS。
3. 数字先核单位。Android `dp/sp`、RN逻辑单位、`adjustSize`设计值、PDF示意px不能直接混用。JSON为事实来源，CSS/Rust尺寸是目标平台适配起点。
4. 直接控制与打开详情分开；滑块拖动预览、提交、确认、失败及取消各有状态。卡片变大、拖动布局、切换主题不能下发设备命令。
5. 从实际规格生成范围、步长、枚举、单位和权限。SDK的默认0–100不是所有设备协议；可读、可写和支持通知分别判断。
6. 根据任务做定向验证，再在阶段合流做回归。截图、交互、API夹具、持久化和真实设备分别给证据。不要把此包的令牌提取当作产品已经验收。

## 已提供的开发资产

- `tokens/`：完整159项有名称的HyperOS令牌；JSON、CSS和不依赖UI库的Rust模块，以及可切换明暗的原创浏览器预览。
- `evidence/`：压缩的全量资源事实表、结构属性、SDK样式候选、模块/API调用索引；按需解压，勿一次加载全部到上下文。
- `scripts/`：静态APK/AST抽取与令牌导出工具。用本地APK复核，不执行APK或还原bundle。

不把APK、反编译整份源码、官方PDF/图片、字体或私人凭据作为可分发技能资产。复用代码和产品素材前逐项核许可；仅有包名或公开URL不等于再分发授权。
