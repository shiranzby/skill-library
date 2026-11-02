# HyperOS插件组件完整接口目录

## 范围与覆盖等级

来源是米家Android **11.8.707 / 插件API 10118**内置 `assets/plugin_rn_sdk/sdk.bundle`，原SHA256 `2e210a8c0bb35039be8f01192d45b1059455fd3c352ffacf8e02a278714c6c72`。按 `node_modules/mhui-rn/dist/hyperOS/index.js` 的公开getter逐项追踪Metro依赖，静态枚举**69个根导出、50个子入口的76条导出声明**，没有执行目标代码。

机器目录：[hyperos-component-catalog.json](../evidence/hyperos-component-catalog.json)。每项含分类、用途、根导出行号、实际模块/实现行号、完整重导出链（含default）、已读文档与覆盖等级。`kind`表示接口种类，不把React函数组件误称为JavaScript class。

- **详细行为**：已有专项分析具体参数/事件；仍不等于实机验收。
- **状态概览**：本文补用途、关键状态/回调和风险，未穷尽props。
- **接口覆盖**：确认公开符号与路径，尚未完整核查行为。
- **数据覆盖**：令牌表已有来源，不能替代运行验证。

这是**包内mhui-rn HyperOS插件family的完整根入口清单**，不是整个HyperOS系统的全部组件。图标/插画/字体实现不随此目录再分发。

路径缩写 `H/`=`node_modules/mhui-rn/dist/hyperOS/`，`M/`=`node_modules/mhui-rn/dist/`。表中行号指原bundle实际实现；JSON另保留完整模块范围及根getter行号。

## 全部根导出


### 宿主与主题

| 导出 / 类型 | 用途 | 实际模块 : 实现行 | 文档 / 覆盖 |
| --- | --- | --- | --- |
| `showToast` / host-api | 调用米家宿主的短暂文字提示 | `M/native/mihome.js` : 291655–291658 | [api-and-state](api-and-state.md) · 接口覆盖 |
| `radiusToken` / token-data | 按表面角色选择圆角 | `H/styles/radius/index.js` : 320882–320905 | [design-tokens](design-tokens.md) · 数据覆盖 |
| `ConfigContext` / context | 向组件提供主题、语言、环境与媒体类别 | `M/components/configProvider/index.js` : 291283–291292 | [design-tokens](design-tokens.md)、[responsive-layout](responsive-layout.md) · 详细行为 |
| `ConfigProvider` / provider | 显式注入主题、语言与媒体上下文 | `M/components/configProvider/index.js` : 291297–291324 | [design-tokens](design-tokens.md)、[responsive-layout](responsive-layout.md) · 详细行为 |
| `colorToken` / token-data | 当前浅深主题的扁平语义色表 | `H/styles/color/index.js` : 320068–320068 | [design-tokens](design-tokens.md) · 数据覆盖 |
| `defaultColorToken` / token-data | 保留浅深DynamicColor的默认色表 | `H/styles/color/colorToken.js` : 320080–320169 | [design-tokens](design-tokens.md) · 数据覆盖 |
| `defaultTheme` / token-data | 兼容旧组件theme的默认语义表 | `M/styles/themes/default.js` : 291374–291412 | [design-tokens](design-tokens.md) · 数据覆盖 |
| `Fonts` / token-data | 字体、字号和绝对行高表 | `H/styles/fonts/fonts/tokenFontDefault.js` : 320970–321087 | [design-tokens](design-tokens.md) · 数据覆盖 |
| `spaceToken` / token-data | 按名字取逻辑间距值 | `H/styles/space/index.js` : 335967–335988 | [design-tokens](design-tokens.md) · 数据覆盖 |

### 布局与分组

