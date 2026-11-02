# 系统表面、小部件与超级岛

核查日：2026-11-02。`official`表示相应官方文档规则，`legacy`表示历史MIUI材料，`adaptation`表示本技能的工程应用。原始页面更新时间、访问深度及SHA见[覆盖索引](../evidence/system-design-coverage.json)；总范围见[system-design-scope](system-design-scope.md)。

## 1. 页面、系统安全区与窗口

[大屏UX指南2041](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2041)（2026-02-04）、[体验标准2040](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2040)（2025-07-31）和[断点逻辑2164](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2164)（2026-02-06）支持按当前窗口宽度适配：小于600dp、600至不足840dp、840dp及以上。栅格、窗格、导航、输入及状态保持见[responsive-layout](responsive-layout.md)。

屏幕缺角、系统栏、导航手势区、软键盘和折痕分别影响可用区域。[屏幕圆角1631](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1631)给出的 `rounded_corner_radius_top/bottom` 通过 `getDimensionPixelSize` 返回像素，表示屏幕边界，不能拿来设每张卡片的圆角。系统手势不能被全屏自定义手势挡住。

[工作台模式2034](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2034)描述Pad窗口任意缩放和多窗口场景。`miui.window.CVW_ENABLED`、`miui.window.CVW_MODE`是Android应用的接入配置，具体宿主支持须核验；Web/Rust的设计借鉴是实际窗口响应和任务连续性，无需仿造Android清单项。

## 2. 桌面小部件的产品模型

直接来源：[Xiaomi HyperOS小部件设计规范1664](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1664)，更新2025-03-28。这里的widget是**Android桌面/负一屏小部件**，与米家应用内设备卡、桌面家控网格不是同一种容器。

| 项 | official规则 | adaptation时的用法 |
| --- | --- | --- |
| 内容 | 聚焦主要信息或可直达的服务；一次扫视形成明确层次 | 为设备露出少量状态与明确动作，保持真实身份和单位 |
| 跳转 | 避免所有点击仅到应用首页；可有多个明确落点 | 设备内容进该设备，动作按钮执行该动作，不能整卡点击再重复触发动作 |
| 尺寸 | 手机含折叠支持2×2/4×2/4×4；Pad另支持Pad4×2 | 按实际小部件资源实现；不将这些枚举当桌面应用跨度或固定dp |
| 输入 | 内部禁止水平/垂直滚动、文字输入 | 仅限该系统表面；应用设置页/详情仍可正常滚动和编辑 |
| 编辑 | 长按进入编辑；折叠内屏和Pad采用半屏预览、半屏设置 | 编辑预览反映草稿；取消不能悄悄保存或发设备命令 |
| 刷新 | 系统协调可见性、类别和资源状态；应用可按能力刷新 | 时间/日期用适合的系统控件；不假设每秒网络刷新或永久后台存活 |
| 状态 | 区分离线、无数据、未授权、未添加、未登录、加载 | 只实现业务相关状态；提供适合的恢复入口，不全用同一个空白卡 |
| 明暗/语言 | 深色模式、字体与多语言变化后仍可辨认和操作 | 长名称、单位、阿拉伯/RTL等按目标市场验证；不以统一缩字掩盖裁切 |

官方正文中桌面网格写有5×8与5×7的不一致；不得自行改成一个已确认值。需在目标系统实际布局、搜索框、虚拟键和无字模式下验收。

### 2.1 位图、预览裁剪与安全区

下面均是官方**指定分辨率下的px**。不是通用dp，不可直接当CSS圆角使用。预览图保持直角，由系统裁剪；交付的小部件内容资源需遵守另一列的圆角要求。

| 场景 | 系统对直角预览图的裁剪 | 交付资源圆角 | 主要内容安全区 |
| --- | --- | --- | --- |
| 普通手机1080p | 55px | 55px | ≥42px |
| 普通手机2k | 手机预览规则 | 73px | ≥55px |
| 折叠屏 | 50px | 1916×2160屏下42px | ≥38px |
| Pad | 36px | 30px | ≥27px |

官方1080×2340样例中的2×2=412×412px、4×2=918×412px、4×4=918×918px，以及Pad4×2=1152×552px是设计样例，不是所有设备的固定尺寸。尺寸会随设备和桌面布局改变。1664的尺寸、圆角、安全区图已对照正文核查，原图URL与SHA保留在机器索引；技能库不分发这些图片。

### 2.2 字体与颜色的适用层

1664推荐MiSans。其字阶图出现44dp最大建议、14dp常规主标题、11dp辅助最小建议，单位按原图记录，**不推广成系统统一type ramp**；正式Android文本应核对sp缩放与实际宿主能力。图中Display1的字重标识互相不一致，不能从这张图生成确定的全局字重令牌。

文字为主的小部件与数据为主的小部件有不同字重建议。正文提到主要信息Demibold、次要Medium及40%等，另有颜色图使用副文案60%；它们属于不同图例/角色，不能把全部次要文字扁平为一个alpha。

