# APK逆向与可复核流程

## 先建立资源证据

当前样本包名com.xiaomi.smarthome、版本11.8.707（110817071）、minSdk24、targetSdk36；文件239,364,085字节，SHA256 `60faf083a7f1874423b77d034d2fbd11ff7f97aafeb656f35333dbd5e498ac28`。原bundle SHA256 `2e210a8c0bb35039be8f01192d45b1059455fd3c352ffacf8e02a278714c6c72`，13,071,946字节、354394行。

先核身份与指纹，再清点压缩包、ARSC、二进制XML、字体元数据和Metro模块；按目标组件追调用，不扫描用户旧安装凭据。资源混淆后名称可能是a/b/agh，路径可能是r/而非res/。反编译结果只是近似源表示，字段/枚举编码不是设计语义。

内置SDK两份metadata版本字符串分别1.1.18与1.11.8，API level均10118。官方公开旧仓库/npm版本与这个包内实现分开，不假设相同。包中远程插件、服务端配置、动态样式、原生.so和Unity资源不由当前静态令牌提取自动覆盖。

## 提取工具

依赖Python3、`androguard==4.1.4`；JS AST工具依赖Node与`acorn@8.19.0`。全部局部安装，不执行APK或bundle，不需要Android账号。脚本只读APK，将产物写入显式研究目录。原始bundle应只在本地研究。

```powershell
python -m pip install androguard==4.1.4
npm install --prefix tools --ignore-scripts --no-audit --no-fund acorn@8.19.0
python scripts/extract_apk.py '<APK>' --output evidence-local --bundle-output evidence-local/sdk.bundle
$env:MIJIA_ACORN_PATH = (Resolve-Path 'tools/node_modules/acorn').Path
node scripts/extract_bundle.cjs evidence-local/sdk.bundle evidence-local/bundle-design-values.json
python scripts/export_tokens.py evidence-local/bundle-design-values.json --output tokens --apk-version 11.8.707 --sdk-api-level 10118
```

`extract_apk.py`保留ARGB、类型、原data、alias与所有配置；style保留parent及属性ID。不要用仅默认导出的资源XML当全量表，尤其不要对引用资源套错误单位。二进制XML只导出设计结构属性，不复制pathData和正文。

`extract_bundle.cjs`用acorn解析AST，从Metro的原路径定位模块，静态合并字面量对象，保留DynamicColor成对值、adjustSize设计值和未知引用；不eval/require目标代码。模块索引覆盖5084个有路径模块；设计/API分析过滤到785个SDK/组件模块。它不是完整JS解释器，条件/运行时结果仍需人工追调用。API索引遗漏动态endpoint时应补证据，不声称全云API覆盖。

事实表使用gzip压缩以便分发。用Python `gzip.decompress(Path(...).read_bytes())`解压至临时研究目录，再读目标模块/资源；无需把全部内容塞进模型上下文。完整原APK及反编译源不放入公开仓库。

## 从数值到设计结论

1. 资源ID/令牌名 → 原值与qualifier。
2. 调用者 → 哪一类组件、状态、覆盖props、容器测量。
3. 当前运行 → 可达页面、主题/字号/窗口、相同APK指纹。
4. 产品适配 → 保留哪些语义、修改哪些尺寸与输入，另记理由。

本次达到前两层的定向证据和原创令牌浏览器预览，未达到原App运行层。首页原生卡片交叉映射在[native-home-cards.md](native-home-cards.md)。

## 使用 REA 对同一 APK 做方法级核验

