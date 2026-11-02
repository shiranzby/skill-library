# 来源、版本和研究边界

核查日期2026-11-02。用户提供样本`com.xiaomi.smarthome`版本11.8.707/110817071，minSdk24、targetSdk36，239364085字节，SHA256 `60faf083a7f1874423b77d034d2fbd11ff7f97aafeb656f35333dbd5e498ac28`。研究不运行APK、不登录/写设备。通用技能不保存用户设备ID、会话或当前项目的已实现清单。

## 官方平台与用户资料

| 来源 | 核查用途与范围 |
| --- | --- |
| [基础配置](https://iot.mi.com/v2/new/doc/configuration/configuration) | 产品配网路线、共享、强弱绑定、离线行为；按产品当前配置，不是统一算法 |
| [自动化配置](https://iot.mi.com/v2/new/doc/configuration/advance-configure/automation) | T/C/A、能力数据1.0/2.0、版本门槛、固件和本地支持条件 |
| [扩展程序自动化](https://iot.mi.com/v2/new/doc/plugin/other/automation-develop) | 属性边缘触发、设备条件/动作、插件入口与只允许修改的payload字段 |
| [米家使用手册：接入/添加](https://ics-resources.xiaomi.com/ics-resources/articles/60bf175420a523e5ed34b3f3.html) | 用户添加设备路径；历史手册按实际版本复核 |
| [米家使用手册：概览](https://cdn.cnbj1.fds.api.mi-img.com/ics-resources/articles/60becc9920a523e5ed348ead.html) | 家庭、共享、场景、网关等功能目录；不据此判具体型号 |
| [智能多模网关帮助](https://home.mi.com/views/article.html?articleId=32411318000000001) | 2019时期产品帮助：云端依据设备/网关连接关系判断执行位置；不能扩大成每代网关都同一合同 |
| [官方插件SDK](https://github.com/MiEcosystem/miot-plugin-sdk/tree/a48234baf2f3e7faba09c6c7bd18efe7197841bf) | 固定公开版本的API/宿主说明；与内置10118实现分开 |
| [官方HA文档](https://github.com/XiaoMi/ha_xiaomi_home/blob/main/doc/README_zh.md) | 研究已有设备导入、授权、消息能力；不是所有首次配网能力已实现的证明，复制前核当前许可 |

动态IoT页面可只返回JS壳，本次读取其公开加载的CDN正文，未访问开发者账号。官方资料中举例型号、ID和值仅用于讲解，不当独立客户端通用参数。

公开Markdown当日指纹：

- `plugin/other/automation-develop`：SHA256 `5d6417dbd8dfe7dcea4b93f2869663a2f919828d2904b6732f5203c011d6e506`。
- `configuration/advance-configure/automation`：SHA256 `c04422b23692e9716ecbec0fa99005f3fea061991cd374f000ed6e73014f770a`。

这些是读取字节的版本证据，不在本包全文分发官方手册。平台当日开放说明按原文日期保存；之后变更需重新核查。

## APK静态分析

原条目`assets/plugin_rn_sdk/sdk.bundle`，13071946字节，SHA256 `2e210a8c0bb35039be8f01192d45b1059455fd3c352ffacf8e02a278714c6c72`。两处SDK版本字符串1.1.18/1.11.8，API level同为10118。

- `miot-sdk/service/spec.js`：21850起核心读/写/动作；`device/WifiDevice.js`：58820起云/LAN调用、58932起订阅。
- `service/scene.js`：2617–3129；`service/sceneV2.js`：80790–81990；新旧对象/端点分别保留。
- `host/ui.js`与`device/BasicDevice.js`含添加/共享/设置等宿主入口；方法存在不表示已恢复wire协议。
- 通过REA6.8.0 + jadx-headless-mcp0.7.1定向查询发现/配网类与`ChooseDeviceActivity.onScan`等。`SmartConfigStep.Step`包含多路线，仅作静态声明；类清单不提供完整配网密钥交换合同。

机器调用索引由acorn8.19.0读取上述原bundle，不eval/require目标。**699个直接bridge调用点，171条静态endpoint**；计算属性、别名、动态拼接、原生内部和服务端未包括。`lexicalFunction`是近邻具名函数，可能是编译生成名，不保证是公开SDK方法。来源变化后重新提取，不覆盖旧样本证据。

## 许可与边界

公开SDK根未找到整体LICENSE；不能以组件包的MIT元数据扩大到App、字体、图标、身份或云API。官方HA及其他云/媒体项目需按实际许可和接口身份条件复用，先核再移植。HyperOS设计侧的MiSans/官方素材边界见其[sources](../../HyperOS/references/sources.md)。

本包提供原创研究与事实定位，不分发原APK、反编译完整代码、官方图像/字体、私有登录凭据或用户账号数据。静态证据不等于运行验证；现有项目设备结果需单独附型号/固件/地区/持续时间，不能归到本研究名下。
