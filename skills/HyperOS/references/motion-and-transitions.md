# 动效与过渡

## 1. 范围先于数值

本文依据**米家Android 11.8.707 / 内置插件API 10118**中的HyperOS组件静态实现。原始 `assets/plugin_rn_sdk/sdk.bundle` SHA256：`2e210a8c0bb35039be8f01192d45b1059455fd3c352ffacf8e02a278714c6c72`。行号指该原文件。

机器参数：[mijia-hyperos.motion.json](../tokens/mijia-hyperos.motion.json)。JSON保留模块、行号、适用条件、并行动画轨道、回调与取消边界；动态几何以runtimeExpression标记，不能当固定令牌使用。

| 分类 | 本轮能回答什么 | 不能扩大成什么 |
| --- | --- | --- |
| `apk-hyperos-plugin-implementation` | 这个APK内插件组件如何运动、如何适配tablet和窗口 | HyperOS系统设置、桌面、全部应用的统一动效标准 |
| `bundled-third-party-navigation-default` | 包内React Navigation依赖的默认进入/返回配置 | 官方HyperOS系统页面转场规范或米家主页实测 |
| `bundled-react-native-runtime-default` | 未显式配置时该RN运行时如何补默认曲线/弹簧 | 组件显式声明了相同令牌 |
| `engineering-adaptation` | Windows/Web、减少动效、快速重入应如何实现与验证 | 已从APK观察到这些增强 |

已扫描150个HyperOS及相关hooks模块，另定向核查导航依赖；原始51条animation相关记录包含parallel/loop容器及stop调用，不能说成51种独立动效。没有把整个包内所有第三方库、图片动画或原生主程序都归为HyperOS组件规范。

## 2. 参数体系与单位

- duration/delay为毫秒；位移与尺寸是RN逻辑单位。按屏/弹窗高度计算的位移必须在布局后确定。
- spring没有固定duration。`stiffness/damping/mass`、`tension/friction`、`bounciness/speed`是三种参数形式，不能混用或改名。
- 包内RN把Origami tension/friction转换为物理值：stiffness=(tension−30)×3.62+194，damping=(friction−8)×3+25；bounciness/speed另有非线性换算。例：273/30不是stiffness273/damping30。
- 未提供mass时，该RN实现默认1；默认restDisplacement/restSpeed阈值均0.001，overshootClamping=false。保留来源层级，避免把运行时默认伪装成组件参数。
- 未显式easing的timing使用该包RN的 `Easing.inOut(Easing.ease)`；其中ease是cubic-bezier(0.42,0,1,1)，再作对称inOut组合。它不等于直接写CSS的ease或ease-in-out。

运行时来源：`node_modules/react-native/Libraries/Animated/src/animations/SpringAnimation.js` 37030–37063；`SpringConfig.js` 37247–37308；`animations/TimingAnimation.js` 37353–37377；`Easing.js` 37521–37527、37620–37628。

## 3. 页面进入、返回与折叠

### 页面转场：仅确认了包内插件导航默认

`miot-sdk/Package.js` 9565–9578创建根StackNavigator，headerMode=none。包内 `react-navigation-stack/dist/views/StackView/StackViewTransitionConfigs.js` 114554–114625的默认配置为：

| 条件 | 运动 | 参数 |
| --- | --- | --- |
| Android进入 | 淡入并从下方进入 | 350ms，out(poly(5)) |
| Android返回 | 同一场景插值器随索引反向变化 | 230ms，in(poly(4)) |
| iOS且支持改进spring | 普通页面横向，modal纵向 | stiffness1000 / damping500 / mass3 |
| iOS旧分支 | 相同布局插值，timing退路 | 500ms，bezier(0.2833,0.99,0.31833,0.99) |

Android插值器包括透明度[0,1,1,0]与进入场景translateY从50到0；返回的实际出入值还受场景索引影响，不能粗写为“所有返回都下移50”。水平页面对RTL镜像，离开场景可有宽度30%的视差。

