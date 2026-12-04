# 服务端错误日志处理：验收经验档案

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-11-04）：阶段进行中：13 passed / 28 blocked / 2 pending，保留partialExecution；普通PvE首杀1→39及正常治疗已取证，PATH/MAP目标分支未通过；新轮保留数据续验

| 字段 | 内容 |
|---|---|
| featureId | k1-server-error-handling |
| 名称 / 别名 | 服务端错误日志整理、error 日志降噪、自动使用资产错误分类、邮件 sender、GetPathsV2 |
| 关联需求 / 分支 | NK-10757 / dev，600 版本日 600-18；实现回归，不替代产品规则确认 |
| 档案更新时间 | 2026-11-04，Asia/Shanghai；进行中的阶段交接 |
| 最近实际验证 | S1 阶段台账 13 passed / 28 blocked / 2 pending；blocked 中保留 partialExecution。普通 PvE 首杀1→39及正常治疗有真实证据；S6保留数据续验，PATH/MAP目标分支仍未通过 |
| 维护源 / 在线地址 | 本档案；无独立在线维护源 |

## 再次验收先看

这是一份进行中的经验记录，不是本轮完整或最终验收结论。先读 S1 的冻结 action/safety 和当前 state，再读具体分支的 partialExecution；“blocked”不代表未执行，也不能把局部成功扩成整项通过。13/28/2 仅为本次交接截面，不自动覆盖后续台账。

必须分别证明正常业务触发、回包/通知、资产或实体变化，以及同一时间窗内的目标日志等级、错误码和计数。未命中目标条件时，普通成功回包和“没有 Error”只能作为对照。复验须重新绑定本人身份、独占实例和许可；共享 Skill 不保存本轮 PID/SID、实体、邮件、订单、令牌或固定许可。

配置唯一来源是正式 `.xlsx`。按 config-table-editor 查询 root/custom 分支，使用正式导出/导入链；生成文件只能作为导入结果的次级证据。禁止为命中错误而修改生成配置、时间、共享 Match、退款惩罚、迁服或故障状态。

## 预检后文档确认标记（documentBaseline）

| 字段 | 内容 |
|---|---|
| status | needs_review |
| source | NK-10757「快速任务：线上error日志问题整理」，S1/runtime/600-18/source.json；实际来源内容以该快照为准 |
| confirmedVersion | 未确认 |
| confirmedAt / precheckRunId | 未确认；定位批次 k1-600-round-20261103-2128-600-18 |
| currentVersion / checkedAt | 40b11e14544d49067f08b8b6a627cf3fab1261871d278fd1df2df8fe96028fb2 / 2026-11-04T12:31:05.318106+08:00，沿用已保存的实际读取记录 |
| evidence | S1/runtime/600-18/plan.json、source.json；S1/server-cases/server-scenarios.json |
| reason / nextAction | 原单未提供完整产品规则或关联需求；按标题及具体实现改动冻结实现回归，不把实现当作产品确认。再次验收先读原单；有新增规则时只重对齐受影响分支 |

## 来源与版本

以下 S1 是本机私有证据目录 `C:/Project/FunctionPreview/.tmp/k1-600-round-20261103-2128`，不随 Skill 分发；不可访问时当前可复用性待复核，不以摘要代替原回执。

| 来源ID | 日期 / 批次 | 需求版本 / 三端版本 | 文件或文档定位 | 验证层级 / 可访问情况 |
|---|---|---|---|---|
| S1 | 2026-11-04 / 600-18，进行中 | 标题级 documentBaseline 见上表；实际运行身份和版本见私有台账 | runtime/600-18/plan.json、state.json、source.json；冻结基线按 plan 引用定位；server-cases/ | 本机可读；13/28/2 为阶段快照，含局部证据 |
| S2 | 2026-11-04 / 冻结源码核对 | server 1deeaf9332bf677094853e9c2a798c3bb8acb20f；config ebdfe05f07745d86184fe5a6f7af3c3dd0cdf178；manifest client 90abb924cd5a32ed20b1de5e5d7a5cfbdaa2dd3c，运行实际客户端另核 | S1/manifest.json；config-evidence/pve-frozen-*.txt；正式 workbook 导出在 skill-source/.tmp/config-evidence/ | 静态核对，不能自动代表当前运行版本 |
| S3 | 2026-11-04 / 正式资产上限 | 同 S2 config | server-cases/asset-cap-readonly/minimum-cap-fixtures.json、reachability.json；runtime/600-18/state.json 的 ASSET01/02/03 及各日志引用 | 资产回包、库存、派生值与 DEBUG/Error 实际证据；部分整项仍 blocked |
| S4 | 2026-11-04 / 正常 PvE 阶段 | 同 S2 来源；运行每级回执另带实际身份 | runtime/600-18/pve-ladder-20261104-151138-level-*-completed.json 与 pve-ladder-20261104-152142-level-*-completed.json；config-evidence/600-18-pve-formal-ground-truth.json、600-18-pve-runtime-handoff.md | 此次仅收录实际首杀 1→16；16 的 consecutive16、cap17、Defender/full 已回读；PATH/MAP 未通过 |
| S5 | 2026-11-04 / 日志路由和自然 sender | 实际进程/活动前置见私有记录 | server-cases/chat-actual-routing.md、chat-actual-runtime.json；runtime/600-18/state.json 的 MAIL02.partialExecution | 集成日志路由已核；sender 只覆盖 GM 前置后的真实发送链，不等于自然业务起因 |

