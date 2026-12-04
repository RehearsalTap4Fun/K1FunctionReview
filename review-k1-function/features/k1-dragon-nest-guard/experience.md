# 龙巢守卫：运行环境与验收经验

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-11-19）：602 Unity：周开箱上限 47（40+7）、整笔拒绝、兑换仍 40；开箱弹窗/行军/GM 造场方法

| 字段 | 内容 |
|---|---|
| featureId | k1-dragon-nest-guard |
| 关联需求 | NK-11074（每周开箱上限）；原功能 NK-7974 |
| 更新时间 / 实际验证 | 2026-11-19 Asia/Shanghai，602 版本日 Unity（2605，game dev c44dc230） |

## 再次验收先看
- 活动 ActvOnlineCfg 26001（Type 305，ServerGroups 2903-8999，开服第 2 天起 28 天）。不在范围的本人服用 `actv newActv 26001` 开一期（server scope）。
- 宝箱开启次数：服务端 `WeeklyOpenLeft` = WeeklyExchangeChestTimes(40) + 7×DailyFreeChestTimes(1) − WeeklyOpened；碎片兑换仍只封顶 40（WeeklyKeyExchanged）。客户端 `ActivityDragonGuardMgr.RemainingOpenTimes` 把赠送写死为 +7，DailyFreeChestTimes 改动时两端会不一致。

## 已走通的方法（602）
| entryId | 方法 | 状态 |
|---|---|---|
| DNG-GM | actv 子命令：`actv dngInfo/dngResetWeek/dngSetWeekOpened <pid> [n]`；地图 GM：`dngunits <pid>`（首行 nearestNest=离主城最近有守卫的巢）、`dngkill <pid> <idx> [lastHit]`。`actv dngAddFrag` 回 ok 但背包不到账，碎片改用 `addasset <pid> item 900001 <n>`，打开活动面板自动按 100:1 兑换钥匙 900002。 | 已验证 |
| DNG-OPEN-CHEST | 杀光巢守卫后宝箱可开。弹窗用 `DeepUI.PopupManager.I.ShowPanel<UI.UIActivityDragonGuardBoxReward>(new UIActivityDragonGuardBoxRewardData{Level, EntityId=宝箱实体, ContentId=26001})`（等价地图点宝箱），`FindPopup<>()` 取实例改私有 `m_Slider.value`/`m_CurOpenCount`，点「确认开启」→ 出征面板「出发」。主城要先迁到巢附近（否则 500 千米行军），近距离约 15 秒到达。 | 已验证 |
| DNG-REJECT | 超额整笔拒绝不可从 UI 选到（滑条按剩余封顶）：先按剩余 N 发 N 次行军，行军途中 `dngSetWeekOpened` 把剩余调到 < N，抵达时服务端 ErrCodeActvExchangeTimesLimit(11213) 整笔拒、不扣钥匙。客户端会同时飘两条相同提示（待确认）。 | 已验证 |
| DNG-CLEANUP | 测完 `actv dngResetWeek <pid>`；GM 开的活动、击杀的守卫（次日刷新）、剩余钥匙/碎片如实记留存。 | 已验证 |
