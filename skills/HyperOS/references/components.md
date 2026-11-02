# 组件、状态与控制事件

## 阅读范围与证据

主要依据用户提供的 **米家 Android 11.8.707 APK，内置插件 API level 10118**。研究对象是 `assets/plugin_rn_sdk/sdk.bundle` 中的 HyperOS 组件实现；组件在包内存在，不能单独证明当前主页或全部设备插件实际采用它。以下数值是静态实现中的 React Native 逻辑单位，非实机截图测量。

原始 bundle：13,071,946 字节，SHA256 `2e210a8c0bb35039be8f01192d45b1059455fd3c352ffacf8e02a278714c6c72`。下列行号均指此原始 LF 文件。SDK 元数据两处版本字符串分别为 `1.1.18` 与 `1.11.8`，API level 均10118，保留差异。

数值索引参见 [bundle提取证据](../evidence/bundle-design-values.json.gz)；色彩、字体、圆角和间距的完整数据位于技能 `tokens/`。本文件解释组件如何选择和组合这些值。标注“工程建议”的内容是跨平台实现与验收建议。

模块路径下文缩写：`H/` = `node_modules/mhui-rn/dist/hyperOS/`；其他路径写全。没有复制完整上游实现或二进制资源。

## 1. 先选正确的组件层

| 需求 | 包内对应模式 | 选择要点 |
| --- | --- | --- |
| 一组相关设备设置 | CardContainer + ListItem / ListItemWithWidget | 卡片负责表面、裁切和分组，行负责内容与操作 |
| 分组标题、脚注、可切换标题 | ListCard | 标题、主体、脚注是三层；脚注不伪装成另一张卡 |
| 小图标或模式的等宽宫格 | SmallGridContainer | 与首页设备大卡的布局不同，不套用同一列数 |
| 一列/两列卡片与间隔 | ContainerWithGap | 先定义列与间隔，再放子组件 |
| 连续数值 | Slider | 显示和提交回调分离，属性范围来自实际规格 |
| 二值状态 | Switch | 使用 checked/onChange；业务层确认设备状态 |
| 行内短操作 | Button | 三种紧凑尺寸，文案需短 |
| 页底或弹窗确认 | BlockButton / ButtonGroup | 更宽、更高，支持两行文案 |
| 必须作出选择 | CommonDialog / MessageDialog | 明确按钮语义、取消和遮罩行为 |
| 持续提醒与恢复入口 | NoticeBar | 用状态、文字和行动入口解释问题 |
| 正在等待 | LoadingToast / Spin | 等待指示不是设备成功反馈 |

**工程建议**：按用户任务决定页面类型。不要只画一墙大小相同的圆角卡片；也不要为了桌面密度抹掉米家依靠分组表面表达的层级。

## 2. 新导航 NavigationBar

来源：`H/components/navigationBar/NavigationBar.js`，336029–336470行。

### 结构与参数

- `titleSize` 默认 `normal`；`left` 默认一个 `{key: BACK}` 配置对象，`right`也是单配置对象。不要传旧SDK的左右数组。
- `backgroundColor='transparent'`、`colorStrategy='auto'`；`forceDark`使文字用staticWhite。颜色模式来自ConfigContext。
- 普通导航行高 **56**，图标容器 **40×40**，普通标题 `fontSystem20Medium`（20/27）；大标题 `fontSystem32Regular`（32/42）。
- 普通标题最多1行，大标题最多3行，原实现均 `allowFontScaling=false`。
- 普通行左20、右0、竖向8；标题左右margin12。大标题左30、右20、上4、下10；右侧无图标时占位宽60。
- 顶部安全区另加：平板8，iOS宿主safeAreaInsets.top，Android状态栏当前高度。不能把安全区算进固定56。
- `titleSize='large'`仅非tablet生效。`collapseTitle`分支回到56高，由`titleVisible/titleOpacity`控制折叠标题。

**不要直接使用112作大标题总高**：源码虽定义 `NAV_HEIGHT_LARGE=112`，实际大标题提前返回的布局分支没有用该值固定高度；需按文本行数和布局计算，并以截图验证。

### 行为

图标没有回调也会禁用；显式disable时使用contentDisabledPrimary。图标标签优先使用配置，其次本地化词条；返回等方向图标按RTL镜像。`showBrandLogo`仅普通标题启用，且依赖宿主品牌资料；第三方应用不因此获得官方品牌身份。

**工程建议**：Windows以窗口标题栏/内容导航分工替换手机状态栏；保留返回、标题层级与低频更多菜单。不要人为添加假状态栏。为Web/Windows补可见焦点与快捷键，长标题/200%文字缩放重新排版。

