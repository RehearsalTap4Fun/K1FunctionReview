# 活动排期与时长（ActvOnline）验收经验

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-12-01）：604：活动模块推时间验证 8 天窗口通过；礼包按游戏服时间仅配置核对

| 字段 | 内容 |
|---|---|
| featureId | k1-activity-schedule |
| 名称 / 别名 | 活动时长、活动开期、ActvOnlineCfg Duration、actv timeset、圣诞一期加一天 |
| 关联需求 / 分支 | NK-11115（604 快速任务：圣诞一期加一天） |
| 档案更新时间 | 2026-12-01 +08:00 |
| 最近实际验证 | 2026-12-01 604 版本日 Unity + door，2610（dataconfig 5f4c1e17） |
| 维护源 / 在线地址 | 本地文件 |

## 再次验收先看

| entryId | 经验 | 证据边界 |
|---|---|---|
| AS-ACTV-TIME | door `actv timeset yyyy-MM-dd [hh:mm:ss]` 只改活动模块时间（重启或 `actv timereset` 恢复），`actv timenow` 查看；配置时间按 UTC。活动在 timeset 后约 1 分钟内生成，`actv list` / `actv info <cfg>` 读 StartTs/EndTs/CloseTs/State；未开期前 `actv info` 回 not found。**需用户授权**：推进期间早于目标时间到期的活动会结束并结算，不可回退。 | 604 |
| AS-CLIENT | 客户端需重登才收到新活动；ActivityMgr.m_Activities 中 Brief.StartTime/EndTime/CloseTime/CurrentState。游戏服时间未动时客户端倒计时按游戏服时间算（会比 8 天长），以 EndTime 为准。 | 604 |
| AS-GIFT | Gift StartTime/Interval 型礼包按游戏服总时间开放，actv timeset 不影响；只能做配置核对或另行授权推游戏服时间。 | 604 |