这些是**第三方导航默认值**。插件可提供自己的navigator/transitionConfigurer；包里存在跨平台分支也不等于已在iOS运行。当前没有系统级HyperOS页面转场的统一参数证据，也没有米家原生主页→设备页的实机过渡记录。

该依赖Transitioner在动画进行时保留一个待执行transition，结束后再运行；卸载后不处理结束回调。来源 `react-navigation-stack/dist/views/Transitioner.js` 116160–116201、116239–116273。不要将它的行为当所有原生页面自动具备的取消策略。

### 大标题折叠：滚动驱动，不能写成200ms渐变

来源：`node_modules/mhui-rn/dist/hooks/useCollapsibleTitle.js` 338300–338388。

- 导航标题opacity由0→1，大标题由1→0；输入0到effectiveThreshold并clamp。
- 显式threshold优先，否则测量大标题实际高度；首次未测量使用50作为起点。
- 内容可滚距离小于阈值时，按offset/maxScroll把小滚动范围映射到完整折叠范围；负overscroll归零。
- titleVisible在达到阈值时变true；反向滚动自然反转，不额外启动计时器。
- tablet不提供LargeTitle/scrollHandler/opacity插值。NavigationBar也不启用large分支。

**工程建议**：保存滚动位置和返回层级；快速滚动、反向滚动、短内容、长中文标题和窗口重排分别检查。将“视觉折叠”与“真实路由切换”分开，避免重新挂载页面丢失状态。

## 4. 弹窗进入、退出与键盘协调

来源：`node_modules/mhui-rn/dist/hyperOS/components/dialog/useDialogAnimation.js` 328138–328482；显示结构 `BaseDialog.js` 327887–328138。

### 手机普通弹窗

进入并行两轨：遮罩opacity0→1 **100ms**（easing省略，使用RN默认）；内容从测量高度translateY→0，spring **stiffness438.649 / damping31 / mass运行时默认1**。

退出并行两轨：遮罩opacity→0、内容translateY→内容高+12，均 **200ms**，bezier(0.4,0,1,1)。并行结束才设置visible=false、重置entered标记并调用onDismiss。

### 平板居中弹窗

进入并行：遮罩淡入150ms/out(sin)，内容透明度200ms/out(sin)，scale弹簧到1（438.649/31）。scale首次初值0.3，经历一次退出后可从0.8再次进入；不能把每次打开都画成从0.3开始。

退出：遮罩150ms/out(sin)，内容透明度200ms/out(sin)，scale弹簧到0.8。位置和尺寸由平板布局决定，不用手机长距离自下平移代替。

### deferEnterAnimation与输入法

- 非平板iOS：进入不作纵向位移，仅遮罩淡入200ms（RN默认曲线）。
- 非平板Android：短位移28→0，220ms/out(cubic)；遮罩220ms/out(sin)。
- 等待对应keyboard事件启动，另有80ms备用计时；清理时取消备用timer，触发前检查mounted。

这里的80ms是事件协调备用等待，不是全局设计延迟。手机普通进入与键盘进入不能合成一条统一时长。

### 关闭、中断与重入

cancelable决定系统dismiss是否有效，canDismiss单独决定点遮罩是否有效。自定义按钮callback覆盖默认dismiss；保存失败时保留弹窗需要调用方明确处理。

这个hook的hide完成回调没有检查finished或重开generation token。不能据源码声明“快速关开不会被旧回调关闭”。工程迁移时给动画附代次，旧动画取消/完成不能覆盖新visible；避免重复onDismiss和焦点恢复。减少动效直接抵达最终状态时，也必须保持一次正确的回调顺序。

## 5. 锚点菜单与抽屉是不同运动

### PopMenus / Menus

来源：`node_modules/mhui-rn/dist/hooks/usePopupMenu.js` 329868–330233；消费者 `hyperOS/components/popMenus/PopMenus.js` 329739–329782，`components/menus/Menus.js` 330599–330642。