## 3. 卡片、列表与嵌套

### CardContainer

来源：`H/IotComponents/cardContainer/CardContainer.js`，332664–332726行。

| 项目 | 包内值 |
| --- | --- |
| 容器圆角 | radiusToken.cardLarge = 20 |
| 容器表面 | surfaceCardTranslucent，浅色白，深色为带透明度的白 |
| 裁切 | overflow hidden |
| 可选组标题 | 卡片外上方，fontSystem14Regular = 14/19，accentOsFill |
| 标题间距 | 上16、下8、左20、右16 |
| 标题换行 | 最多3行，allowFontScaling=false |

`viewStyle`在样式数组中先于固定容器样式与背景，因此同名圆角、背景会被后项覆盖。不能假定传入style就能改变所有视觉属性。

### ListCard

来源：`H/components/listCard/ListCard.js`，324284–324488行。

结构为 **标题 → 一个CardContainer主体 → 可选脚注**。标题small/medium/large分别用14Regular、16Medium、20Regular；small颜色accentOsContent，较大标题contentSecondaryNormal。可点击标题存在按压文字色。脚注为13Regular/contentTertiaryNormal，上8、下12、左右20。标题和脚注关闭字体缩放。

### ContainerWithGap

来源：`H/IotComponents/containerWithGap/ContainerWithGap.js`，333521–333662行。

默认horizontal=false、gap=0、outerMargin=0、useChildGap=false、span=1；span限制1..2。横向时按span把子项切成等宽行，行/列间隔均来自gap。`useChildGap=true`直接使用children，不再插入容器间隔。outerMargin在横向模式作用于marginVertical，纵向模式作用于marginHorizontal；不要按参数名字猜方向。

**工程建议**：一层分组表面内用行、留白和分隔表达子层级；仅在子对象具有独立身份、状态或行动时添加第二层表面。内置组件允许组合，不能凭组件名制定“禁止嵌套”的官方规则。需检查：圆角裁切、脚注是否越界、分隔线是否双重叠加、父卡片点击是否吞掉内部开关/滑块。

## 4. SmallGridContainer

来源：`H/IotComponents/smallGridContainer/smallGridContainer.js`，325682–325781行。

- 默认maxColumns=5；该上限被约束到2..5，实际列数=min(子项数量,上限)，所以单子项可只占一列。
- 横padding8、竖padding16；flex row+wrap，行距16，列按百分比均分，子项不伸缩。
- 父disabled或子项disabled均传到子项；父disabled时pointerEvents=none。
- 初次布局或宽度变化超过10逻辑单位时更新布局key以重排。

**工程建议**：它适用于小模式/入口宫格；不要把最多5列推广成首页设备卡规范。桌面列数由内容最小宽度、视窗和操作目标决定；用键盘方向键或正常Tab顺序访问每项，隐藏项不留下可聚焦空位。

## 5. Slider 与 SliderWithToggle

来源：公开包装 `H/IotComponents/slider/index.js`，334465–334495行；内部 `Slider.js`，334496–335055行；`SliderWithToggle.js`，335056–335113行。

### 形态与默认值

| 参数/几何 | 包内值 |
| --- | --- |
| color / min / max / value / step | blue / 0 / 100 / 0 / 1 |
| disabled / active / isPercent | false / true / false |
| mark / pattern / discrete / showLabel | [] / false / false / false |
| 轨道默认高度 | 28 |
| 轨道内边距基准 | 4 |
| 圆点默认尺寸 | height−8 = 20 |
| 交互扩张 | 圆点+4至24，轨道+4至32 |
| 对外Slider包装 | padding14 |
| 标签 | fontSystem10Medium，最多2行；标签距轨4 |

底轨fillTertiary，有效轨用所选accent Fill；disabled用accent Low；active=false灰化。disabled或inactive的圆点使用staticWhite70。带标签时通过测量增加标签区高度，不能按固定总高截断。

### 连续、步进与刻度

外部value按min/max/step吸附、夹取并保留两位小数。拖动期间不会被外部value强行覆盖。自定义marks须含两端，去重排序后2..6项，相邻至少范围20%；合法marks有范围8%的吸附阈值。discrete的自动刻度另有分支，不等于任意数量档位都可显示。

### 回调边界

- move更新约16ms节流；`onChange`拖动发出约50ms节流，值变化才触发。
- 正常release最终吸附后**同时触发onChange与onAfterChange**。
- 手势terminate恢复内部状态与动画，**不触发onAfterChange**。
- 动效是该组件spring tension200/friction15，非全局motion token。