## 需求、代码与配置入口

| entryId | 入口 / 线索 | 用途及下次核对动作 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| EH-SRC-01 | 登录实际 effectiveServerID → InitCfgInfo / GetCfgAssetPathInfo → ServerGroup | 先查实际服务器映射再查 root/custom；分支表选择不等于把 root/custom 同 ID 行相加。分别核正式源、导入结果、运行加载 | 已验证：配置定位方法；每轮环境重核 | 2026-11-04 / S1、S2 |
| EH-SRC-02 | Item.xlsx、Recover.xlsx；自动使用与 Legacy 分派；GetAssetMeta / meta.Limit | 同时核 Category、Imme_use、MaxUse/MaxGet/MaxOwn、effect、目标 Recover.AlloweOver。真正检查由资产 typ/ID 的 metadata.Limit 决定，不能只看源道具上限；错误码能否从该分派返回先查源码 | 已验证：静态与部分运行；不能把所有枚举错误都当可达场景 | 2026-11-04 / S2、S3 |
| EH-SRC-03 | NPC 初始化/被动参战；NewNpcTroop、joinBattlePassive、SetLevel、ResetBattle | 预战 NpcTroop.combatPower 可能仍是初始化最低等级值；动态参战按实际有效等级重置。对照正式 NpcTroopPower.BeginNum 与实际己队损失，不因显示相同就推断 GM 固定覆盖 | 已验证：源码及等级2/3/4真实损失12000/15000/18000 | 2026-11-04 / S2、S4 |
| EH-SRC-04 | Battle NormalAttack000 / damage_core；Config battle_damage_ratio | 正式系数0.02、BattleTick1000ms；不能把对撞守恒误读成每轮必定整军相消。高等级可能多 tick，需实际观察；不据 UI 战力预判目标竞争已可达 | 已验证：静态；高等级多 tick 尚待运行 | 2026-11-04 / S2、S4 |
| EH-SRC-05 | ActAttackFindPath → GetPathsV2；原 ctx.Target 与 fresh curTarget | 两种 MapKind 都可能走 GetPathsV2。证明原目标和当前目标、请求/路径结果及目标日志属于同一真实链；普通出兵/召回走过寻路不等于命中 defer 目标改变分支 | 已验证：源码；PATH01 运行目标仍待命中 | 2026-11-04 / S2、S4 |

## 环境与前置准备

