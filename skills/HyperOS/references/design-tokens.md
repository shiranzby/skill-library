# 设计令牌：取值、单位与导出

## 可靠入口

[完整JSON](../tokens/mijia-hyperos.tokens.json) 包含 APK 11.8.707 内置HyperOS表的全部 **88组浅深色、22个圆角、20个间距、29组排版**，保留原名、模块、原bundle行范围与SHA256。共159项有名字的令牌，不代表APK全部运行时样式。

- [CSS](../tokens/mijia-hyperos.css)：`--mj-content-primary-normal`、`--mj-radius-card-large`等变量；`[data-mijia-theme="dark"]`选深色。
- [Rust](../tokens/mijia-hyperos.rs)：`ThemeColor`及`Typography`，不依赖Tauri/GPUI/Win32；颜色为`0xRRGGBBAA`，`rgba()`按大端返回RGBA字节。
- [交互预览](../tokens/token-explorer.html)：原创令牌色板和合成控件，非米家截图；用于查看alpha、主题和排版。

JSON是本包的可审计事实格式，没有宣称符合某个DTCG标准。把它转换为项目变量时保留source，不把自动改名的值写回事实表。

## 几个常用语义

| 令牌 | light RGBA | dark RGBA |
| --- | --- | --- |
| contentPrimaryNormal | #000000FF | #FFFFFFFF |
| contentSecondaryNormal | #000000CC | #FFFFFFCC |
| contentTertiaryNormal | #00000099 | #FFFFFF80 |
| contentDisabledPrimary | #0000004D | #FFFFFF66 |
| surfacePageLow | #F7F7F7FF | #000000FF |
| surfaceCardPrimary | #FFFFFFFF | #1F1F1FFF |
| surfaceCardTranslucent | #FFFFFFFF | #FFFFFF1F |
| surfaceModalBase | #FFFFFFFF | #242424FF |
| accentBlueFill | #3482FFFF | #4788FFFF |
| accentGreenFill | #0CCE94FF | #00BA7CFF |
| accentGreenContent | #00B884FF | #00BA7CFF |
| accentRedFill | #FA382EFF | #FA4238FF |
| otherButtonPressed | #00000014 | #FFFFFF14 |

颜色完整表在JSON；pressed、disabled、static、fill/content和low/subtle不可合并。绿色文字和绿色填充浅色值不同。alpha必须与真实底层合成后比较，半透明色单独截图不能代表最终像素。

## 圆角完整表（RN逻辑单位）

| 角色 | 值 | 角色 | 值 |
| --- | --- | --- | --- |
| dialog / drawer / floatingWindow | 32 | menuContainer | 20 |
| menuItem | 14 | cardExtraLarge | 24 |
| cardLarge | 20 | cardMedium | 16 |
| cardSmall | 14 | cardExtraSmall | 12 |
| buttonLarge | 24 | buttonMedium | 20 |
| buttonSmall | 16 | input | 20 |
| noticeBar / toast | 16 | statusButton | 12 |
| selectorContainer | 16 | selectorItem | 8 |
| segmentedContainer | 12 | segmentedItem | 8 |
| rounded | 999 | | |

`rounded`表示胶囊意图，具体渲染器可取高度一半；999不是一个跨平台真实曲率半径。

## 间距完整序列

`0,1,2,3,4,5,6,7,8,10,12,14,16,18,20,24,26,28,30,32`。这些是实际表中的20项；不要人为补出spacing9或声称只能用8点网格。组件会选择其中一部分并存在自己的局部常量。

## 排版

| 系统字号 | 行高 | 可用字重 |
| --- | --- | --- |
| 10 / 11 / 12 / 13 / 14 | 13 / 15 / 16 / 17 / 19 | Regular400、Medium500 |
| 15 / 16 / 17 / 18 | 20 / 21 / 23 / 24 | Regular400、Medium500 |
| 20 / 22 | 27 / 29 | Regular400、Medium500 |
| 24 / 26 | 32 / 35 | Medium500 |
| 32 | 42 | Regular400、Medium500 |
| 数字24 / 26 / 28 | 29 / 32 / 35 | Mitype-DemiBold字族，无独立fontWeight字段 |

这是29个现有预设。导出Rust对缺省数字字重使用`None`，不擅自生成600。CSS只导出尺寸/行高和有明确值的字重；字体另由目标平台选择。系统正文与数字体分开；不从APK复制字体。

## 全量底层事实表

`evidence/android-resources.json.gz`：ARSC全部6类设计相关资源及变体，共颜色2468、dimen3350、integer96、bool44、fraction4、style1513条配置记录。是配置记录数，不是唯一语义令牌数。`dataType`与原始data、引用、style parent/items都保留；混淆名称不被改成猜测的语义。

`evidence/android-xml-design.json.gz`：5569个XML中的结构设计属性。剔除应用文案、完整矢量路径和二进制图片；保留引用与节点位置。APK资源目录实际为`r/`，工具不能只找`res/`。

`evidence/bundle-design-values.json.gz`：785个SDK/组件JS模块的5098个样式候选，包含静态值、动态色、未解析引用及API调用锚点。候选数量不是已确认的全局token；运行时表达式不强制求值。

## 四种常见错换

1. 原生ARSC `#CCF5F5F5` 是ARGB；CSS应转成`#F5F5F5CC`。HyperOS表`#000000FF`已是RGBA，不再转序。
2. 原生textSize引用可能是`dimen`且单位为dp，如已关联首页14dp/12dp；不能因为属性名叫textSize就在记录中改成sp。
3. RN普通数字是逻辑单位；`adjustSize(126)`可能按1080设计宽缩放，不能输出126px。未解析时保留`$scale`和设计值。
4. `lineHeight=23`是绝对逻辑行高；CSS直接用`23px`的映射只是一种适配，不能误写成23倍行高。

## 导出与使用

```powershell
python scripts/export_tokens.py bundle-design-values.json --output tokens --apk-version 11.8.707 --sdk-api-level 10118
```

导出工具不会执行原bundle。重新分析新版APK时修改版本参数并复核表名/模块与动态表达式；若模块缺失应调查，不用旧值填空。桌面正文可按项目目标放大；保留原表，另建产品alias/override并记录适配理由。

## 扩展表

[动效JSON](../tokens/mijia-hyperos.motion.json)有23条preset，区分19条插件实现、3条随包第三方导航和1条减少动态工程适配；spring参数体系不转成假毫秒常量。[layout-rules.json](../tokens/layout-rules.json)保存官方Android断点与另列的产品测试映射。系统字体/图标/材质全局表仍有缺口，详见[系统范围](system-design-scope.md)。