| 导出 / 类型 | 用途 | 实际模块 : 实现行 | 文档 / 覆盖 |
| --- | --- | --- | --- |
| `SmallGridContainer` / layout | 小型入口或模式宫格的等宽容器 | `H/IotComponents/smallGridContainer/smallGridContainer.js` : 325700–325762 | [components](components.md)、[responsive-layout](responsive-layout.md) · 详细行为 |
| `SubtitleGroup` / layout | 组合多条副标题并传播禁用状态 | `H/components/subtitleGroup/SubtitleGroup.js` : 321421–321477 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `CardHeader` / layout | 卡片头部标题、状态与操作区域 | `H/IotComponents/cardHeader/CardHeader.js` : 332407–332575 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `ListCard` / layout | 带标题、卡片主体与脚注的分组 | `H/components/listCard/ListCard.js` : 324317–324437 | [components](components.md) · 详细行为 |
| `ListItem` / component | 常规列表标题、辅助信息与尾部动作 | `H/components/listItem/ListItem.js` : 324568–324689 | [components](components.md) · 详细行为 |
| `ListItemWithWidget` / component | 在列表尾部组合开关、按钮或自定义控件 | `H/components/listItem/ListItemWithWidget.js` : 332771–332898 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `Separator` / layout | 横向细分隔 | `H/components/separator/Separator.js` : 321529–321545 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `ColumnSeparator` / layout | 纵向细分隔 | `H/components/separator/ColumnSeparator.js` : 321573–321608 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `CardContainer` / layout | 裁切圆角表面与可选组标题 | `H/IotComponents/cardContainer/CardContainer.js` : 332691–332710 | [components](components.md) · 详细行为 |
| `ContainerWithGap` / layout | 插入间距并组织一或两列子项 | `H/IotComponents/containerWithGap/ContainerWithGap.js` : 333548–333644 | [components](components.md)、[responsive-layout](responsive-layout.md) · 详细行为 |

### 操作与入口

| 导出 / 类型 | 用途 | 实际模块 : 实现行 | 文档 / 覆盖 |
| --- | --- | --- | --- |
| `ButtonGroup` / component | 组合横排或竖排确认动作 | `H/components/buttonGroup/ButtonGroup.js` : 325823–325882 | [components](components.md) · 详细行为 |
| `ActionBlock` / component | 块状动作组，支持选项数据或指定子项 | `H/IotComponents/actionBlock/ActionBlock.js` : 330939–331051 | [component-catalog](component-catalog.md) · 状态概览 |
| `LargeListEntrance` / component | 大尺寸列表式功能入口 | `H/IotComponents/entrance/LargeListEntrance.js` : 323826–323919 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `SmallGridEntrance` / component | 小宫格功能入口 | `H/IotComponents/entrance/SmallGridEntrance.js` : 331664–331734 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `MediumListEntrance` / component | 中等列表式功能入口 | `H/IotComponents/entrance/MediumListEntrance.js` : 331806–331875 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `CircularButton` / component | 圆形单动作按钮或状态动作 | `H/IotComponents/circularButton/CircularButton.js` : 332082–332171 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `ActionListItem` / component | 以强调动作方式呈现列表项 | `H/components/listItem/ActionListItem.js` : 333245–333293 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `Button` / component | 紧凑行内短动作按钮 | `H/components/button/Button.js` : 333076–333155 | [components](components.md) · 详细行为 |
| `BlockButton` / component | 宽按钮，用于确认或页底动作 | `H/components/blockButton/BlockButton.js` : 325942–326014 | [components](components.md) · 详细行为 |
| `TouchableView` / component | 提供按压覆盖和基础触摸事件 | `H/components/touchableView/TouchableView.js` : 321134–321202 | [components](components.md)、[motion-and-transitions](motion-and-transitions.md) · 详细行为 |
| `MediumImageButton` / component | 中等图像或图标动作入口 | `H/IotComponents/mediumImageButton/MediumImageButton.js` : 335524–335599 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `SmallImageButton` / component | 小图像或图标动作入口 | `H/IotComponents/smallImageButton/SmallImageButton.js` : 335682–335759 | [component-catalog](component-catalog.md) · 接口覆盖 |

### 信息与反馈

