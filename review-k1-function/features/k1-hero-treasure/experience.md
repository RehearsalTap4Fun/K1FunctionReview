# 英雄秘宝：验收经验档案

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-11-24）：602 Unity 门槛历史已留存。NK-10780 主案 v3.0.2 静态预检已记录，运行验收待修正后复验

| 字段 | 内容 |
|---|---|
| featureId | k1-hero-treasure |
| 名称 / 别名 | 英雄秘宝；秘宝、Treasure、HeroTreasure、TreasureRoot、UITreasureMain、Treasure_System_Unlock_Infom（不是「宝藏磨损度」k1-treasure-wear） |
| 关联需求 / 分支 | NK-10994（缺陷：新服纪事完成后英雄详情和背包不显示秘宝）/ client 修复 38d33514，dev 合并 4d8ae408；NK-10780 / dev_NK-10780（只读功能预检） |
| 档案更新时间 | 2026-11-24 Asia/Shanghai |
| 最近实际验证 | 2026-11-17 602 版本日 Unity 路径；client dev@b2af6843、server dev@de2bda47、config dev@0ab12feb；本人 2605 |
| 维护源 / 在线地址 | 当前本地文件 |

## 再次验收先看

- 秘宝入口（新版英雄详情右上角、背包「秘宝」页签）602 起看奖励版本 `VersionRewardMgr.currentVersion >= 1`，不再看纪事 1018。
- 新版英雄界面受开关 349 NewHeroUI 控制（dev 范围 2759-5000），本人 dev 服默认走旧版 `UIHeroUpgradeOld`，要先开开关再重登（见 HT-ENV-349）。
- NK-10780 的 v3.0.2 使用独立进阶和首角 Lv.20。乘胜、坚守按次无时限，本期随机箱走现有 KVK 商品 45/46。正式消费材料为 1100180 和 1100181。
- 历史结论不等于本轮结果。

## 预检后文档确认标记（documentBaseline）

