# 次元宝藏（次元矿洞）：运行环境与验收经验

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-11-19）：602 仅静态：结算定时器含双倍折算；运行受 500 亿战力与 12 小时采集阻塞

| 字段 | 内容 |
|---|---|
| featureId | k1-dimension-treasure |
| 关联需求 | NK-11062（完美秘银双倍采集结算时刻） |
| 更新时间 / 实际验证 | 2026-11-19 Asia/Shanghai，602 版本日 Unity + 服务端（2605，game dev c44dc230，GM 造条件） |

## 再次验收先看
- 入口：`UI.Treasure.UIDimensionalTreasure.TryOpen(0)`。三档：普通秘银（战力 0）、高级秘银（10 亿）、完美秘银（MineType3，500 亿，x2）；最大采集均 12 小时。战力门槛由服务端用**历史最高总战力**（PowerMgr.MaxPowers[12141008]）校验。
- 完美秘银 24 页×6 矿，每页每天一个 UTC 整点小时双倍窗（第 page-1 小时），Dimension_DoubleEffect=2；完整覆盖窗口时 11 小时顶满。打开列表默认停在当前小时对应页，翻页消耗免费刷新次数。
- 客户端 TreasureLineupPage 进度条按 12 小时算、不含双倍；产量 `LTreasureMgr.GetMineGatherAmount` 含双倍。

## 已走通的方法（602）
| entryId | 方法 | 状态 |
|---|---|---|
| DIM-POWER-GM | 没有直接改战力的 GM。英雄等级超出属性表后每级加 HeroPowerParm=15 万战力：`kvk_set_hero_level <pid> <在阵英雄> 400000` + `maxpower <pid>` → 历史最高总战力约 1233 亿。测完把等级改回，但**历史最高战力不会回退**，要在留存里写明。 | 已验证 |
| DIM-OCCUPY | 界面：完美秘银 → 翻页 → 点矿 → 攻击 → 选队「出发」。回包可用 `Common.MessageMgr.RegisterMsg<cspb.ResourceMineAttackAck>` 挂监听读取 StartTs/page（tools 里 atk3.cs 模式）。首轮遇到过占领请求一直无回包转圈、重登后再占正常，原因未定位。 | 已验证 |
| DIM-TIMESET | 服务器定时器按 `timeset` 偏移后的时钟触发（core/tse/core/timer doTick「后移后 Timer 向前触发」）。按开采时刻算出新/旧两个到期点，推到「新到期前」确认仍在采集、再推到「新到期后、旧到期前」确认结算（战报「完美秘银采集完成」时间=推进后 1 秒）。会把整服时间往前推，记留存。 | 已验证 |