`SliderWithToggle`分开接收sliderProps/buttonProps；容器padding14，spacing默认8，按钮自身另有marginLeft8/Top2。按钮禁用还结合sliderProps.active===false，最终间距不能只读spacing一个参数。

**工程建议**：onChange用于本地预览、onAfterChange用于提交，避免两个回调重复写设备。数值范围、步长、单位和可写权限从真实MIoT规格取得；断网、拒绝或回读不匹配应恢复/标注。当前内部Slider没有显式键盘或读屏increment路径，跨平台实现需补原生range/Slider语义、方向键、Home/End及数值朗读。滚轮在页面上应保持可预期的滚动行为，不能无意改变设备值。

## 6. 新 Switch

来源：`H/components/switch/Switch.js`，321228–321378行。

- props是 **checked/onChange**，默认checked=false、disabled=false、colorType='green'。
- 外框50×28、圆角14；圆点20、外margin4、平移22；RTL平移−22。
- 开启色使用accent Fill，禁用开启使用Low；关闭正常底色fillPrimary，禁用关闭fillQuaternary。圆点为fillSwitchNormal/fillSwitchDisabled。
- 回调发出`!checked`；组件不自行保存新的checked，调用方更新props。动画随checked变化，spring bounciness9/speed9，使用native driver。
- 默认读屏role=switch，暴露checked/disabled；disabled既更换颜色，也阻断onChange。按压透明度0.8。

**工程建议**：把“用户期望值”和“设备已确认值”分开。点击可立即显示pending，但只有实际回读符合目标才报成功。门锁、加热等风险操作按产品能力决定是否用确认，不能因它看起来是Switch就免除业务约束。视觉28高不等于触控目标合格；迁移时可扩展不重叠的命中区。

## 7. Button、BlockButton 与按压态

### 紧凑 Button

来源：`H/components/button/Button.js`，332955–333221行。

| size | 高 | 最小/最大宽 | 字体 |
| --- | --- | --- | --- |
| large（默认） | 36 | 76 / 138 | 14Medium |
| medium | 28 | 60 / 122 | 13Regular |
| small | 24 | 60 / 122 | 12Regular |

均用rounded圆角，单行、不随系统字体缩放。type默认default；primary用反色文字/强调Fill，primarySubtle用强调Content/Subtle，warning用红Content/Subtle，ghost用fillInverse，default用fillSecondary。禁用按角色切到contentDisabled或accentLow，不是全体统一透明度。

### BlockButton / ButtonGroup

来源：`H/components/blockButton/BlockButton.js`，325913–326041行；`buttonGroup/ButtonGroup.js`，325796–325912行。

BlockButton高50，radiusToken.buttonSmall=16，字体17Medium，最多2行，左右padding20。最大宽随窗口≤380取296，其他取336。type为normal/primary/warning，默认normal、colorType green。ButtonGroup横排最多2个，竖排最多3个，间距12；横排通常次操作在先，主操作在后；竖排主操作在先。

### TouchableView

来源：`H/components/touchableView/TouchableView.js`，321113–321206行。

pressed使用otherButtonPressed或otherListPressed叠加，松开清除；两个token在本样本恰好相等，仍保留不同语义。delayLongPress/delayPressIn/delayPressOut默认各100ms，这是组件实现值，不能当所有平台的交互要求。

**工程建议**：小按钮适合紧凑行内操作；主要确认可采用BlockButton模式。鼠标hover、键盘focus与pressed分开设计；不要把包内24/28/36高直接宣称满足触控要求。用原生button控件暴露disabled，扩大触达区且保留当前内容密度。

## 8. 弹窗与反馈

### BaseDialog / CommonDialog

来源：`H/components/dialog/BaseDialog.js`，327887–328138行；`useDialogAnimation.js`，328139–328482行。

- 默认cancelable/canDismiss/showTitle/showButton/accessible/hasShade为true，colorDepth=base。
- `cancelable`控制系统返回/dismiss；`canDismiss`单独控制遮罩点击。两个参数不等价。
- 标题18Medium、居中、最多3行且不缩放；标题容器下距16。圆角dialog=32、竖padding24，页脚左右24、顶部12。
- 手机宽度扣两侧8或12后再封顶370；竖屏maxHeight为屏高70%。横屏/平板采用370宽等分支，含安全区与键盘处理，不能统一写成全屏底部抽屉。
- buttons允许1..3个，1/2横排，3个竖排。自定义btn.callback覆盖默认dismiss；**回调存在时不会自动附带关闭**，产品需明确何时隐藏。
- 手机通常自下进入，平板缩放+渐隐；进入/退出和键盘分支具有不同动画参数。原实现未提供一套可概括全部场景的统一时长。