颜色图对照：浅色标题/正文为黑100%、副文案黑60%；深色标题/正文为白90%、副文案白60%。背景图含 `#FFFFFF`、`#F5F5F5`、`#1A1A1B` 示例及混色背景方案。没有取得完整模糊半径、饱和度、alpha合成与设备性能分级算法，不产生虚构的 `blur-system` 常量。应用内插件色板另见[design-tokens](design-tokens.md)。

### 2.3 小部件TalkBack与空态

每个独立操作或不同落点应有相应焦点；同一落点且仅展示信息的内容可合成一个可读焦点。高信息密度或带按钮时，按内容和动作拆分，避免把整张卡重复播报三遍。名称、当前值、单位、动作和禁用原因要能获得。

空态用业务相关说明和恢复动作。加载占位保留稳定外框与静态部分，避免每次刷新清空尺寸；未授权不能写成网络错误。官方允许的特殊字体图片化建议不替代可读文本语义。

补充技术入口：[技术规范1584](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1584)、[适配建议1585](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1585)、[审核规范1586](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1586)。本轮设计研究未完成全部API或真实小部件审核接入。

## 3. 超级岛：持续服务的系统表面

来源：[业务介绍2140](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2140)、[版本2141](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2141)、[展开态2142](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2142)、[摘要态2143](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2143)。它强调持续服务信息的及时外露和就近完成操作；不能把普通营销提示伪装成持续任务。

### 3.1 版本与模板选择

OS2焦点通知与OS3超级岛共享相关数据接口，但系统形态、可用模板和按钮能力不同。具体能力依系统版本，不据应用版本猜测。正式接入仍需读[开发指南2131](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2131)。