| 字段 | 内容 |
|---|---|
| status | precheck_confirmed（预检后文档已确认） |
| source | [主案](https://alidocs.dingtalk.com/i/nodes/N7dx2rn0JbZx9q6xhNQpxmx1JMGjLRb3)、[界面规则](https://alidocs.dingtalk.com/i/nodes/QOG9lyrgJP3PO2BPFlvZZoR1VzN67Mw4) |
| confirmedVersion | v3.0.2 · 主案 SHA256 1e8f06043fe70962142ca4b9b67b517862577e434ae855c02539d14f2fb7ba7b · 界面规则 SHA256 3ce10b99789fd33b6074dbfdb02a6ce589f63d7eb8a5deb428ce8553b7b30cef |
| confirmedAt / precheckRunId | 2026-11-24，Asia/Shanghai / NK10780-STATIC-20261124 |
| currentVersion / checkedAt | 同 confirmedVersion / 2026-11-24T14:04:59+08:00 |
| evidence | [预检报告](C:/Project/FunctionPreview/reports/20261124-145006-nk-10780-e2a6b4df/summary.html)，四项本轮用户确认与钉钉回读，三端 client 48dc2a42b、server 43af551303、config c5d69dc68 |
| reason / nextAction | 功能验收前处理跨英雄换装。养成与重置正常拒绝按已核实错误码和提示验收，金额变化后仍成功的路径留待验证。运行时需补测冷却、集结成员战后结算及旧客户端。 |

## 来源与版本

| 来源ID | 日期 / 批次 | 需求版本 / 三端版本 | 文件或文档定位 | 验证层级 / 可访问情况 |
|---|---|---|---|---|
| V602-NK10994 | 2026-11-17 / v602-20261117-jiangzhenyu-AI | client b2af6843、server de2bda47、config 0ab12feb | 本地运行目录 `FunctionReview/.tmp/k1-v602-20261117/evidence/nk10994/report.md`（不随 Skill 分发） | Unity 路径运行；真机未覆盖 |
| NK10780-STATIC-20261124 | 2026-11-24 / 功能预检 | v3.0.2；client 48dc2a42b、server 43af551303、config c5d69dc68 | [静态报告](C:/Project/FunctionPreview/reports/20261124-145006-nk-10780-e2a6b4df/summary.html) | 静态复核。1 项阻断，7 项风险，4 项无法确认 |

## 需求、代码与配置入口

| entryId | 入口 / 线索 | 用途及下次核对动作 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| HT-GATE | 客户端 `HeroTreasureUnlock.cs`（解锁判断）、`UIHeroDetailWnd.cs`（Root/TreasureRoot 显隐）、`HeroTreasureBagPageReference.cs`（背包秘宝页签）；条件为奖励版本 ≥1 | 改秘宝入口时先看这三处是否用同一判断；旧版 `UIHeroUpgradeOld` 602 未改 | 已验证：dev 602 | 2026-11-17 V602-NK10994 |

## 环境与前置准备

| entryId | 条件 / 准备方法 | 完成信号及副作用 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| HT-ENV-349 | door `changeswitch <pid> 349 on` 后重登；测完 `changeswitch <pid> 349 off`（内存开关，下次登录生效） | 英雄列表进入 `UIHeroListNew` → `UIHeroDetailWnd` | 已验证：2605 | 2026-11-17 V602-NK10994 |
| HT-ENV-REWARDVER | door `setrewardver <ver>`：整服奖励版本，客户端实时收到 `RewardVersionNtf`；会把 RewardVerTs 写成当前时间，并触发配置重载和在线玩家礼包检查。测完改回原值 | 只在本人独占服使用，并记录留存的 RewardVerTs | 已验证：2605（原值 18） | 2026-11-17 V602-NK10994 |

## 操作方法与结果判断

| entryId | 前置 / 入口 / 参数 | 完成信号 / 异常处理 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| HT-OP-DETAIL | 新版英雄列表 → 任一英雄详情 → 右上角秘宝 2×2 格 | `Root/TreasureRoot` activeInHierarchy=True；点击打开 `UITreasureMain` | 已验证 | 2026-11-17 V602-NK10994 |
| HT-OP-BAG | 主界面右侧 `Scroll View/BagBtn/BagBtn/Button` → `UIShop`。注意右侧另一个 MergeShopBtn 是次元商店，不是背包 | 页签为 特殊/背包/秘宝；版本 0 时只有 特殊/背包 | 已验证 | 2026-11-17 V602-NK10994 |

## 界面改动与三语验收

NK-10994 只改入口显隐，没有新增或修改文案，多语言判定为「不需要」；不涉及 Gameplay HUD，ESC 不适用。

| 批次 / 构建版本 | 界面 / 状态 | 语言 | 设备 / 分辨率 | 显示观察 / 结论 | 截图 / 缺口与下一步 |
|---|---|---|---|---|---|
| v602 / b2af6843 | — | 不需要 | Unity Editor | 无文案改动 | — |

## 反馈文档与字段准备

版本日验收走 K1 版本日必进项表（602 页签），无单独反馈表。

## 结果归档与过程文件清理

| 批次 / 需求 | 已回读结果与附件的稳定位置 | 归档 / 清理清单 | 已删过程文件数量 | 保留依赖 / 缺口与下一步 | 核验时间 |
|---|---|---|---|---|---|
| v602 / NK-10994 | 在线表第 24 行「已完成」已回读；报告在本地运行目录 | 未清理 | 0 | 整轮未结束，运行目录保留 | 2026-11-17 |

## 历史问题、易漏场景与失效经验

| entryId | 现象 / 易漏场景 | 结论边界 / 下次动作 / 替代条目 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| HT-STUNT-603-ENV | 秘宝二期（特技秘宝）验收前置：随机箱道具 3320277（背包「特殊」页使用，一次可开多个，直接生成实例）；升级材料秘宝精粹 1100180、进阶材料星芒核心 1100181（常量 10135814/10135815 的 Effects 列，不看 Val）；GM `addstunt <pid> <600003~600012>`、`stuntlv`、`stuntpromote`、`liststunt`。第五槽只在新版英雄详情（开关 349）→ 秘宝 → FifthSlot。出征快照只取穿戴在编队主将身上的秘宝：先查 LineUpData 第 0 队主将 ModelId，再从「英雄→编队→点卡片」进该英雄详情装备（英雄详情左右箭头翻到指定英雄可能要上百次）。 | 已验证 | 2026-11-25 V603-秘宝二期 |
| HT-STUNT-603-REPORT | 打野战报「详情」里有「特技秘宝」段（名称/次数/总值）。救护（开战节点）打 1~2 级野怪必触发，适合证明战报；整队等追击节点在一回合清场时不出现。打野先用「搜索」找 1 级怪，否则 NewTroopAck=ErrCodeAtkTargetLevelNotEnough(7066)。 | 已验证 | 2026-11-25 V603-秘宝二期 |
| HT-STUNT-603-AUTOMATION | 进阶成功结果是模态弹窗，必须点 Result/Continue 再进阶；自动化在弹窗后面继续点「进阶」会排队多个结果弹窗、显示首次数据，属测试操作问题不是缺陷。 | 已验证 | 2026-11-25 V603-秘宝二期 |
| HT-STUNT-603-FINDINGS | 603 未通过点（供复验）：①随机箱 item_name/desc_3320277 母表缺；②TreasureStunt_Info_910003~910012 母表仅中文。11-25 14:05 复验：①中英已补、俄阿仍缺；②英俄阿均显示原始键（俄阿不再回退英文）。仍待确认：战报缺星角/回合、配置 10 件非 12 件、母表措辞「回复战力」与文档「伤兵回战」不同。 | 结论限 603 dev 2073948e/354802d3/1395ed99 | 2026-11-25 V603-秘宝二期 |
| HT-STUNT-RULE-LEVEL | **需求已调整（2026-11-25 用户确认）**：特技秘宝进阶效果不受等级重置影响；生效节点只取已进阶次数（gdconf.TreasureStuntActiveNode、mtreasurestunt.WornSnapshot、客户端 TreasureStuntGrowth.ActiveNode 均与等级无关），重置到 Lv.1 仍按已进阶节点生效属预期。原文档 v3.0.2 第 23/75/78/81 行「首角 Lv.20 生效、重置后用初始 0 星 0 角效果、效果旁说明恢复等级」已过时，原文尚未改写。 | 已确认 | 2026-11-25 V603-秘宝二期 |
| HT-I18N-MASTER-CHECK | Unity Editor 文案来自 Google Sheet 母表：`I18NBootStrap.LoadGoogleSheet` 每次进 Play 实时下载 CSV（`IsGoogleSheetI18N=True`，不读本地 tsv、无缓存），切语言后重进 Play 即为最新。可直接 GET 同一 URL（client `Assets/k1/Script/Logo/BootStrap/I18NBootStrap.cs` 的 fileId，gid=0，约 40MB，列名 ID/简体中文/英文/俄語/阿拉伯）按键核对各语言是否有值，再用界面截图确认。Jenkins tsv 是母表快照，可作为提示，不能替代 Unity 判定。 | 已验证 | 2026-11-25 V603-秘宝二期复验 |
| HT-BOX-ICON | 随机箱 3320277 图标看 ItemCfg `C_STR_standard_icon`（603 起 UI_Item_Props_Chest34）；`C_INT_icon=165000004`/`display_key=164000015` 是 87 个新道具共用的占位（英雄卡/金币图），只有 ItemServerDataWidget 会优先旧字段，背包 ItemNewWidget 与奖励预览 RewardItemUI 只用 StandardIcon。dataconfig 改图后要等客户端 Jenkins 导表提交（ItemCfg.tsv/.bytes）进 dev 才生效，Unity 需刷新/重启导入。复验：背包「特殊」页（中文格子顺序 x1 第 2 个是随机箱，阿语镜像后是第 1 个、计数文本为 1x），读格子 Image.sprite.name；战功商店预览 = 破碎大陆3（FracturedLands3 content 8502）`DeepUI.UIActivityFracturedLands3Reward`，活动中心无入口时可直接 ShowPanel 补证渲染。 | 已验证 | 2026-11-25 V603-49 |
| HT-OLD-UI | 本人 dev 服不在开关 349 范围内时，只能看到旧版英雄界面，容易误判「秘宝入口不显示」 | 先确认实际走的是哪套英雄界面 | 已验证 | 2026-11-17 V602-NK10994 |

## 可复用脚本

暂无。本轮探针（读 TreasureRoot、读背包页签）绑定了本人账号和运行目录。

## 更新记录

- 2026-11-24 录入 NK-10780 的文档确认标记、冻结版本和静态报告。既有 NK-10994 版本日实际结果继续保留。

| 日期 / 批次 | entryId / scriptId | 新增、修订或失效原因 | 依据 / 未闭环事项 |
|---|---|---|---|
| 2026-11-18 / v602-20261117-jiangzhenyu-AI | 全部 | 首次建档 | 真机路径未覆盖 |
| 2026-11-25 / v603-20261124-jiangzhenyu-AI | HT-STUNT-603-* | 新增秘宝二期环境、战报、自动化注意与未通过点 | 603 行 42 未通过；真机未覆盖；文档确认标记仍 needs_review（本轮未做预检确认） |
| 2026-11-25 / v603-20261124-jiangzhenyu-AI 复验 | HT-STUNT-603-FINDINGS、HT-STUNT-RULE-LEVEL、HT-I18N-MASTER-CHECK | 撤回「等级无关」缺陷（需求调整）；补 42 本地化复验结果与母表直查方法 | 复验仍未通过；原文档 v3.0.2 等级生效规则过时，待用户决定是否回写 |
| 2026-11-25 / v603-20261124-jiangzhenyu-AI 复验 49 | HT-BOX-ICON | 新增随机箱图标字段与复验入口 | 49 Unity 复验通过 |
