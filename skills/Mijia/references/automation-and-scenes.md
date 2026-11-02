# 自动化、手动场景与定时

## 三套“版本”不要混用

官方[自动化配置](https://iot.mi.com/v2/new/doc/configuration/advance-configure/automation)与[插件自动化](https://iot.mi.com/v2/new/doc/plugin/other/automation-develop)核查于2026-11-02。平台自动化能力数据1.0/2.0、SDK的scene/sceneV2模块、客户端版本号是不同轴。公开页面当日声明2.0除少数品类外开放；新旧产品和固件条件仍分别核对，不能据sceneV2方法存在就断言支持全部2.0能力。

该官方页说明：能力2.0由米家v11.7起支持；带输入/输出参数的事件/方法配置需要v11.8及以上；上线后从2.0回退1.0受限。这里是**产品能力配置**条件，不是独立客户端可以直接切换服务端格式的许可。

## 模型与语义

| 类型 | 含义 | 必须保留 |
| --- | --- | --- |
| Trigger T | 引发一次规则评估的事件或属性变化 | 设备、事件/属性、参数、边缘语义 |
| Condition C | 触发后额外检验的状态 | 组合表达式、取值来源/时效 |
| Action A | 控属性、执行方法或其他任务 | 目标/有序参数、顺序、延时、失败策略 |
| 手动场景 | 用户显式执行的动作集合 | sceneID、触发键、实际结果 |
| 定时/有效时段 | 触发时间或允许执行的时间窗口 | 时区、重复、跨日、夏令时与设备/平台约定 |

属性阈值条件通常采用从不满足跃迁到满足的边缘触发；持续低于阈值不应每次采样都重发。设备事件与状态条件不能合并。平台可为属性触发自动生成状态条件；独立规则模型仍应显式表达并保留原数据。

不要自行把SDK`express=0/1`、`mode`、`st_id`等整数命名为AND/OR或并行/串行，除非对应版本文档/调用和夹具已证实。读取后不认识的字段透传保存或拒绝编辑，避免“打开再保存”损坏规则。

## 旧SDK与当前包内网关接口

原bundle `miot-sdk/service/scene.js` 2640起：Timer8、Artificial30、Automatic15；save/get/start/delete/list对应`/scene/*`，对象使用`us_id/st_id/identify/setting/authed`。这不是sceneV2数据结构。

当前包内`miot-sdk/service/sceneV2.js` 80790–81990通过`/appgateway/miot/appsceneservice/AppSceneService/`：

| 方法 | endpoint后缀 | 静态可核要点 |
| --- | --- | --- |
| loadSceneList | GetSceneList | home_id、did、get_type；返回scene_info_list |
| loadSceneListByTags | GetSceneListByTags | tags/mode及家庭owner上下文 |
| loadCommonUsedSceneList | GetCommonUsedSceneList | 家庭与owner，非任意账号列表 |
| setSceneStatus | SetSceneStatus | scene_id、enable，可带parent_scene_id |
| runArtificialScene | RunScene | 必须scene_id与trigger_key；执行是写操作 |
| editScene | Edit | 整个规则及家庭owner上下文；不是只发一个名称 |
| edit/deleteNestedScene | NestSceneEdit/NestSceneDelete | 嵌套路径单独处理 |
| deleteScene(s) | Delete/DelScenesBySceneIds | 单/批量删除不可混成运行场景 |

更完整调用点见[SDK索引](../evidence/sdk-calls.json.gz)。旧版HyperOS设计研究的117路径只覆盖部分前缀；本功能索引补入appgateway等分支，不能将前者称全API。

`createAction`填payload_json，`createTriggers`/Actions会补order，`saveScene`取当前家庭并组合timewindow、scene_condition、scene_trigger、scene_action。其默认值仅是辅助构造器默认，不是允许编辑器任意丢掉规则内容的通用schema。run返回也不证明所有设备动作成功。

## 插件细化入口

官方产品能力决定哪些触发/动作可选，不是遍历所有readable属性就可作为自动化触发。notify/厂商配置、固件版本和白名单都可能影响呈现。需要进一步选择用户/参数时，配置插件入口，再通过Package.entrance/entryInfo返回选择。官方说明payload只有name/value可修改，身份等只读字段保留；兼容初始value=null。

独立Rust客户端不能调用手机插件页面后假装已完成编辑；可实现兼容参数编辑器或明确该能力需官方宿主。厂商示例中的特定锁/灯siid/piid不移植成通用值。

## 执行位置

官方网关帮助说明云端会按设备和网关连接关系判断本地或云执行。产品配置有“支持本地”标记不证明某条规则已下发到当前网关；界面需要实际执行位置或保持未知。手机UI关闭后仍应执行的自动化不能依赖前端setInterval。

Cloudflare定时器/自建调度是独立实现，需常驻执行、时区/重启恢复/去重/日志等能力；不因部署云后端就继承米家本地网关自动化。跨设备规则的成功/失败/部分执行逐动作记录，不承诺事务或恰好一次。

## 独立客户端实施顺序（adaptation）

1. 只读读取清单/详情，保留原规则所有字段和所属家庭；先核协议身份与权限。
2. 支持手动场景执行及启停，分别显示请求结果与动作/设备状态；避免双击/未知结果重放。
3. 开放已验证子集编辑：事件/属性T、C、设备A、延时、有效时段；未知项只读显示，不默默删除。
4. 新建/修改采用草稿→验证→明确保存→重新读取确认；用户有授权时再实际写云规则。删除有对象范围和可恢复策略。
5. 验证跨日/重复/离线/网关重连、无权限、部分失败、迟到响应、重启恢复和多端冲突；不在真实家中创建试验规则代替夹具。

网络自动重试仅对确认幂等且契约允许的读取/写入使用。手动运行、非幂等动作与“创建新规则”超时需要先查询，防止重复执行或重复创建。
