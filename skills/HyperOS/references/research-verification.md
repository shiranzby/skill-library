# 本包的研究与验证记录

日期：2026-11-02。研究对象为用户提供的米家11.8.707 APK；与某个Rust客户端的实现验收分开。

## 已完成

| 项目 | 当前证据与结果 |
| --- | --- |
| 身份/包清点 | androguard4.1.4与REA6.8.0/JADX独立解析一致：包名、11.8.707/110817071、min24/target36、239364085字节与APK SHA一致 |
| 原生资源 | 7475条配置记录，保留night/sw600dp及alias/style parent；5569份XML含设计属性，解析失败0 |
| 原始SDK | 5084个有路径Metro模块；785个SDK/组件模块定向分析，5098个样式候选；原LF bundle SHA与ZIP内字节核对一致 |
| 明确令牌 | color88、radius22、space20、typography29全部与对应静态导出表逐组比较，未以缺省值补造数字字重 |
| API索引 | 651个宿主/endpoint调用点，117个不同静态endpoint；含变量解析后的MIoT核心路径；未发送网络请求 |
| REA定向方法 | 九类成员、十方法（九Java/一smali）；中小卡布局入口、滑块约束索引和启用状态分支完成交叉核查 |
| 原生卡片 | REA布局符号→同包ARSC→XML→资源ID；20dp圆角、14/12dp文案资源、浅深卡面alias已核 |
| 官方资料 | 当前v2、2020历史PDF、字体/深色/无障碍/大屏资料分层；两份PDF完整渲染并逐段视觉阅读；来源与SHA见sources |
| 资产生成 | JSON/CSS/Rust导出工具已运行；Rust常量模块用rustc edition2021编译为lib通过 |
| 技能格式 | skill-creator quick_validate通过；Windows Python需UTF-8模式读取中文入口 |

压缩事实表有独立SHA清单：[evidence/manifest.json](../evidence/manifest.json)。方法摘要：[REA索引](../evidence/rea-static-summary.json)。

## 本次未执行

没有运行原米家APK、模拟器或Android真机；没有登录账号、发起设备写入、真实播放/对讲或部署。静态候选不是屏幕覆盖率；反编译摘要不是完整原始源代码。REA的摘要自洽检查不包含签名密码学验证或官方证书真实性判断。

## 预览与独立使用评估

- Headless Chromium在1440、380、320宽度通过：完整88/22/20/29数据、嵌入JSON一致、全部浅深CSS色值一致、主题切换、搜索/空态、合成开关禁用滑块、键盘range、重置；JS错误0、外网请求0、横向溢出0。源码与两份本地文件请求限定在预览和CSS。报告见[预览验证](../evidence/token-preview-report.json)。主线程另查看1440浅色截图；执行代理检查了明暗及手机截图。
- 独立代理实际读取技能，为Rust+Web灯卡/摄像头卡给出网格、令牌、规格、状态接线与验证方案；正确区分原生首页/插件/旧规范，没有因组件存在就承诺真实设备能力，无方案阻断点。
- 来源复核23个外链，22个HEAD200；npmjs页面403为抓取受限，包元数据已从registry独立读取。内部相对链接和压缩事实SHA均通过。敏感令牌/作者私有绝对路径定向扫描无命中。
- 用户最终选定目录名`HyperOS`，调用名`$hyperos`。包内米家资源名保留其原出处，不因目录改名把米家样本扩张为所有HyperOS界面的运行证明。

这些验证证明生成资产与文档可用性，不能替代原App运行证据。

## 复核命令

```powershell
$env:PYTHONUTF8 = '1'
python '<skill-creator>/scripts/quick_validate.py' '<skill-dir>'
python scripts/verify_assets.py --apk '<同一APK>'
rustc --edition 2021 --crate-type lib tokens/mijia-hyperos.rs --out-dir '<独立检查目录>'
```

重新提取和导出见[逆向流程](reverse-engineering.md)。在新版APK上使用时先复核SHA/模块和语义差异，不覆盖此旧样本的证据。

## 第二阶段：页面、动效与系统范围补充

- 150个HyperOS/hooks模块静态扫描，51条相关动画记录含wrapper/stop；精炼23条preset，其中19条插件、3条第三方导航、1条工程减少动态。33项源码timing/spring值独立比对通过，见[motion-values-validation](../evidence/motion-values-validation.json)。
- 新增页面设计规则、Android断点600/840dp及高度480/900dp、窗口/折叠/输入/缩放与状态保留矩阵；没有用插件宫格列数代替系统多窗格规范。
- 原创离线动效布局实验已验证进入50%/退出反向/重入/减少动态/焦点恢复；320/599/600/839/840内容宽边界、1440/380/320视口，末项不被固定页脚遮挡、无溢出/脚本错误/外网请求。主线程另查看总体与50%截图。报告见[motion-lab-report](../evidence/motion-lab-report.json)。弹簧只展示原参数，没有声称Web复刻系统动画。
- 官方系统资料按领域覆盖表登记：小部件/超级岛/触觉/权限/无障碍/暗色/大屏；缺失完整材质、系统图标/字体/弹簧和联盟全文时保留gap，不给全覆盖百分比。

- 第二阶段独立只读评审通过：官方600/840dp、480/900dp与280–600dp窗格建议、PageLayout/SubpageLayout页脚、来源family与许可均逐项复核；没有将Android分级扩大成Windows认证要求。

- 组件目录逐项追踪根入口69个导出、50个子入口76条声明及5个default别名；3个未定义运行目标保留明确状态。目录完整指公开入口覆盖，不代表69项运行验收。