| entryId | 条件 / 准备方法 | 完成信号及副作用 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| EH-ENV-01 | 私有台账核本人 PID/SID、独占客户端/服务、活动、当前队列及正式配置分支 | 绑定允许目标、数量和窗口；共享依赖需要单独许可。不能继承本档案历史许可或跨服代换 | 已验证：流程；每轮重核 | 2026-11-04 / S1 |
| EH-ENV-02 | 原始协议长整数以十进制字符串保存；Unity 桥只返回 primitive 投影或显式 JSON 字符串 | 不返回 raw protobuf/混合匿名嵌套；否则桥可能 fallback ToString，数组看似为空却无值。持久库与内存分别读，不能用初次未落库判失败 | 已验证：桥及自然落库对照 | 2026-11-04 / S1、S3 |
| EH-ENV-03 | 日志先核实际 app/source/level/time metadata | 集成 chat 在 GS app 的实际路由；按时间、本人、具体方法/错误码读取最小字段，不打印聊天正文、整角色文档或凭据。旧 Error 和探针产生错误另标来源 | 已验证：当前路由；下次重新发现 | 2026-11-04 / S5 |
| EH-ENV-04 | Mongo 工具先核真实 schema/服务端能力 | 某 aggregate 接口声明 string[] 但服务端要求 object，实际 TypeMismatch；不反复试同一错误形状。优先投影；不支持投影时内部解析并只输出白名单字段，不整 doc 展示 | 已验证：本轮接口失败边界 | 2026-11-04 / S1 |
| EH-ENV-05 | 冻结 safety 逐项读；确认 GM 注册和命令影响范围 | 不为本轮造退款惩罚，不造共享 Match/时钟/故障/迁服，不发 cfg0 冒充 Quest 真业务。不能仅缺初始前置就判阻塞；先评估本人正常旅程和许可内 GM | 已验证：本轮安全边界；不授予未来写权限 | 2026-11-04 / S1 |

## 操作方法与结果判断

| entryId | 前置 / 入口 / 参数 | 完成信号 / 异常处理 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| EH-OP-01 | 正常本人单封邮件领取触发 Imme_use | 外层邮件 Ack0 不能证明内部自动使用成功，通常没有独立 UseItemAck。核 AssetsNtf/库存、派生资产/英雄/景观、count/usedCount/isAsync/错误码和精确日志等级；失败的源道具可能保留 | 已验证：多类自动使用；不扩成 ASSET 整项通过 | 2026-11-04 / S3 |
| EH-OP-02 | 正式3120007×51；正式3120010×3，均正常领取 | 前者 MaxUse50 → DEBUG AssetMaxUse used0，库存保留51；后者每个派生 recover11171013×10、目标 MaxGet20 → DEBUG AssetMaxGet used0，库存保留3。目标 Recover 前后0；不可只看源 Item.MaxGet 判断派生上限 | 已验证：Ack/库存/派生值/DEBUG；ASSET01 的其它分支仍 blocked | 2026-11-04 / S3 |
| EH-OP-03 | Legacy 正式100110001×10000 正常领取 | AssetMaxUse/used0；源卡10000保留，egg/eggseq0；自然落库后持久值10000。10000 是卡数量，不是10000颗蛋；初次 Mongo0 是保存延迟。不得拆领或用负资产“恢复”抹证据 | 已验证：真实 Ack、库存、DEBUG 及自然落库；其它 Legacy 错误仅按分派可达性判断 | 2026-11-04 / S3 |
| EH-OP-04 | 正常重复景观与 Legacy 已得即用对照 | 景观同批两份只用一份、剩一份；Legacy5020000×2 实得英雄457且剩卡1，即使日志文字含 faild Success 也要以 count2/used1 和状态解释。新景观21100001×1 消耗完并新增景观2，是全量同步成功对照，精确失败日志0 | 已验证：同步业务结果；异步分支仍缺合法自动使用样本 | 2026-11-04 / S3 |
| EH-OP-05 | 无 CrystalBuilding 时正常领取100100129×1 | 外层 Ack0，内层 KVKNoOpen/used0 仍为 Error；道具保留1、水晶0、前后都无建筑。预期降级与必须保留 Error 的非白名单错误分开断言 | 已验证：ASSET03；未做报名、初始化建筑或共享活动变更 | 2026-11-04 / S3 |
| EH-OP-06 | 无征服活动时正常领取10952802×1 | DEBUG ExpeditionNotOpen、used0，卡保留；活动/Morale不变。仅此子支局部覆盖，不能替代全部通用资产错误 | 已验证：局部；保留在 blocked.partialExecution | 2026-11-04 / S3 |
| EH-OP-07 | Luminary 先只读实际 ActvCfgId，必须非0且为本人合法活动；再评估注册 GM 前置 | 避免 fallback 改全服活动。本人 GM 前置可后续走真实 PendPlayerMail→sender tick→SendMail2→邮件/奖励读回；这证明 sender 链，不能声称自然光明战斗完成，冻结 action 要求自然起因时仍 partial | 已验证：GM 前置后的真实 sender；自然 MAIL02 尚未闭环 | 2026-11-04 / S5 |
| EH-OP-08 | 正常世界入口、LSearch UI 初始化、正常普通 NPC 搜索 | 旧 SearchItem.UnLock=false/MaxLevel0 不足判锁；走公开正常初始化和 TrySearch，以真实 SearchAck 和允许等级为准。UI等级与 rawLevel+trainLevel 区分；普通 NPC 首杀可推进 consecutive/cap，MailNpc 排除不等于 cap 不推进 | 已验证：首杀1→16逐级 cap+1；每次实际 SearchAck/实体/死亡/返城/full | 2026-11-04 / S4 |
| EH-OP-09 | 逐级普通 PvE 每轮只绑定一次本人队列和该 SearchAck 的普通 NPC | 核 owner/class/正式等级/安全战力、AP，再公开 NewTroop；Ack0→实际己队实体→NPCDel/首杀增加→本人 Defender/noTroops/full，方可下一轮。错误/超时/stopfile停，先回读未知结果；固定审过模板哈希，不运行动态改写输入 | 已验证：1→16控制链；更高等级、最终目标竞争尚待验证 | 2026-11-04 / S4 |
| EH-OP-10 | 实际自己出兵通知到达后，一次性普通 RequestRecallMarch | 只绑定本人实体及准确 NPC，不伪造回调/速度。低级 NPC 在约2秒死亡；已观察一次召回 Ack0 仍未脱离近战，NPC死亡后无追击，第二队未发。因此不能写 PATH defer pass 或 NPC 追击通过 | 已验证：正常召回及未命中边界 | 2026-11-04 / S4 |
| EH-OP-11 | 本人 AP 不足时先查 Recover11171002 与已注册个人 addasset；只补本轮最小差额 | 正式自然/MaxOwn200，普通出兵 AP 成本按当前源码/配置核。GM 可能空 CmdResult，不能以空字符串认定成功；需实时 AssetsNtf/库存/AP 前后闭环。保存自然恢复和 BI/消耗副作用，不改时钟或直接 setPower | 已验证：逐级运行已有最小本人补充记录；各轮数量/许可不外推 | 2026-11-04 / S2、S4 |
| EH-OP-12 | 正常治疗 UIHeroPowerRecover / HeroPowerRecoverMgr.OpenHeroRecoverPanel；公开 SendRePowerItemAllReq | 正式 item_heal21115000/1/2/3/4 时长60/300/1800/3600/10800秒；仅本人在城且非战斗队列，核剩余秒和最小数量。Ack0+LineupsNtf/current=max+库存成本/余时退款闭环；源码检查两阶段条件和扣资产，可能退整档余时并写BI。不能用 reduce_power/setPower 代替治疗 | 待验证：入口/成本链已源码核验，本阶段未执行治疗；缺真实 Ack/Ntf/库存闭环 | 2026-11-04 / S2、S4 |