**工程建议**：Web/Windows补focus trap、Esc、关闭后焦点恢复；长内容滚动而按钮保持可达。提交失败留在弹窗并保留输入；“取消”关闭后草稿处理需明确，不能靠视觉截图判定保存语义。

### LoadingToast

来源：`H/components/loadingToast/LoadingToast.js`，330751–330902行。

默认visible=false、cancelable=false、hasShade=true；内部BaseDialog不显示标题/按钮且不允许点遮罩关闭。仅传入truthy timeout时才建立定时器，timeout夹在minDuration默认1000与maxDuration默认10000之间，并调用onDismiss；没有timeout并不自动10秒关闭。spinner线性1000ms一圈，消息17Medium/最多3行/不缩放。

**工程建议**：名称带Toast不代表轻量无阻塞提示。只在确需阻塞时使用；异步等待应有超时、失败原因、重试或安全取消。关闭等待层不等于设备命令成功。

### NoticeBar

来源：`H/components/noticeBar/NoticeBar.js`，337045–337255行。

status默认default：fillQuaternary/contentTertiary；emphasis用所选accent Subtle/Content；notice用黄Subtle/Content；warning用红Subtle/Content。actionType默认none，可选navigate或close，分别调用onPress/onClose；无动作不接收点击。圆角noticeBar=16，最小高44，padding竖12/横16，字体14Regular，最多3行、不缩放；RTL调整入口和图标方向。

**工程建议**：用文字解释离线、权限不足、失败和恢复方法。颜色之外提供状态词；关闭提醒只改变可见性，不应暗中清除真实错误状态。

## 9. 控制事件与跨平台交付

以下为**工程建议**，不冒充APK已经证明的设备协议行为。

| 阶段 | 视图责任 | 不应推导出的结论 |
| --- | --- | --- |
| 渲染/切换布局 | 展示真实数据、恢复偏好 | 不因此下发设备命令 |
| 按压/拖动预览 | 本地反馈，显示目标值 | 目标已到达设备 |
| 提交 | 绑定原设备与属性标识，禁重复提交 | HTTP ACK等于最终成功 |
| 等待 | pending可辨，可查看当前已确认状态 | 显示spinner就能无限等待 |
| 回读相符 | 更新confirmed及读屏状态 | 其他型号/网络也已通过 |
| 明确失败 | 恢复或保留失败草稿，给可执行原因 | 把失败渲染成正常绿色 |
| 结果不明 | 显示unknown，先查状态 | 自动重放非幂等动作 |

定向验收应覆盖：嵌套卡内开关不打开父详情、滑块release仅一次真实提交、terminate不提交、禁用不写、异步迟到回调不覆盖新页面、失焦与读屏路径、浅深切换、大字与长中文、窗口缩放和持久化。截图证明外观，交互记录证明事件，设备回读证明真实控制，三类证据不能互相替代。

原实现多处关闭字体缩放；独立产品可改为可放大的正文和自适应高度，作为明确的可访问性增强。不要一边修改字体/命中区，一边声称与APK逐像素一致。

## 10. 旧SDK差异，仅用于迁移

旧资料依据 [MiEcosystem/miot-plugin-sdk固定提交](https://github.com/MiEcosystem/miot-plugin-sdk/tree/a48234baf2f3e7faba09c6c7bd18efe7197841bf) 及其锁定依赖mhui-rn 1.17.14；不是本APK HyperOS接口。

| 项目 | 旧插件层 | 此APK HyperOS层 |
| --- | --- | --- |
| NavigationBar | 左右数组，53/65，标题18 | 左右对象，普通56/20Medium，另有可折叠大标题 |
| Switch | value/onValueChange，44×24 | checked/onChange，50×28 |
| Slider | 默认value50，旧2高轨；useNewType | 默认value0，28高轨；onChange/onAfterChange |
| 主题强调色 | 旧common.MHGreen #32BAC0 | 88项语义色，Green/Blue等分别Fill/Content/Low/Subtle |
| 对话按钮 | AbstractDialog一般1..2 | BaseDialog允许1..3，三按钮竖排 |
| 字体缩放 | 多处默认true，常仍限行/限高 | 本文新组件文字多处false，应单独增强 |

升级时逐组件替换prop与事件契约；不要仅改import后把旧value/onValueChange继续传入新Switch。

完整family公开导出与接口覆盖深度见[component-catalog.md](component-catalog.md)；这里是主要控件的参数/交互专题，不据此声称所有组件都完成了运行验收。
