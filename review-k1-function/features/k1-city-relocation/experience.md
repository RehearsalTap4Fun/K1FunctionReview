# 迁城 / 落城 / 退盟随机迁城：运行环境与验收经验

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-11-19）：602 Unity：低等级在线/离线退盟随机迁城坐标同步；KVK 回本服落城方法

| 字段 | 内容 |
|---|---|
| featureId | k1-city-relocation |
| 关联需求 | NK-11066（低等级退盟随机迁城坐标同步）；NK-10972、NK-10996、NK-11044（迁城客户端） |
| 更新时间 / 实际验证 | 2026-11-19 Asia/Shanghai，602 版本日 Unity（2605，game dev c44dc230） |

## 已走通的方法（602）
| entryId | 方法 | 状态 |
|---|---|---|
| CITY-KVK-RETURN | 主城还在 KVK 战场（`player <pid> City` 的 SID=战场、SceneType=3）时，本服地图类 GM（如 dngunits 最近巢）会找不到主城。回本服：HUD KVKActvBtn → 活动页「退出」→「确认返回本服？」确定 → 本服地图提示「请选择位置放置你的城堡」（LCrossServer.IsNeedDownCity=true）→ `Render.CityTeleportManager.I.RequestUnionAreaCheckForTeleport(pos)`，step=Processing 且 CanTeleport=true 后点「免费 n/4」。之后普通迁城需「高级迁城」道具（弹窗「使用」）。 | 已验证 |
| CITY-UNION-EXIT | 退盟随机迁城条件：TrainLevel < `alliance_auto_quit_move`(100)、城在本服、原因非迁服。造场：`settrainlv <pid> 50` → `create_test_union <pid> <name>` → `delete_test_union <pid>`（走 DisbandUnion0 → PlayerExitUnion，离线也可，用于测离线分支）。游戏内「设置→解散」在联盟有机器人成员时被 ErrCodeUnionHasOtherMember 拒；`forcequitunion` 对盟主只会转给真人成员，机器人不算。核对：`player <pid> City.Coord` 与客户端 `LPlayer.I.GetMainCityPosition()`、地图城堡实体一致。测完 `settrainlv` 改回。 | 已验证 |
| CITY-READ | `player <pid> <a.b.c>` 是只读反射（如 City、AdventureMgr.TrainLevel、PlayerUnion.UnionID）；`union <unionID> <field>` 可读联盟。 | 已验证 |
