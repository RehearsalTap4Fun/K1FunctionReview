# 英雄秘宝：验收经验档案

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
| HT-OLD-UI | 本人 dev 服不在开关 349 范围内时，只能看到旧版英雄界面，容易误判「秘宝入口不显示」 | 先确认实际走的是哪套英雄界面 | 已验证 | 2026-11-17 V602-NK10994 |

## 可复用脚本

暂无。本轮探针（读 TreasureRoot、读背包页签）绑定了本人账号和运行目录。

## 更新记录

- 2026-11-24 录入 NK-10780 的文档确认标记、冻结版本和静态报告。既有 NK-10994 版本日实际结果继续保留。

| 日期 / 批次 | entryId / scriptId | 新增、修订或失效原因 | 依据 / 未闭环事项 |
|---|---|---|---|
| 2026-11-18 / v602-20261117-jiangzhenyu-AI | 全部 | 首次建档 | 真机路径未覆盖 |