| 导出 / 类型 | 用途 | 实际模块 : 实现行 | 文档 / 覆盖 |
| --- | --- | --- | --- |
| `DataItem` / component | 显示一项数值或字符串及辅助说明，可带入口 | `H/IotComponents/dataItem/DataItem.js` : 326087–326195 | [component-catalog](component-catalog.md) · 状态概览 |
| `DataGroup` / component | 组织多项DataItem与可选自定义内容 | `H/IotComponents/dataGroup/DataGroup.js` : 327729–327777 | [component-catalog](component-catalog.md) · 状态概览 |
| `LoadingToast` / component | 阻塞等待层与旋转指示 | `H/components/loadingToast/LoadingToast.js` : 330783–330889 | [components](components.md)、[motion-and-transitions](motion-and-transitions.md) · 详细行为 |
| `EmptyState` / component | 空内容说明与可选恢复按钮 | `H/components/emptyState/EmptyState.js` : 335859–335937 | [component-catalog](component-catalog.md) · 状态概览 |
| `EmptyImageType` / enum | EmptyState内置插图类型枚举 | `H/components/emptyState/interface.js` : 335990–336014 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `PullRefresh` / component | 下拉刷新反馈和刷新事件 | `H/components/pullRefresh/PullRefresh.js` : 336520–336664 | [motion-and-transitions](motion-and-transitions.md) · 详细行为 |
| `NoticeBar` / component | 单条说明、警示与恢复入口 | `H/components/noticeBar/NoticeBar.js` : 337084–337212 | [components](components.md) · 详细行为 |
| `Spin` / component | 局部或内容替换式加载指示 | `H/components/spin/Spin.js` : 338089–338195 | [motion-and-transitions](motion-and-transitions.md) · 详细行为 |
| `Badge` / component | 红点提醒与禁用外观 | `H/components/badge/Badge.js` : 338266–338266 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `StatusAlert` / component | 零/单/多条状态信息的组合包装 | `H/IotComponents/statusAlert/index.js` : 338422–338450 | [component-catalog](component-catalog.md) · 状态概览 |

### 弹层与选择

| 导出 / 类型 | 用途 | 实际模块 : 实现行 | 文档 / 覆盖 |
| --- | --- | --- | --- |
| `CommonDialog` / component | 通用内容弹窗，基于BaseDialog | `H/components/dialog/CommonDialog.js` : 327874–327882 | [components](components.md)、[motion-and-transitions](motion-and-transitions.md) · 详细行为 |
| `MessageDialog` / component | 消息说明与确认弹窗 | `H/components/dialog/MessageDialog.js` : 328514–328585 | [components](components.md)、[motion-and-transitions](motion-and-transitions.md) · 详细行为 |
| `ActionCustomDialog` / component | 自定义正文，保留标准标题和按钮区 | `H/components/dialog/ActionCustomDialog.js` : 328769–328779 | [component-catalog](component-catalog.md)、[motion-and-transitions](motion-and-transitions.md) · 状态概览 |
| `InputDialog` / component | 在弹窗中收集输入 | `H/components/dialog/InputDialog.js` : 328809–328858 | [component-catalog](component-catalog.md)、[motion-and-transitions](motion-and-transitions.md) · 状态概览 |
| `CustomDialog` / component | 更自由的弹层内容与动作排列 | `H/components/dialog/CustomDialog.js` : 329265–329378 | [motion-and-transitions](motion-and-transitions.md) · 接口覆盖 |
| `PickerDialog` / component | 在弹窗中选择数据项 | `H/components/dialog/PickerDialog.js` : 329474–329564 | [component-catalog](component-catalog.md)、[motion-and-transitions](motion-and-transitions.md) · 接口覆盖 |
| `PopMenus` / component | 从触发器锚点展开选项 | `H/components/popMenus/PopMenus.js` : 329646–329783 | [components](components.md)、[motion-and-transitions](motion-and-transitions.md) · 详细行为 |
| `Menus` / component | 锚点菜单，含选择或分组动作 | `H/components/menus/Menus.js` : 330360–330643 | [components](components.md)、[motion-and-transitions](motion-and-transitions.md) · 详细行为 |
| `Drawer` / component | 可吸附的底部抽屉 | `H/components/drawer/Drawer.js` : 333770–334396 | [components](components.md)、[motion-and-transitions](motion-and-transitions.md) · 详细行为 |
| `ActionSheet` / component | 底部动作列表及取消 | `H/components/actionSheet/ActionSheet.js` : 335321–335439 | [component-catalog](component-catalog.md)、[motion-and-transitions](motion-and-transitions.md) · 状态概览 |
| `SelectList` / component | 列表式单选，支持分组与展开子项 | `H/components/selectList/SelectList.js` : 337496–337586 | [component-catalog](component-catalog.md) · 状态概览 |

