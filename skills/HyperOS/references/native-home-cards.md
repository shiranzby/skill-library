# 原生首页卡片：REA到布局的交叉证据

来源：APK11.8.707，SHA256 `60faf083a7f1874423b77d034d2fbd11ff7f97aafeb656f35333dbd5e498ac28`。REA/JADX对目标类做静态分析，再由androguard核ARSC和二进制XML。这里比“APK含有一个布局”多了类→方法→布局的关联；仍没有原APK的运行截图。

机器事实表：[native-home-card-facts.json](../tokens/native-home-card-facts.json)，保留配置和原始引用链。

## 已关联布局

REA解析的中卡holder布局方法返回`R.layout.a94`，小卡返回`R.layout.a8y`。对应资源：

| 角色 | ID | APK路径 | 根与内容 |
| --- | --- | --- | --- |
| 中卡 | 0x7f030623 | r/a2/a94.xml | HyperCardView → InterceptConstraintLayout，size=1 |
| 小卡 | 0x7f03061c | r/a2/a8y.xml | HyperCardView → InterceptConstraintLayout，size=0 |

两者root `layout_width=match_parent / height=wrap_content`；布局本身不能证明最终卡片宽高、列跨度或屏幕尺寸。中卡图在上半区、标题与副信息在下半区；小卡图在左、文字在右。实际测量由容器和运行代码参与。

## 可追溯原生令牌

| 原生角色 | 来源 | 值 |
| --- | --- | --- |
| cardCornerRadius | dimen/agh，0x7f0a1581 | default20dp |
| shadowRadius | dimen/axw，0x7f0a1973 | default0dp；布局另有compat shadow声明，不等于所有绘制路径绝对无阴影 |
| cardBackgroundColor | color/aw，0x7f0701ee | default→0x7f070201→ARGB #CCF5F5F5；night→0x7f0701f6→ARGB #CC242424 |
| 标题textSize | dimen/ahr，0x7f0a161d | 14dp，资源并非sp |
| 副信息textSize | dimen/ai7，0x7f0a162d | 12dp |
| 标题textColor | color/a44，0x7f070e21 | default ARGB #FF000000；night #F2FFFFFF |
| 副信息textColor | color/a49，0x7f070e29 | default ARGB #66000000；night #80FFFFFF |
| 产品图容器 | 两个XML SimpleDraweeView | 46×46dp，start margin7dp |
| root alpha | 两个XML | 0.99；最终像素还受下层材料影响 |
| 右下图形 | 两个XML ImageView | 22×22dp；仅由位置/尺寸不能断言是可拖动resize handle |

中卡右上主控容器36×36dp、距上/右12dp；这不等于触摸区域只允许36dp，需结合父级命中区域和实际交互。小卡标题的start/end margin4dp，中卡标题start14/end10dp。不能把这两套局部值替换成一个全局padding。

原生卡面与[HyperOS插件表](design-tokens.md)的surfaceCardTranslucent来源不同；两者都存在，不宜静默合并。

## 代码行为事实

- `CardScale.getCardSize()`将Min/Middle/Max映射到内部整数1/0/2。它们是枚举编码，不能把1解释成1dp或假定与XML的`size`编码同义。
- `LargeSlideCardItem.initView`把滑块进度范围设置为`0..ConstraintValue.size()-1`。这是一组约束值的索引；UI进度不能直接当设备数值。
- 同类启用更新方法检查remoteDisabled、isOnline、isAuthValid，并改变轨道/anchor/alpha。离线和远控禁用影响可操作性，不只是把文字染灰。
- `SpecSlideCardItem2.initView`使用RoundedHorizontalSeekBar，并从规格配置slide_start/slide_end取得端点图。图标和数值配置是能力驱动，不能从图形猜范围。

确切类名、命令和证据摘要见[逆向流程](reverse-engineering.md)。原始反编译报告只保留在本地研究目录；公开包保留原创事实摘要及资源事实表，不再分发整段反编译代码。

## 用于桌面（adaptation）

保留圆角矩形、产品识别、分层文案和卡内直调。基准网格、拖拽右下缩放、可选整数跨度、填补内部空位属于独立桌面客户端的需求，需要自己的布局模型、碰撞处理、键盘等价操作和持久化验收。当前证据没有证明米家APK恰好采用用户桌面所需的1×1/1×2/2×2/2×3/2×4算法，也没有证明支持任意拖拽边缘。