| 阶段 | opacity | scaleX | scaleY | radius |
| --- | --- | --- | --- | --- |
| 初始 | 0 | 0.15 | 0.03 | 4 |
| 展开 | 150ms到1 | spring到1 | spring到1 | spring到16 |
| 收起 | 150ms到0 | spring到0.5 | spring到0.1 | spring到20 |

spring为 **stiffness362.52 / damping31.226 / mass运行时默认1**；opacity未显式easing，使用RN默认。菜单位置按触发器和内容尺寸计算；位移补偿配合非均匀缩放，让展开方向对应锚点。不是全屏居中放大。

必须先测量trigger、modal root和内容，animReady后在下一帧展开。showFrom递增showToken并重置动画；dismiss结束对比token，防止旧关闭吞掉新菜单。窗口尺寸变化刷新窗口模式并关闭现有菜单。

注意消费者差别：PopMenus点遮罩用带overlayArmed检查的onOverlayPress，Menus直接调用dismiss；不要将前者的防误触保证推广给后者。源码也没有为所有进入回调加同样代次检查。

### Drawer

来源：`node_modules/mhui-rn/dist/hyperOS/components/drawer/Drawer.js` 333729–334464。

- 进入：遮罩100ms到1；抽屉纵向spring到目标，**tension273 / friction30**。内容高度变化和窗口高变化用同一弹簧调整。
- 退出：遮罩100ms到0、抽屉opacity100ms到0，同时纵向spring到hidden。**onClose来自opacity计时结束，可能早于位移spring结束**。
- high=安全区top+12；medium=有效屏高30%；hidden=有效屏高。elastic按80高的header+测量内容高计算，并结合平台底部安全区、导航栏与高位上限。
- 拖动dy超过5开始；跨档条件包括进度≥30%或|vy|>0.1；松手spring保留velocity=vy。elastic模式阻止向上拖动。
- terminate只flattenOffset，未自动snap/关闭。不要承诺任何取消手势都回到原档。
- elastic内容测量最多30帧，连续3帧稳定即可结束；清理时标cancelled并取消RAF。
- 自定义Modal的animationType=none，实际动画来自上述轨道，不能再叠宿主Modal默认滑入。

**工程建议**：抽屉与内容滚动应有清晰手势归属；Windows优先成熟弹层/侧栏或对话框。若复现底部抽屉，尺寸取当前窗口客户区，保持按钮、键盘和安全区可达，别拿物理屏幕高替代窗口高。

## 6. 控件、按压、刷新与加载

| 组件/动作 | 参数与行为 | 原bundle证据 |
| --- | --- | --- |
| Switch | thumb平移22，RTL−22；spring bounciness9/speed9；checked受控，disabled阻断回调 | `H/components/switch/Switch.js` 321255–321345 |
| Slider按下/松开 | spring tension200/friction15；轨28→32、圆点20→24；JS布局驱动(useNativeDriver=false) | `H/IotComponents/slider/Slider.js` 334587–334592、334709–334724、334880–334918 |
| Slider事件 | move16ms节流，onChange50ms节流；release触发onChange和onAfterChange；terminate不触发onAfterChange | 同文件334766–334878 |
| Checkbox/Radio | checked填充透明度200ms，未显式easing；useNativeDriver=false | `H/components/checkbox/Checkbox.js` 328647–328675；`radio/Radio.js` 333398–333426 |
| TouchableView | pressed叠otherButtonPressed/otherListPressed，松开清除；事件delayPressIn/Out和LongPress各默认100ms | `H/components/touchableView/TouchableView.js` 321134–321201 |
| PullRefresh | damped=min(dy×0.5,150)，默认阈值80；到80停靠/回0均spring273/30，取消只回0不刷新 | `H/components/pullRefresh/PullRefresh.js` 336516–336623 |
| Spin/LoadingToast | 1000ms线性360°无限旋转；不表示请求已成功 | `H/components/spin/Spin.js` 338107–338136；`loadingToast/LoadingToast.js` 330832–330851 |

`H/`缩写为`node_modules/mhui-rn/dist/hyperOS/`。TouchableView的100ms是事件延迟，不是插值动画。可视化不能把所有pressed都加100ms缩放动效。