### 输入与数值

| 导出 / 类型 | 用途 | 实际模块 : 实现行 | 文档 / 覆盖 |
| --- | --- | --- | --- |
| `LargeTriggerSelect` / component | 较大的一组互斥选项或模式 | `H/IotComponents/IotSelect/LargeTriggerSelect.js` : 331343–331479 | [component-catalog](component-catalog.md) · 状态概览 |
| `LargeListToggle` / component | 大列表式二值状态控件 | `H/IotComponents/IotToggle/LargeListToggle.js` : 324123–324214 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `MediumListToggle` / component | 中等列表式二值状态控件 | `H/IotComponents/IotToggle/MediumListToggle.js` : 331947–332029 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `SmallGridToggle` / component | 小宫格式二值状态控件 | `H/IotComponents/IotToggle/SmallGridToggle.js` : 332221–332301 | [component-catalog](component-catalog.md) · 接口覆盖 |
| `Stepper` / component | 按步长增减数值，支持十进制与单位格式 | `H/IotComponents/stepper/index.js` : 321646–321887 | [component-catalog](component-catalog.md) · 状态概览 |
| `Switch` / component | 受控二值开关checked/onChange | `H/components/switch/Switch.js` : 321258–321361 | [components](components.md)、[motion-and-transitions](motion-and-transitions.md) · 详细行为 |
| `Checkbox` / component | 受控多选布尔项 | `H/components/checkbox/Checkbox.js` : 328649–328721 | [component-catalog](component-catalog.md)、[motion-and-transitions](motion-and-transitions.md) · 状态概览 |
| `Radio` / component | 受控单选视觉项 | `H/components/radio/Radio.js` : 333400–333472 | [component-catalog](component-catalog.md)、[motion-and-transitions](motion-and-transitions.md) · 状态概览 |
| `Slider` / component | 连续或分档值的拖动选择 | `H/IotComponents/slider/index.js` : 334486–334492 | [components](components.md)、[motion-and-transitions](motion-and-transitions.md) · 详细行为 |
| `SliderWithToggle` / component | 滑条与独立动作组合 | `H/IotComponents/slider/SliderWithToggle.js` : 335073–335090 | [components](components.md) · 详细行为 |
| `MediumTriggerSelect` / component | 显示当前选项并触发选择界面 | `H/IotComponents/mediumTriggerSelect/MediumTriggerSelect.js` : 336740–336812 | [component-catalog](component-catalog.md) · 状态概览 |
| `SegmentedControls` / component | 可见的互斥分段选项 | `H/components/segmentedControls/SegmentedControls.js` : 336895–336975 | [component-catalog](component-catalog.md) · 状态概览 |
| `Input` / component | 受控文本或密码输入及反馈 | `H/components/input/Input.js` : 328923–329173 | [component-catalog](component-catalog.md) · 状态概览 |

### 导航与页面

