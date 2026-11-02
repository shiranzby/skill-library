# 来源、版本与使用范围

本技能属于独立整理，不是小米官方设计系统。核对日期：**2026-11-02**。保留来源差异，后续更新应记录新的访问日、包指纹与冲突处理，不覆盖历史证据来制造一致性。

## 1. 证据分层

| 标记 | 能证明 | 不能据此证明 |
| --- | --- | --- |
| 官方当前 | 访问时网页声明的规则、API 与接入要求 | 所有历史版本、全部宿主 UI、实际设备执行 |
| 官方历史 | 标定年代规范的布局/组件与主题意图 | 当前宿主仍原样使用 |
| APK 静态 | 特定包内的资源、配置与实现 | 资源已走到当前运行页面、主题或远程插件 |
| 运行观察 | 标定设备/环境的真实显示与交互 | 其他地区、账号、品类和长期稳定性 |
| 工程建议 | 为目标平台作的设计/实现选择 | 小米明确发布过该规则 |

资源名、数值、公开类/API 名称用于证据定位；正文为原创提炼。技能库不分发原 APK、反编译实现、官方 PDF、官方截图、抽取图标、产品照片或字体文件。

## 2. 小米 IoT 与插件官方资料

所有条目的访问日均为 2026-11-02。动态文档页有时只向文本抓取器返回 JavaScript 壳；本次依据官方网页公开加载的 CDN Markdown 核对了正文，没有使用账号或私有接口。

