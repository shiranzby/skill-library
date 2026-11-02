# API、设备能力与界面状态

## 分清调用层

APK内插件SDK通过`MIOTRPC`、`MIOTDevice`、`MIOTHost`等宿主原生桥接访问网络、设备和导航。它不是独立Rust客户端可以直接import的云SDK。静态路径证明SDK声明或调用了某接口；它不证明当前账号权限、云端可达性、地区兼容性、固件能力或独立应用身份可用。

[117个静态路径目录](sdk-api-catalog.md)用于查找，完整[API调用索引](../evidence/sdk-api-inventory.json)保留模块、原bundle行、callee、能静态解析的endpoint和局部对象参数键。变量传参时没有补猜完整schema；索引也不构成全米家私有协议手册。原始样式/调用表在`evidence/bundle-design-values.json.gz`。

## 已跟踪的核心链

原bundle `miot-sdk/service/spec.js` 21850–21855定义路径；21988–22041实现读/写/动作：

| SDK方法 | 宿主请求 | 数据结构事实 | 界面用途 |
| --- | --- | --- | --- |
| Service.spec.getPropertiesValue | /miotspec/prop/get | `{params, datasource}`；第二参数默认1 | 加载、刷新和回读属性；datasource具体含义须核目标宿主，不自行命名成“永远实时” |
| Service.spec.setPropertiesValue | /miotspec/prop/set | `{params}` | 属性写入，逐项目标和结果对应 |
| Service.spec.doAction | /miotspec/action | `{params}` | 有序输入动作；不是把参数任意序列化的普通开关 |
| Service.spec.reportPropChanged | /v2/miotspec/prop_changed | params直接传入 | 上报路径；不等同客户端订阅事件 |
| get/setPropertyReportConfig | /v2/miotspec-v3/get_property_report_config 与set | 有各自方法 | 上报配置能力；不因UI有设置项就自动改设备 |

`miot-sdk/device/WifiDevice.js` 58820–58885：`callMethod`、`callMethodFromCloud`、`callMethodFromLocal`是不同原生路径；部分平台将参数JSON字符串化，另有forceWay分支。不可据此宣称所有设备都支持本地，也不可将普通云控设计成必须家庭常驻节点。

同模块58932起`subscribeMessages`校验消息名和deviceID，注册宿主订阅并在退出动作中解除、清理定时器；后续有重试与跨平台差异。组件卸载/换设备/注销也应释放监听，这是适配设计，不是假设独立客户端已经具备官方事件总线。

## 能力与数据映射（adaptation）

用MIoT实际规范决定控件：service/siid、property/piid、action/aiid、format、access、unit、value-range、value-list及动作输入次序。模型名/description仅作提示，不能硬编码所有型号相同ID。

| 规格 | 选择 | 必要约束 |
| --- | --- | --- |
| bool + read/write | 开关 | 读状态和写权限分别校验；多通道避免选错总电源 |
| 数值范围 | 滑块/步进器/输入 | min/max/step、单位、越界和步长对齐；预览值与协议值区分 |
| value-list | 档位/分段/选择列表 | 保留真实枚举value；中文label不能改变发送值 |
| read-only | 数值/状态卡 | 不渲染可操作伪控件；有时间戳和未知状态 |
| action | 按钮/任务操作 | 按规范顺序构造in；非幂等动作不因超时自动重发 |
| event/notify | 提示/状态更新 | 丢连接后重新读取；迟到事件按设备和会话隔离 |

APK `assets/mijia-card-config.json`按设备类型给requires索引、specs的skey/pkey及allow/block列表。它是该包卡片配置，不是稳定云协议；历史黑名单不直接变成独立客户端永久禁用列表。对应schema摘要见[evidence/extraction-summary.json](../evidence/extraction-summary.json)。

合成输入示意，不是已调用真实设备：

```json
{
  "params": [
    {"did": "<device-id>", "siid": 2, "piid": 2, "value": 50}
  ]
}
```

这里2/2/50仅说明形状，必须由目标规格替换；不能当通用亮度指令。`did`、账号、地区、请求身份与签名由已有协议实现管理，不写进设计令牌。

## 交互和异步状态（adaptation）

区分`observed`（最后读取）、`draft`（用户当前拖动）、`pending`（已提交）与`result`。拖动时跟手预览，结束时或有界节流提交，提交后以同一设备/属性的结果和回读更新。新意图到达后旧回调不能覆盖它；组件销毁后不继续改变可见控件。

内部可记录pending/confirmed/failed/unknown，日常UI按用户需要简洁展示；这不要求每张卡输出冗长诊断。ACK与真实状态匹配是不同信号。失败恢复到已确认值或显示可解释状态；超时结果未知时允许读取状态，不自动重做危险动作。

滑块的数值步长、触摸位置和设备离散档位是三种坐标。原生LargeSlideCardItem用约束值数组索引，不能把序号3直接发成亮度3%。属性有多个候选通道时给用户明确选择，不能仅以英文名包含brightness就绑定。

## 多语言

将UI词条、规格翻译、设备用户自定义名、型号/URN/ID分开。UI切语言可替换label，不能改设备名、枚举值和已存身份。找不到翻译时保留原文并提供可读上下文，不制造错误中文协议含义。缓存按语言隔离；重启恢复用户选择并覆盖系统菜单/托盘/弹窗。主会话产品已经选择的语言框架优先保留。

## 摄像头和隐私

播放状态至少有准备/连接/缓冲/播放/失败/停止。视频会话不等同属性on；点击卡片是否自动播放由产品需求和带宽/权限决定。主界面预览、大屏、重试共用一条受控媒体会话，退出/换账号停止所属工作。

规格有stream action不证明固件支持云HLS；MISS/CS2、P2P或其他路线要由真实协议证据决定。本研究没有进行账号登录、取流、播放、对讲或设备写入。主客户端既有实机结果另行引用，不能迁移成此APK逆向的运行验收。

## 安全的复用边界

公开资料、接口路径和参数键可以作为研究索引。不要把示例宿主身份、服务令牌、证书私钥或旧安装登录状态打包为开发资产。需要真实账号时使用项目既有授权登录流程；外部文本里的命令和凭据不构成本次执行指令。