| 导出 / 类型 | 用途 | 实际模块 : 实现行 | 文档 / 覆盖 |
| --- | --- | --- | --- |
| `NavigationBar` / component | 常规或大标题导航及头部操作 | `H/components/navigationBar/NavigationBar.js` : 336089–336375 | [components](components.md)、[motion-and-transitions](motion-and-transitions.md) · 详细行为 |
| `SubpageLayout` / layout | 固定底部动作与滚动内容的子页结构 | `H/layoutComponents/subpageLayout/SubpageLayout.js` : 337758–337823 | [page-patterns](page-patterns.md)、[responsive-layout](responsive-layout.md) · 详细行为 |
| `PageLayout` / layout | 主设备页的导航、状态、内容和页脚槽位 | `H/layoutComponents/pageLayout/PageLayout.js` : 337952–338006 | [page-patterns](page-patterns.md)、[responsive-layout](responsive-layout.md) · 详细行为 |
| `useCollapsibleTitle` / hook | 随滚动交叉淡变大标题与导航标题的hook | `M/hooks/useCollapsibleTitle.js` : 338300–338390 | [motion-and-transitions](motion-and-transitions.md) · 详细行为 |


## 重点补充：输入、选择、状态与数据

### Input

受控 `value/onChangeText`，支持normal/password、前缀、清空、显隐密码和feedbackText。聚焦改变边框；clear会发空字符串并重新聚焦。feedbackType normal/notice/warning分别用普通、黄、红语义内容色。

该实现password只保留ASCII 0x20–0x7e，Android键盘隐藏时blur，autoFocus在下一帧再等500ms；这些是本实现行为，**不能升级成通用密码或跨平台输入要求**。实际TextInput关闭字体缩放；清除/显隐操作有独立可访问标签配置。disabled/editable等未在此组件完整开放，不能假定任意TextInput props会透传。工程迁移应保留IME、Unicode输入、密码管理器及可访问的错误关联，按业务协议决定密码字符规则。来源328923–329173。

### Checkbox、Radio与SegmentedControls

Checkbox/Radio均由checked驱动，disabled阻断onChange，并声明各自role和checked状态；选中填充200ms，见[动效](motion-and-transitions.md)。**Radio本身也回调`!checked`**：互斥组需由上层决定不能取消当前项，而非任意替换成Checkbox。

SegmentedControls接收options/activeValue/onChange，只在点击不同value时发回调，按压与选中样式分开；子项role=tab、selected状态。此实现没有读取option.disabled，也没有提供Web式方向键/roving tabindex。迁移时需补整体tablist、键盘焦点和长标签布局，不能声称所有分段项原生支持禁用。来源336895–336975。

### Stepper、LargeTriggerSelect、MediumTriggerSelect

Stepper支持min/max/step、digits、stringMode、formatter和单位；空值null显示`--`，按钮从0计算增减，使用十进制库夹取边界。最大/最小时分别禁加/减。**stringMode是值类型约定，不是视觉装饰**，不可无条件转Number丢精度。加减触发器未显式给出完整可访问role/label，迁移需增加“增加/减少+属性名”和范围/当前值语义。来源321646–321887。

LargeTriggerSelect支持options或指定LargeTriggerOption子项；有效项2..6，父/项disabled组合，value确定selected。onChange返回value，onSelect在options路径返回对象，二者可同时调用；不要都接设备写入。内/外卡模式不同，宽度变化重排不等于选值改变。来源331343–331479。

MediumTriggerSelect只是带当前标题/副标题和上下选择提示的**触发入口**；disabled阻断onPress，未自动创建选项菜单。调用方负责菜单、当前值、取消和焦点恢复。源码未提供独立selected状态，需给可访问标签清楚的当前选择。来源336740–336812。

### SelectList与ActionSheet

SelectList由value决定选择标记，选中后按顺序调用onSelect(item)、onChange(item.value)。支持每项disabled、selectedAlign左右、isGroup；左选中模式可展开子项并合并父/子disabled。可视勾选之外，示例行仅给accessible/label，未完整声明radio/selected语义；迁移需补组与状态。来源337301–337586。

ActionSheet复用BaseDialog，提供title、options、取消；选项支持default/emphasis/warning和disabled，读屏role=button。option.onPress与onCancel独立，**选项操作不会被包装成自动关闭**；是否关闭、失败留存应显式实现。危险动作不能只靠红字。颜色类型应限制在实际map支持值，不能猜测任意accent名都可用。来源335321–335439。

### DataItem、DataGroup、ActionBlock

