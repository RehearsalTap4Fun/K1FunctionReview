# 大地图 HUD 按钮点击区 验收经验

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-12-02）：604 Unity：强开周年庆拾取显示按钮；网格射线 56/56，修复前对照 21/56

| 项 | 内容 |
|---|---|
| featureId | k1-world-map-hud |
| 别名 | 搜寻宝箱、AnniversarySearchChestBtn、周年庆拾取、raycastPadding、按钮底部点不动 |
| 关联需求 | NK-11202（604 搜索按钮底部区域点击无响应） |

| entryId | 经验 | 证据边界 |
|---|---|---|
| HUD-SEARCHCHEST-ENTRY | 按钮仅在大地图且新周年庆拾取活动开启时显示；本人服 door `actv newActv 109237`、`actv newActv 109236` 强开，重登后 annualPickUpNewAck.isOpen=true。 | 604 |
| HUD-HIT-GRID | 点击区验收：对按钮 RectTransform 做 N×M 网格 EventSystem.RaycastAll，统计命中按钮点击处理的比例；内存临时还原修复前属性（raycastPadding=0、子 Text raycastTarget=true）做对照，测后恢复。604：修复后 56/56，对照 21/56。 | 604 |


## 604 第六轮（2026-12-02，NK-11226 行军体力）

| entryId | 经验 | 证据边界 |
|---|---|---|
| WMAP-MARCH-AP-COST | 本服出征打 1 级怪每次扣体力（recover 11171002）9；搜索可直接发 `SearchMapUnitReq{searchID=1001, level=-100}` 拿目标 ID/坐标，再 `NewTroopReq{lineupIndex,targetID,action=1,endCoord}`。play `OnNewTroopReq` 有 100ms 防抖（errCode 20），体力校验在地图建队后的 `OnM2PMarchReq`（不足回 3813），终扣在 `OnM2PMarchSuccess`。本服地图与 play 同进程，客户端无法插入两者之间，NK-11226 的终扣失败撤队分支只能靠单测/并发压测。体力可 GM `addasset recover 11171002 ±N` 调整。 | 604 r6 #52 |
| WMAP-GOMONKEY-ROSETTA | 本机 game 单测需 GOARCH=amd64（Rosetta），gomonkey 多个用例 SIGBUS 或桩内计数不回写（改动前基线同样失败）；结论只取未受影响的用例，失败用例需原生环境复跑。 | 604 r6 |