官方[通知模板库PDF](https://mag-admin.cnbj1.mi-fds.com/mag-admin/island/小米超级岛通知模板库.pdf)共118页，已定向核查设计部分、版本表与字符规则；不是118页API全部实机验证。完整页面位置显示：

| 模板组 | 版本关系 | 工程选择 |
| --- | --- | --- |
| 1–10 | OS2/OS3相同结构 | 需要共同外观时优先在兼容表内选 |
| 11–13 | 基本相同，OS3能力更多 | 按钮类型等分别降级，不能盲传新能力 |
| 14（14-1/14-2）–22 | OS3新增 | OS2另选受支持模板并下发对应数据 |

PDF中章节标题位于模板13表格之后；单纯文本抽取可能误将13划入OS3新增组。当前展开态采用受控模板，不支持开发者任意拼接全部元素。模板含文本、识别图形、头像/封面、按钮、进度与计时等角色；根据实际服务选择所需组合，不照搬全部模板进应用内页面。

明暗图片/文本和标签颜色需配对。素材要求因模板不同：摘要常见建议≥88×88px，展开图形可能≥96×96、176×176、224×224px等，均是**位图资源建议**，不是统一图标dp或点击面积。部分图形圆角建议短边1/4，例如48dp图使用12dp圆角，仅限该模板图片。

按钮组件1在OS3可包含1–3个普通或进度按钮；单个文字按钮不能与其他按钮混用。OS2只支持相应普通按钮降级。不要为未完成动作显示完成进度；操作语义必须和后台任务一致。

### 3.2 摘要态文字与压缩

大岛按摄像头左右A/B区组合；官方2143列出9种排列，小岛有图标、组合进度、图标文本等形态。小岛图标回退顺序是业务显式图标、大岛A区左侧图标、应用图标。等宽计时数字与固定容器宽数字是两种组件，不混同为任意字符串。

[岛字符数量规范PDF](https://mag-admin.cnbj1.mi-fds.com/mag-admin/island/岛字符数量规范说明.pdf)全3页已读图，说明实际容量随机型和多岛/单岛状态变化。摘要应尽量控制在4个中文等效字符内；这是通用建议，不是每一种组件的精确字符串上限。

空间不足时按系统规则依次：大字缩到小字大小、隐藏可选小字、尾部压黑裁切；没有跑马灯滚动。大字/数字保留业务核心，小字即使隐藏也不能令任务含义反转。未缩小时的保守示例支持2大1小或1大2小；缩小后A/B区各可容纳4个中文等效字符。定宽数字模板A/B区最多3个数字，小字区容量不同；测试需覆盖数字宽度、时间符号、中英和多岛并存。

### 3.3 生命周期与适配

`adaptation`：开始、更新、结束和失败使用同一任务身份；超时、用户停止和服务完成及时收束。摘要、展开和落地页指向同一真实进度，系统不支持时回退普通通知/应用入口。展开/收起动画不重启任务；锁屏隐私内容由目标平台能力和用户设置决定。本研究未向系统发送真实通知。

## 4. 字体缩放与暗色

[大字体1632](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1632)是含历史MIUI机制的适配说明，区分FontScale与显示密度：文本用sp响应字号，显示大小改变DPI并可能更换资源目录；两者需分别验证。文章中的旧专有UIMode/资源目录方案不能直接假定适用于每个当前ROM或桌面平台。

[暗色1595](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1595)（门户更新2024-09-24）和其[MIUI暗色PDF](https://f3.market.xiaomi.com/download/MiPass/075b45ef4c2f46f92f87149b1150138793a417029/附件1-小米深色模式配色标准设计文档2.pdf)是`legacy`。可采用的意图：提供跟随系统选项；同时设计明暗色；避免刺眼分割；字体大小/字重保持结构稳定；自有暗色页避免再次Force Dark。历史建议的纯黑主背景不覆盖当前所有系统/widget卡面；不把PDF中20sp简化门槛写成WCAG定义。

`adaptation`验证按[W3C文字对比度](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)与[非文字对比度](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)：正文通常≥4.5:1，合定义的大字≥3:1，识别控件/状态所需图形通常≥3:1；透明层先合成真实背景。Web的大字定义按18pt或14pt粗体等原始规则，不把Android sp直接当CSS pt。

## 5. 隐私控件与权限文案

| 来源 | 已核实能力 | 设计/实现边界 |
| --- | --- | --- |
| [通知监听2249](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2249)，2026-01-30 | 用户触发相关功能时说明目的、请求必要权限；拒绝不影响无关功能；不频繁打扰 | `BIND_NOTIFICATION_LISTENER_SERVICE`是读取其他应用通知，与发送自身通知权限不同；不能为普通推送索要通知监听 |
| [照片视频选择2221](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2221)，2026-01-12 | 用户在系统PhotoPicker选择特定媒体；返回受控只读URI | 该文所述增强适配范围包含HyperOS3基于Android16；不表示所有早期Android都没有PhotoPicker；不把返回URI当原始文件路径 |
| [安全粘贴2226](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2226)，2025-12-30 | 用户主动点击系统受控粘贴组件后返回数据；HyperOS3基于Android16及以上支持该接入 | 不支持时回退普通FrameLayout仍按权限处理；自己画相同按钮不自动获得安全能力 |

安全粘贴的设计示例（440dpi）写有图标默认28dp/最小20dp、文字默认14sp/最小11sp、内边距上下5dp/左右9dp、默认圆角5dp。它们只属于这个控件。API的 `setIconSize / setFontSize / setPadding / setBorderRadius` 等参数单位为px，必须按密度/字体缩放正确转换；不可将14sp的数字直接作为14px传入。图标、文字不可同时隐藏。

旧[权限用途1617](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1617)、[行为管理1616](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1616)、[剪切板1627](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1627)仍含MIUI11/12历史机制；列为追溯材料，不能代替最新平台权限API或商店政策。

## 6. 无障碍、触觉和声音

官方[联盟标准发布2031](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=2031)链接TalkBack设计与Android适配两份标准；公开入口能访问，但本轮正文未取得，匿名只读接口返回空数据，未视作完整阅读。系统大屏L1/L2/L3等级分别有适配要求，不能因单项通过就声称达到整套等级。

`adaptation`：给控件提供可读名称、角色、状态、值和单位；焦点顺序与视觉任务顺序一致；弹层能返回原焦点；独立动作可独立访问。字号/语言变化不裁核心内容；拖动、长按、悬停操作提供键盘/菜单替代。系统widget焦点合并规则按2.3节执行。

[MiHaptic1526](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1526)描述线性马达波形生成，区分Transient与Continuous，强度、锐度和时间参数按接口理解。HE示例时间是ms，组合PrimitiveEffect示例使用秒，参数范围也不同；不能共享一个未注明单位的duration。没有取得“每个按钮应该用哪个波形”的系统全局表，也未执行SDK/JAR。

[Audio接口1640](https://dev.mi.com/xiaomihyperos/documentation/detail?pId=1640)属于播放行为说明：遵守AudioFocus、静音和通话路由，不恢复音量强行解除用户静音。它不是系统声音资产或提示音设计表。触觉/音效是补充反馈，不能成为表达成功、失败或进度的唯一渠道。

## 7. 交付前的定向矩阵

- 小部件：目标桌面布局、1080p/2k、Pad/折叠、系统裁剪与内容安全区、明暗、TalkBack、大字和空/加载态。
- 超级岛：OS2/OS3分支、普通通知回退、单岛/多岛、所有模板必填字段、长中英文、计时/数字宽度、暗色资源和任务结束。
- 系统控件：能力探测、用户主动触发、拒绝/取消、旧版本回退、dp/sp到px转换、只读URI/回调生命周期。
- 应用窗口：旋转/折叠/分屏/缩放后草稿与任务保持、系统安全区、鼠标键盘和焦点。

这些是要执行的验收场景，本研究交付没有把它们标成已完成实机测试。APK静态、官方文档、工程适配与真实运行结果分别登记。