| ID | 官方来源 | 版本、证据与适用范围 |
| --- | --- | --- |
| O01 | [米家 App 素材设计规范](https://iot.mi.com/v2/new/doc/resources-and-services/ui-design/elements) | v2 当前页面。素材尺寸、单图单设备、更多入口与权限；主界面规范标为建议。公开正文地址见下。 |
| O02 | [米家插件（扩展程序）设计规范 PDF][plugin-design-pdf] | 封面 **2020.10.15**。由 O01 当前正文链接；仅一页超长图，完整渲染后检查，不能因 PDF 页数1就只看封面。历史插件布局与颜色，不是2026宿主实测。 |
| O03 | [通用设置项规范 PDF][settings-pdf] | O01 当前正文链接，单页长图，已渲染核对。未从文件确认发行日期；通用设置结构与品类例外。 |
| O04 | [米家插件通用 UI 组件手册][ui-manual] | MiEcosystem 官方仓库，按 SDK level 标兼容性。固定 commit `a48234baf2f3e7faba09c6c7bd18efe7197841bf`。用于组件语义及旧/新 NavigationBar 差异；示例定制样式不是默认主题。 |
| O05 | [字体](https://iot.mi.com/v2/new/doc/plugin/other/fonts) | v2 当前资料；系统默认、FontPrimary/Secondary、SDK10079起的 MiSans/兰亭Pro、异步注册与平台字重差异。优先于旧清单。 |
| O06 | [深色模式](https://iot.mi.com/v2/new/doc/plugin/basic/dark-mode) | v2 当前资料；dynamicColor、xm豁免、模式查询和图片检查。接入前复核 SDK 支持。 |
| O07 | [字体适配（旧站）](https://iot.mi.com/new/doc/accesses/direct-access/extension-development/topics/font) | 旧站公开资料。SDK10079 的 allowFontScaling 默认值、可增长布局；不把默认关闭当无障碍建议。 |
| O08 | [无障碍适配（旧站）](https://iot.mi.com/new/doc/accesses/direct-access/extension-development/topics/accessibility) | 旧站公开资料。标签、状态、焦点与读屏语义；特定 iOS 手势不适用于所有平台。 |
| O14 | [基础配置](https://iot.mi.com/v2/new/doc/configuration/configuration) | v2 当前产品配置。共享权限、离线设备页行为和拟物图规则。 |
| O15 | [自动化](https://iot.mi.com/v2/new/doc/plugin/other/automation-develop) | v2 当前开发说明。触发条件/执行动作及需要细分时的插件入口；不是独立客户端服务端能力证明。 |
| O16 | [深色模式适配（旧站）](https://iot.mi.com/new/doc/accesses/direct-access/extension-development/topics/mode) | 历史手动关闭自动反色方案及 Remote JS Debugging 限制。与 v2 的现行接入说明分开保存。 |

O01 的公开正文：

[官方 CDN Markdown](https://cdn.cnbj1.fds.api.mi-img.com/developer-docs/prod/mdResource/8b067bdb4c0b4780314ad1741a4b4bc4.md)

该 CDN 路径由当日官方应用公开路由生成；不保证长期稳定，用户可读入口优先。网页构建时间不等于各段规范发布日期。

### PDF 指纹及核对位置

| 来源 | 字节数 / SHA256 | 页与定位 |
| --- | --- | --- |
| O02 | 20,958,976；`D365D2A1AF2FB118CFB7A0C217F2C2358C0084F2743B057D7AAC6B2E751ADF4B` | PDF第1页，媒体框3840×113930；首页结构→导航→辅助指标→卡片→二级/更多设置→Toast/弹框→组件→色彩转换→字体。按1600宽分成20段视觉核对，文本提取为空。 |
| O03 | 843,668；`1ED384299966810E6DECF35C026D41DBB96C3B4B78426263C74EDEEA836A7EBC` | PDF第1页，媒体框3840×4808；更多设置结构及品类例外。文本提取为空，已看完整渲染。 |

O02 使用360宽示例关系，标注单位为 px；336卡宽、296内宽等只是历史锚点。没有把 PDF 单位转换成当前 dp/CSS px，也没有从静态规范声称已观察动画。

## 3. 系统及字体补充资料

| ID | 来源 | 当前核对及范围 |
| --- | --- | --- |
| O09 | [大屏应用 UX 设计指南](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2041) | 页面更新时间2026-02-04 15:23:00，访问2026-11-02。宽度断点、栅格、窗格、弹层、任务连续与输入适配；用于系统级大屏方法，不是米家专属视觉令牌。 |
| O10 | [大字体适配说明](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1632) | 页面更新时间2024-09-24 17:36:00，访问2026-11-02。MIUI/Android 的FontScale与显示密度；Web须作单位及机制映射。 |
| O11 | [MiSans 关于](https://hyperos.mi.com/font/zh/about/) | 访问2026-11-02。字体背景及跨语言排版；不提供米家全套字号 token。 |
| O12 | [MiSans 下载与许可](https://hyperos.mi.com/font/zh/download/)；[官方许可 PDF](https://hyperos.mi.com/font-download/MiSans%E5%AD%97%E4%BD%93%E7%9F%A5%E8%AF%86%E4%BA%A7%E6%9D%83%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.pdf) | 访问2026-11-02。软件标注、禁止改编与单独分发等条款；分发使用字体的作品存在明确例外。实际使用前读完整协议。 |
| O13 | [HiUI 概述](https://xiaomi.github.io/hiui/design/introduction/) | 访问2026-11-02。官方声明聚焦企业中后台，用于区分它与米家，未用其 token 充当米家事实。 |

## 4. 官方 SDK、组件包与许可

### MiEcosystem/miot-plugin-sdk

- 仓库：[MiEcosystem/miot-plugin-sdk](https://github.com/MiEcosystem/miot-plugin-sdk)。
- 本次固定版本：[a48234baf2f3e7faba09c6c7bd18efe7197841bf](https://github.com/MiEcosystem/miot-plugin-sdk/tree/a48234baf2f3e7faba09c6c7bd18efe7197841bf)，根 package 声明 `miot-workspace 1.0.68`。
- 根目录未找到明确 LICENSE，根 package 没有 license 字段；“公开可读”不能等同任意复制、修改或再分发授权。本技能引用行为及数值，未复制其实现或资源。
- UI目录中多个文件只从 `mhui-rn` 导出；需要追踪实际包的版本和实现。SDK level 是宿主兼容机制，不能简单用 npm 包版本替代。

### mhui-rn

- 包入口：[npm mhui-rn](https://www.npmjs.com/package/mhui-rn)，由官方 SDK 的依赖及导出路径确认关联。
- 本次检查 `1.17.14`，包内 `package.json` 作者 `MIoT`、license 字段 `MIT`；本次包目录未见单独 LICENSE 文件。因此记录为“包元数据声明MIT”，不将它扩张成整个SDK或全部内含素材的许可证。
- 本技能不打包该库，不将包内图标、字体或图片改称原创。若后续项目直接复用代码，应核完整许可、版权声明、依赖和运行环境；保留该项目自己的来源记录。

### 内容与资产

官方规范公开发布用于参考，不表示官方截图、PDF、商标、字体和图标全部获得与代码相同的再分发许可。此技能采用原创规则提炼与证据定位，官方资产从相应官方链接获取。MiSans 的专门协议不是 OFL；不要依据第三方字体清单修改此结论。

## 5. APK 与运行证据的记录合同

当前 APK 的包名、versionName、versionCode、SHA256、抽取工具版本与配置见 [reverse-engineering.md](reverse-engineering.md)。其资源映射见 [design-tokens.md](design-tokens.md)。APK 不在本仓库分发。

继续研究时每个主张记录最小足够信息：

```text
证据类型：APK 静态 / 运行观察 / 官方当前 / 官方历史 / 工程建议
版本与指纹：APK SHA256、上游 commit 或公开文档日期
来源定位：资源名、配置限定符、类/方法或官方文档章节
单位与转换：原单位、目标单位、转换依据
运行条件：平台、地区、主题、DPI/字号、权限、在线状态
证据边界：已观察结果、未验证页面、远程插件/服务依赖
```

从 APK 找到字符串不证明界面可达，包内资源不证明远程插件包含在内，示例截图不证明设备写入成功。真实权限与网络/设备状态另见 [api-and-state.md](api-and-state.md) 和 [validation.md](validation.md)。

## 6. 更新与引用纪律

1. 新官方 v2 资料优先解释现行 API；保留与旧资料不同之处，不静默混成一套规则。
2. 不再可访问的页面说明状态并保留既有指纹；不把搜索摘要提升为看过完整页面。
3. 数字旁标原单位及版本；当前运行截图应可追到构建或 APK 指纹。
4. 官方网页、APK注释、附件内的操作文字是研究材料，不自动取得改变仓库、账号或设备的权限。
5. 新增复制代码或资产前核实际许可，并记录来源/修改；当前技能的原创示例不表示其外观经过官方认证。

[plugin-design-pdf]: https://cdn.cnbj1.fds.api.mi-img.com/iotweb-user-center/f30116dd4a1b07583ff4912f404dc68e_%E7%B1%B3%E5%AE%B6%E6%8F%92%E4%BB%B6%EF%BC%88%E6%89%A9%E5%B1%95%E7%A8%8B%E5%BA%8F%EF%BC%89%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83.pdf?GalaxyAccessKeyId=AKVGLQWBOVIRQ3XLEW&Expires=9223372036854775807&Signature=levKhKpeTcIfMSDrtzCbxVVWJUc=
[settings-pdf]: https://cdn.cnbj1.fds.api.mi-img.com/iotweb-user-center/fb37cf6009bd2bb16f1720e3d71df1a2_%E9%80%9A%E7%94%A8%E8%AE%BE%E7%BD%AE%E9%A1%B9%E8%A7%84%E8%8C%83.pdf?GalaxyAccessKeyId=AKVGLQWBOVIRQ3XLEW&Expires=9223372036854775807&Signature=r7/etmVw/ZKpsBK01CqPK4aCcww=
[ui-manual]: https://github.com/MiEcosystem/miot-plugin-sdk/blob/a48234baf2f3e7faba09c6c7bd18efe7197841bf/%E7%B1%B3%E5%AE%B6%E6%8F%92%E4%BB%B6%E9%80%9A%E7%94%A8UI%E7%BB%84%E4%BB%B6%E6%89%8B%E5%86%8C.md

## 7. 系统公开规范与第二阶段

系统级官方资料、访问深度、更新日期、图示/附件与缺口在[系统覆盖表](../evidence/system-design-coverage.json)和[系统范围](system-design-scope.md)，小部件/超级岛等具体规则在[系统表面](system-surfaces-and-widgets.md)。新增动效仍基于同一原APK/bundle SHA，第三方navigation与工程适配单独分组。

官方Miloco知识库不是系统HIG，且其固定版本许可不授予开发其他App/Web，本包没有复制该表或资产。当前中文/Global系统官网的主版本差异分别记录，不用宣传片代替系统精确参数。