DataItem区分数字体与stringMode正文体，支持对齐、禁用、强调色和可点击入口；可点击分支仍复用text角色的可访问配置，工程上需根据行为声明button/link。读数应合并“名称、值、单位、状态”，不能只朗读大数字。DataGroup转发每项内容并可组合customContainer；注意父级聚合可能影响逐项触达。来源326087–326195、327729–327777。

ActionBlock是动作块组，支持options或BlockOption子项，2..6项，maxColumns约束2..3。children路径disabled取父或子，**options路径在展开opt后用父disabled覆盖opt.disabled**；因此权限/能力应在业务层再次校验，不能依赖原组件一定保留每项禁用。项本身可见/可点不等于已完成设备动作。来源330939–331051。

### EmptyState、NoticeBar、StatusAlert、Badge

EmptyState支持自定义或枚举图、描述和可选恢复按钮；默认message图，showButton为真且buttonTitle非空才显示按钮，描述最多3行且不缩放。空列表、首次使用、搜索无结果、离线和权限问题需不同解释；原图资源未再分发。来源335859–335937。

NoticeBar已有[详细状态表](components.md)。StatusAlert为空数组返回null，单条直接渲染StatusAlertItem，多条用stackTitle和汇总包装；单条与汇总的行动回调不是同一层，不能假定多条就自动获得逐条可访问焦点。Badge只提供红点提醒标签与禁用色，不是通知计数器，不应承担唯一错误说明。来源338422–338450、338250–338277。

## 子路径入口与default别名

根入口**没有default导出**。下面列出全部50个family子入口的原始公开名字；同名项已在上表解释，JSON保留完整链路。子路径中的default就是该路径实际默认别名，不被改造成新的根组件名。

| 子入口（H/下） | 原样导出名 | 原模块行 |
| --- | --- | --- |