## 界面改动与三语验收

本轮冻结范围为服务端错误分类和日志回归，未见本项新增面向玩家的文案/布局，三语判定为“不需要”，依据是目标改动及日志链；借用现有地图、邮件、治疗 UI 不自动扩成该 UI 三语验收。若后续需求/代码增加提示、按钮或可见错误文案，重新核影响面并按英、俄、阿选择完整或定向检查。此处没有三语运行通过结论。

## 反馈文档与字段准备

私有反馈来源、在线状态及附件由主协调维护，真实地址与字段映射留 S1；本档案不复制私有链接，也不新增在线来源。本阶段仅本地经验回写，不更新正式 plan/state，不发布业务完成结论。

## 结果归档与过程文件清理

S1 仍有地图实际执行、局部补验和机器引用，原始回执、观察器记录、日志和绑定执行副本全部保留；本次删除过程文件0。以后按实际报告稳定附件迁移并回读后再清理，当前不以本摘要作为清理理由。

## 历史问题、易漏场景与失效经验

| entryId | 现象 / 易漏场景 | 结论边界 / 下次动作 / 替代条目 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| EH-GAP-01 | PATH01/MAP01 仍 pending；普通出生死亡不是重复 AddUnit，正常寻路不是原目标丢失 | 继续本人普通 PvE，必须真实命中目标竞争/重复实体条件并取目标日志；不得伪造实体、内部回调或故障。高等级、预置第二队只属后续方案，不写已发生 | 待验证：运行中 | 2026-11-04 / S1、S4 |
| EH-GAP-02 | 交换弱英雄仍约80m底盘，低级 NPC 仍短战斗 | 已正常换阵/恢复，原两队英雄、current/max/power、Defender及附属位均回读恢复；不反复随机换阵。优先核真实战斗系数、正常可搜 cap 与恢复成本 | 已验证：该方法未解决时窗；不是业务失败 | 2026-11-04 / S4 |
| EH-GAP-03 | GetNpcTroopPowerByLevel 正常等级返回 false | 该 helper 的 true 表示超过最高行时外推，不是普通等级读取成功标记。产品正常 fallback 查配置；必须核 row.Level 等于实际等级，避免 fallback最高行。先前额外 guard 停在业务请求前，不记作产品出兵失败 | 已验证：源码与原 guard 停止位置 | 2026-11-04 / S2、S4 |
| EH-GAP-04 | ASSET01 的 MaxOwn、其它 Legacy 错误；ASSET02 异步；MAIL02 自然起因仍有缺口 | 逐分派核可达性与合法样本；近上限截断成功/外层 Add 拒绝不等于 UseItem 错误。未触发分支保留 blocked/partial，不改正式表造样本 | 待验证：未闭环分支 | 2026-11-04 / S1、S3、S5 |

