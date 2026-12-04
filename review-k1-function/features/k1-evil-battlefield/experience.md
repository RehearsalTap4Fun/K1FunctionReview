# 邪灵战场（Evil Battlefield）验收经验

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-12-01）：604 Unity：GM ebc/ebe 进场（需 gs/battle 时钟对齐 timeaddLB 0s）；迁城本地拦截 Boss区/障碍/压城/重连中提示与合法迁城通过

| 项 | 内容 |
|---|---|
| featureId | k1-evil-battlefield |
| 别名 | 邪灵战场、EvilBtl、SceneTypeEvilBtl、ESB、7000000/7000001、迁城 3052 |
| 关联需求 | NK-11147（604 迁城本地拦截按原因提示） |
| 最近实际验证 | 604 版本日 2026-12-01，Unity，client dev ddd3b151，本人 2610 + battle 12611：Boss区/障碍/压城/重连中四类提示与合法迁城通过；地图同步中/无预览瞬时态未构造 |

## 再次验收先看

| entryId | 经验 | 证据边界 |
|---|---|---|
| EB-GM-ENTRY | 无活动 UI 的最短路径：`create_test_union <pid>` → `ebc <pid> 1 <本人battle> 7000 <分钟>`（battle 日志 EvilBtlSceneCreateInfo/evilbtl run）→ 场景进入战斗阶段后 `ebe <pid>`；客户端登录即 SceneTypeEvilBtl/EvilBattleField，首次进入发免费迁城。离开用 `csforceback <pid>`。 | 604 实测；场景记录只存 gs 内存，gs 重启失效 |
| EB-CLOCK-ALIGN | battle 用自身时钟判 EB_STAT_BTL（BtlSt/BtlEt 来自 gs 时间）。gs 带时间偏移（如 2610 timeOffsetSec=273600）而新 battle 为 0 时，ebe 永远回 ErrCodeEBActvNotBtlStage。对齐：gs 上 `timeaddLB 0s <battleSid>`（gs 偏移不变，把 gs 总偏移同步给 battle），回读两端心跳 timeOffsetSec。改 battle 时间需用户授权。 | 604 授权后实测 |
| EB-TELEPORT-PREVIEW | 迁城：长按空地（RMap.OnMapLongTap）→ UIMapPopup「迁城」→ ui4124PopupCityTeleportation；预览跟随镜头中心，用 TFW.Map.MapCameraMgr.MoveCameraToTargetLookAtInstantly(x,z) 定位；读 Render.CityTeleportManager.CanTeleport/GetBlockReason/TeleportPos；Boss 区配置 ESBSeasonConfigCfg boss_zone（7000：中心 630,630 半径 45，四角半径 1）。Occupied/Obstacle 优先于 BossArea，测 Boss 区需选不压岩石和 Boss 模型的点（如 618,644）。 | 604 实测 |
| EB-LOG | 本地拦截日志 `[CityTeleport] local blocked, scene=EvilBattle, reason=…`，配合 Editor.log `FloatMsg=` 与有无 `SEND TeleportCityReq` 判断。 | 604 |