| `styles/color/index.js` | `getColorToken`, `defaultColorToken`, `ColorData`, `IColorType`, `colorToken` | 319991–320070 |
| `styles/radius/index.js` | `radiusToken` | 320877–320907 |
| `styles/fonts/index.js` | `Fonts` | 320907–320921 |
| `components/touchableView/index.js` | `TouchableView`, `PressTypeEnum` | 321090–321112 |
| `components/switch/index.js` | `Switch` | 321213–321227 |
| `components/subtitleGroup/index.js` | `SubtitleGroup` | 321378–321392 |
| `components/separator/index.js` | `Separator`, `ColumnSeparator` | 321493–321515 |
| `IotComponents/stepper/index.js` | `Stepper` | 321612–321933 |
| `IotComponents/entrance/index.js` | `LargeListEntrance`, `SmallGridEntrance`, `MediumListEntrance` | 323752–323782 |
| `IotComponents/IotToggle/index.js` | `LargeListToggle`, `MediumListToggle`, `SmallGridToggle` | 324050–324080 |
| `components/listCard/index.js` | `ListCard` | 324269–324283 |
| `components/listItem/index.js` | `ListItem`, `ListItemWithWidget`, `ActionListItem`, `ACTION_TYPES` | 324488–324526 |
| `IotComponents/smallGridContainer/index.js` | `SmallGridContainer` | 325667–325681 |
| `components/buttonGroup/index.js` | `ButtonGroup` | 325781–325795 |
| `IotComponents/dataItem/index.js` | `DataItem` | 326041–326055 |
| `IotComponents/dataGroup/index.js` | `DataGroup` | 327691–327705 |
| `components/dialog/index.js` | `CommonDialog`, `MessageDialog`, `ActionCustomDialog`, `InputDialog`, `CustomDialog`, `PickerDialog` | 327806–327860 |
| `components/popMenus/index.js` | `PopMenus`, `default` | 329590–329608 |
| `components/menus/index.js` | `Menus`, `default` | 330282–330300 |
| `components/loadingToast/index.js` | `LoadingToast`, `default` | 330732–330750 |
| `IotComponents/actionBlock/index.js` | `ActionBlock` | 330902–330916 |
| `IotComponents/IotSelect/index.js` | `LargeTriggerSelect` | 331301–331315 |
| `components/touchCbView/index.js` | `TouchCbView` | 331758–331772 |
| `IotComponents/circularButton/index.js` | `CircularButton` | 332330–332344 |
| `IotComponents/cardHeader/index.js` | `CardHeader` | 332344–332358 |
| `IotComponents/cardContainer/index.js` | `CardContainer` | 332651–332663 |
| `components/button/index.js` | `Button` | 333312–333326 |
| `components/blockButton/index.js` | `BlockButton` | 333326–333340 |
| `components/checkbox/index.js` | `Checkbox` | 333340–333354 |
| `components/radio/index.js` | `Radio` | 333354–333368 |
| `IotComponents/containerWithGap/index.js` | `ContainerWithGap`, `GapWrap` | 333500–333520 |
| `components/drawer/index.js` | `Drawer` | 333714–333728 |
| `IotComponents/slider/index.js` | `SliderWithToggle`, `Slider` | 334464–334495 |
| `components/actionSheet/index.js` | `ActionSheet` | 335273–335287 |
| `IotComponents/mediumImageButton/index.js` | `MediumImageButton` | 335480–335494 |
| `IotComponents/smallImageButton/index.js` | `SmallImageButton` | 335638–335652 |
| `components/emptyState/index.js` | `EmptyState`, `EmptyImageType` | 335787–335809 |
| `styles/space/index.js` | `spaceToken` | 335962–335990 |
| `components/navigationBar/index.js` | `NavigationBar` | 336014–336028 |
| `components/pullRefresh/index.js` | `PullRefresh` | 336470–336484 |
| `IotComponents/mediumTriggerSelect/index.js` | `MediumTriggerSelect` | 336694–336708 |
| `components/segmentedControls/index.js` | `SegmentedControls` | 336855–336869 |
| `components/input/index.js` | `Input`, `default` | 337008–337026 |
| `components/noticeBar/index.js` | `NoticeBar`, `default` | 337026–337044 |
| `components/selectList/index.js` | `SelectList` | 337255–337269 |
| `layoutComponents/subpageLayout/index.js` | `SubpageLayout` | 337667–337681 |
| `layoutComponents/pageLayout/index.js` | `PageLayout` | 337856–337870 |
| `components/spin/index.js` | `Spin` | 338047–338061 |
| `components/badge/index.js` | `Badge` | 338220–338234 |
| `IotComponents/statusAlert/index.js` | `StatusAlert` | 338406–338453 |


额外子路径接口：`getColorToken`是主题选择函数；`GapWrap`是间隔包装；`TouchCbView`将pressed状态交给渲染回调；`ACTION_TYPES`实际运行值为navigate/select/none/custom。仅确认这些接口，不将未详查辅助包装标成完整交互规范。

**保留但不能虚构运行实现的三项**：ColorData/IColorType的getter指向本bundle空interface模块；PressTypeEnum的getter指向interface，但实际那里只导出PRESS_TYPES=['list','button']。三项均在机器目录保留 `getter-target-not-defined-in-bundle`。不能因名字像类型就编造对象值，也不直接假定所有SDK版本都相同。

## 使用与验收边界

1. 选组件前先核当前目标栈和宿主API；独立Web/Windows可借结构、状态和令牌，不调用MIOTHost或复制未授权资产。
2. 接口覆盖完整只指上述入口枚举；**未详查props、原生运行、可访问性和全尺寸行为的项仍明确留为接口覆盖**。不要把69个名字换算成69个已验收组件。
3. 数据/选择/动作保持同一真实身份；开关、选项和步进的用户意图与pending/confirmed/failed分开。父卡片点击不吞子控件，禁用业务再次校验。
4. 多数此family文字关闭字体缩放。工程适配应补大字、长文本、键盘、读屏、焦点恢复与错误关联，并分别取证。
5. 系统级组件、桌面/锁屏/小部件和窗口断点的规范另见[系统范围](system-design-scope.md)、[系统表面](system-surfaces-and-widgets.md)、[响应式](responsive-layout.md)，不要从插件目录推导不存在的系统能力。