PullRefresh还随机选择7份浅色/7份深色Lottie并循环。资源未再分发；没有用自绘旋转圈冒充原Lottie，也未宣称覆盖其全部关键帧。

Spin在spinning=false与effect cleanup停止loop。LoadingToast的循环在visible=false停止，但该effect没有等价的return cleanup；其timeout清理是另一effect。不能笼统写成全部加载组件卸载都会显式停止动画。LoadingToast只有truthy timeout才定时，默认夹取1000–10000ms；没有timeout不会自动10秒消失。

**工程建议**：onChange作预览、onAfterChange作提交；释放只发一次真实设备请求，取消不补写。等待动画、ACK、真实回读分开，动画完成不等于硬件完成。后台、隐藏或卸载后停止无意义循环；恢复时使用当前业务状态，不重播陈旧成功提示。

## 7. 小屏、大屏与主题对运动的影响

这些是本APK插件组件的明确分支：

- tablet弹窗居中缩放，手机自下进入；NavBar/标题hook在tablet关闭large模式。
- popup在tablet或windowed模式都按弹层窗口坐标定位；宽200–288、边缘16，横向锚点以窗口宽34%、纵向以窗口高60%选择方向。
- Drawer窗口模式改变时用window.height，非窗口模式用screen.height，重新计算snap点；它没有一套从600/840dp自动判定tablet的公共断点。
- SmallGridContainer只限制maxColumns2..5并按子项数取实际列数；ContainerWithGap仅把span限制1..2。它们不能替代官方大屏页面布局要求。
- ConfigProvider的media.screenType由宿主/调用方提供，默认phone；不因视窗拉宽自动成为tablet。
- 颜色与运动分开：浅深token变更不自动说明切换动画存在。未发现统一主题过渡时长。

页面结构的不同也影响过渡期间遮挡：PageLayout的footer位于ScrollView内，SubpageLayout的footer固定底部且实测高度反向补到滚动内容paddingBottom；不能用同一个“底部按钮永远固定”的模板。

## 8. 减少动效与工程补足

全bundle搜索只发现RN底层AccessibilityInfo的isReduceMotionEnabled/事件实现，150个HyperOS/hooks模块中没有调用。这个证据只支持“未见这些组件主动响应”，不证明系统全局或原生层一定不处理。

工程适配建议：

1. 读取目标平台减少动效偏好；Web用prefers-reduced-motion，原生使用对应系统API。
2. 关闭装饰性长距离位移/弹跳、循环旋转，直接显示最终几何或静态等待状态；保留必要的状态词、焦点和业务回调。
3. 不用隐藏动画代替确认/取消。立即完成也应只触发一次完成，旧动画不可在之后覆盖新状态。
4. 手势驱动值不应因关闭动画突然失去可操作反馈；折叠可保留静态标题、可见层级与连续位置，减少装饰交叉淡变。

JSON中`adaptation-reduced-motion`明确标为engineering-adaptation，不是从官方提取的0ms令牌。

## 9. 动效验收

先选择当前实现中真实存在的运动路径，再做定向验收；不能仅凭静态参数宣布实机流畅。

- 观察进入、50%附近、退出和反向帧：布局无跳位、文字不被缩放裁切、遮罩与内容顺序正确。
- 快速开→关→开、返回中再次进入、拖动中失焦/resize、关闭输入法、切换主题；检查陈旧回调、重复onDismiss/提交、悬空焦点与动画泄漏。
- 测手机窄宽、横屏、tablet上下文与真实窗口化；安全区、底部按钮、menu锚点均不能离屏。
- 分别验证减少动效、键盘与读屏；最终状态和取消语义与普通动效一致。
- 跨平台预览需标“模拟”，弹簧映射、系统字体、渲染线程和帧率可与RN原生不同；文件内静态动画配置不提供真实APK帧率、掉帧或触达反馈证据。

静态提取已完成；本章没有执行APK、访问账号或操作设备，也没有将Web演示当官方App动态录屏。