## 可复用脚本

## S6续轮恢复增量（不是新通过）

S6=FunctionPreview/.tmp/k1-600-resume-20261104-2155/server-cases/predeploy-own-minimum.json、predeploy-own-path-map-log.json及runtime-handoff.md；前轮S1/runtime/600-18/pve-ladder-*-level-*-completed.json、final-chase-normal-resource-ready-20261104-155200.json为原始普通PvE/恢复证据。来源留本机，不随Skill分发。

|entryId|结论/方法|状态及适用边界|验证日期/来源/下次动作|
|---|---|---|---|
|EH-OP-13|普通合法首杀顺序推进到39，下一合法搜索cap40；以SearchAck、真实战斗死亡、首杀递增、正常返回、资源恢复分别判定|已验证：前置准备；不能当PATH失败defer或MAP重复AddUnit通过|2026-11-04/S1、S6；只正常重新搜当前合法目标，不再无目的磨等级|
|EH-OP-14|正向补必要AP/治疗道具后，以正常治疗Req/Ack、AssetNtf和full/noTroops回读取证；自然已恢复满血而未发治疗Req的片段单独记录|已验证：资源准备方法，不把补卡/自然回血当实际治疗，也不直接SetPower/回写业务状态|2026-11-04/S1资源控制器原回执；按真实请求与退款净额核账|
|EH-ENV-06|续轮部署前本人首杀39、两队Defender/受伤池0，旧搜索目标已不存在；精确本人实体窗口未捕获目标路径失败或重复单位日志|已验证：恢复断点与阴性对照，不是目标错误分支通过；存档旧troopid不等于活部队|2026-11-04/S6；登录后再读live部队，正常重搜并只尝试必要竞争场景|
|EH-SRC-06|原26个服务端改动文件在old1dee与newbf7d字节相同；新正式VersionRewardSource/Recover精确物化后，3条Recover、17关键Item、5奖励基底/26派生道具和82即时使用条目关键分派/上限均一致|已验证：静态适用性；不自动代表新角色库存、活动状态或新运行通过|2026-11-04/S6 config-cases/600-18-formal-source-minimum.json及applicability.md；恢复断点后复核真实加载与本人状态|

### 绑定脚本边界

暂无适合迁入共享 Skill 的无绑定脚本。本轮 Unity 探针、观察器、一次性召回、逐级控制器都含本轮身份/实体/宿主及许可边界，留 S1/config-evidence 和 runtime/600-18；不创建空 scripts 目录。未来提炼模板时须去除绑定、登记哈希/全部参数/副作用/停止清理并重新验证，不能把旧成功绑定到新模板。

## 更新记录

| 日期 / 批次 | entryId / scriptId | 新增、修订或失效原因 | 依据 / 未闭环事项 |
|---|---|---|---|
| 2026-11-04 / 600-18 阶段交接 | EH-SRC-01～05、EH-ENV-01～05、EH-OP-01～12、EH-GAP-01～04 | 新建稳定错误日志档案，保存跨分支配置、元数据、正式 cap、GM/自然 sender 边界、真实普通 PvE及源码治疗方法 | S1～S5；13 passed / 28 blocked / 2 pending，地图仍执行；仅收录首杀1→16；治疗和最终地图目标分支未写通过。无脚本迁移、无提交/推送 |