本研究另外使用 [REA](https://github.com/morluto/rea) 发布包 `rea-agents@6.8.0`，配合 `jadx-headless-mcp 0.7.1` 和完整 JDK17，在 Windows x64 完成静态核验。GitHub 搜索 `rea in:name` 按 stars 降序时该仓库排名第一；星数只影响工具选择，不构成证据可靠性的依据。

Node 要求 `^22.23.4 || ^24.22.1 || >=26.12.1`；本次采用24.22.1。JADX JAR SHA256：`6e5eacf500b64292bfb73c49797c1958f6ee44646e43e868039ae7feb573ff75`。使用 [REA 固定提交的 Android 说明](https://github.com/morluto/rea/blob/93b8b82db70279e40f484114cff9dc1958dc14ee/docs/android-analysis.md) 指定版本与摘要；先检查当前发布包的实际 schema，main 文档可能领先发布包。

### 可复现命令

以下路径为研究者自行选择的本地目录，不依赖作者电脑路径。`npm install --prefix` 仅局部安装；无需 `rea setup` 或修改代理配置。安装前准备满足要求的 Node、完整 JDK 和经过摘要核验的引擎 JAR。

```powershell
$researchRoot = '<独立研究目录>'
$apkPath = '<用户选定的 APK 路径>'
New-Item -ItemType Directory -Force -Path (Join-Path $researchRoot 'tmp') | Out-Null
npm install --prefix (Join-Path $researchRoot 'tools') `
  --cache (Join-Path $researchRoot 'npm-cache') `
  --registry https://registry.npmjs.org `
  --no-audit --no-fund --ignore-scripts rea-agents@6.8.0
$env:TEMP = Join-Path $researchRoot 'tmp'
$env:TMP = $env:TEMP
$env:JAVA_HOME = '<完整 JDK 17 或更新版本的目录>'
$env:REA_JADX_MCP_JAR = '<已验证的 jadx-headless-mcp-0.7.1-all.jar>'
$env:REA_JADX_HEAP_MIB = '6144'
$entry = Join-Path $researchRoot 'tools/node_modules/rea-agents/scripts/rea.mjs'
node $entry --help
node $entry capabilities --format json
node $entry doctor --provider jadx --format json
node $entry inspect-apk-signature $apkPath --format json
node $entry inspect-android-package $apkPath --format json
node $entry search-android-classes $apkPath 'Card' --format json
node $entry inspect-android-class $apkPath `
  'com.xiaomi.smarthome.newui.v10.CardScale' --format json
node $entry inspect-android-method $apkPath `
  'com.xiaomi.smarthome.newui.v10.CardScale' 'getCardSize' `
  --overload-index 0 --format json
```

同一 APK 连续调查可使用独立的临时 MCP stdio session，复用 JADX worker；不必把 REA 安装到 Codex 配置。保存返回 Evidence，而不是只抄终端摘要。

### 本次方法级事实

以下均绑定米家11.8.707 APK SHA256 `60faf083a7f1874423b77d034d2fbd11ff7f97aafeb656f35333dbd5e498ac28`。引擎报告53,641类行、12,296资源记录；本次定向核读九类成员清单和十个方法，没有通读全包。

| 方法锚点 | 已确认的静态事实 | 实施时的含义 |
| --- | --- | --- |
| `newui.v10.CardScale.getCardSize()` | Min→1、Middle→0、Max→2 | 这些是内部枚举码，不能解释为尺寸、像素或跨列数。 |
| `newui.mainpage.DeviceMainGridMediumViewHolder.OooO0O0()` | 返回 `R.layout.a94` | 以同版本 ARSC 与二进制 XML 解析布局；不可直接依据类名猜间距。 |
| `newui.mainpage.DeviceMainGridSmallViewHolder.OooO0O0()` | 返回 `R.layout.a8y` | 小卡与中卡存在不同布局入口。 |
| `newui.mainpage.largenative.LargeSlideCardItem.initView` | ProgressSeekBar范围0至ConstraintValue.size()-1 | 控件按设备约束索引工作，不假定所有属性均为0–100。 |
| 同类 `onUpdateEnable`，overload0 | smali显示remoteDisabled、isOnline、isAuthValid及anchor/轨道颜色/alpha分支 | 交互能力与可视状态联动；离线、无权限、远控限制和关机需要分开建模。 |
| `newui.card.spec.SpecSlideCardItem2.initView` | RoundedHorizontalSeekBar按属性查start/end端点图，缺图可为空 | 滑动控件的端点可以有品类语义；不能仅用任意两枚图标装饰。 |
| `newui.widget.EditOperations$onClickCardScale$5$menuPop$1$1.invokeSuspend` | 尺寸菜单任务携带home、上下文、cardScale和useTiny | 尺寸策略还包含tiny标记；仅三个类型码不足以证明全部界面模式。 |

表中缩写类名前缀均为 `com.xiaomi.smarthome.`。源码恢复中九方法返回Java，一方法回退smali；结论只采用可读且完整返回的正文。`CardScaleApi$setCardScale$1.invokeSuspend` 只得到协程转交，未据此宣称已查明具体endpoint或完整持久化流程。

### 证据边界

REA签名报告的v1/v2/v3声明和内容摘要自洽，**不包含签名密码学验证、证书真实性或Android安装验证**。本次没有运行APK、真实菜单/滑动交互、写设备、账号登录或云端部署；静态方法存在不能证明当前服务器配置必然启用该页面。资源事实、官方规范与工程建议应继续分别标注。原APK、JAR、官方图标/字体及反编译源码不加入技能仓库。
