# KVK 海底世界：运行环境与验收经验

| 字段 | 内容 |
|---|---|
| featureId | k1-kvk-sea-world |
| 关联需求 | NK-10712、NK-10714、NK-10707、NK-10715、NK-10735 |
| 更新时间 / 实际验证 | 2026-11-18 Asia/Shanghai（602 NK-10993 阻塞记录）；2026-11-12 601版本日Unity（NK-10924）；2026-10-29 599版本日Unity |
| 版本 | 客户端529503da；服务器242b2db3；配置f904ffa7 |

## 再次验收先看

下述是环境验证经验，**对应业务尚未通过**。历史服务器、账号和许可不能复用为新轮授权。

## documentBaseline

status=needs_review；本档案没有独立功能PRD确认标记。原599行和本轮冻结玩家旅程仅作为任务来源，下轮读取实际PRD与原问题再对齐，不能从本环境经验推定完整需求已确认。

## 方法、限制和留存

来源 KVK-599-E1：`FunctionPreview/.tmp/k1-599-supplement-20261029/` 下 `backend/private-kvk-authoritative-scene.json`、`kvk-live-context-source/`、`arena-root/eligible01-cn-owned-throne-data.json`、`backend/private-kvk-shared-match-absent-after.json`；实际ID/角色/回执只保留原批次，不随Skill分享。

| entryId | 结论 / 下次动作 | 状态 |
|---|---|---|
| KVK-STANDALONE-SCENE | 现有kvk_setup_test、真实SetMatchResult及kvk_c能在本人独立battle生成持久化真实地图。MapType10032/nav9/npcRefresh5/tag4；“Map5”不能误写成实际MapType ID。以真实battle_scene、正常实体广播、渲染实体和普通地图点击核验，不以exec succ判成功。 | 已验证：仅独立地图夹具 |
| KVK-TEMPLATE-BOUNDARY | 独立地图ActvID=0不产生真实85活动的KvkUnionTmplInfoNtf。实际跨服场景成立而LPlayer.kvkTag仍0，会走旧详情，可能看到默认捐献/攻击按钮。缺有效模板时不能据此判真实海世界路径失败，也不能手写kvkTag或注入Ntf凑通过。先取得完整隔离的85活动/报名链。 | 已验证：上下文缺口；业务待验证 |
| KVK-SHARED-MATCH | 本批共享match实际版本92c8e7e3。真实85 OnStart/OnTick同步GS，GS再SyncKvkUnionStat2Match；新空tag也可能改变最近两届历史选择。只拥有独立game/battle不代表完整匹配隔离。未执行openkvk、全局Match配置或RecordTag写入。下轮按实际运行版本重新核。 | 已核源码与部署；共享操作未授权执行 |
| KVK-THRONE-FIXTURE | 注册kvkfort setowner可准备真实归属，冻结版本不发首占奖、不收赛季；仍会清争夺/驻军并更新领土、属性、任务与纪事。只能对已核实全自控场景操作。kvk_reduce会动全部未开放建筑，若还有早领窗口，应避免全量操作；本批仅对单个王座解锁截止准备，正常tick开放。GM归属不等于个人真实驻守时长。 | 已验证：前置副作用；正常占领/时长未通过 |
| KVK-ENTRY-CLEANUP | kvk_gm_enter_scene异步后，GS City字段可仍本服；真实battle日志、跨服客户端与实体需联合判断。配对leave后本批客户端已回本服/CITY且inWar=false、CN、观察器卸载；私有地图日志仍保留1个City/MapPlayer记录，不能宣称地图数据已删除。保留场景并披露，勿为清理擅自强End/删库。 | 已验证：客户端恢复；服务器夹具保留 |
| KVK-SEAWORLD-WILDHUNT-601 | 2026-11-12 NK-10924 用这条链在本人 gs+新建 battle 上取得真实海世界路径（kvkTag=4、SceneTypeKvk）：新建 battle（SID 后三位须与主机所有容器不同，端口=base+sid%1000）→ door `create_test_union <pid>` → `openkvk 100004 <pid> <battle> 5 4`（共享 match 只新增一条空匹配记录）→ `settrainlv <pid> 101`（满足进入门槛 >100）→ 客户端重登 → HUD「深海遗迹」「进入」→ `actv newActv 1093502`（荒野狩猎 KvkTag=4）→ `actv wildHuntSummon <pid>`。荒野狩猎宫格要在 KVK 场景内才能点开；宫格/页签需用射线点击（down/up/click），直接发 pointerClick 不生效。退出走海世界页「退出」→「确认返回本服」。 | 已验证：Unity 路径，单账号；「加入」路径需同盟第二账号 |
| KVK-EVILGUARD-602 | 2026-11-17 NK-10993（kvk4 恶魔守卫搜索）阻塞：新建 battle 12606 两次都起不来——dev 配置 6340e8e8 的 AvatarFrameNewCfg 103140（NK-10779）缺 NK-10778 新增必填 LevelGroup → 服务端加载 FATAL（Jenkins #12384）；改用旧配置分支又缺 AvatarFrameLevelCfg（#12385）。续验路线：配置修好后重建 battle（dev/dev）→ `openkvk 100004 <pid> <battle> 5 4` → 重登 → 深海遗迹 → 搜索恶魔守卫。代码入口：服务端 `ctl_map.go` SearchRefreshEvilBossMultiLv、`map_kvk_boss_evil.go` GetKvkEvilGuardClearance；客户端 `UISearch.cs`（Mass/Btn2 恶魔、KVK4 等级滑条）；D2Search 13001 → NpcClassID 41000017。 | 阻塞：环境；业务未验 |
| KVK-EVILGUARD-SEARCH-ROUTE | 2026-11-18 NK-10993 通过时实际走通（dataconfig 331d7f4a 修好后 Jenkins 重建 battle 12606）：① openkvk→重登→深海遗迹「进入」后要先**落城**，否则搜索回 ErrCodeServerData（battle 日志 `GetMapPlayerAndCity map player lost`）。落城走客户端迁城：`CityTeleportManager.RequestUnionAreaCheckForTeleport(pos)` 进入选点（`m_CurrStep=Processing` 后预览城跟随**镜头中心**，不跟传入坐标），用 `TFW.Map.MapCameraMgr.MoveCameraToTargetInstantly` 挪镜头，读私有 `canTeleport`=true 再点「免费 4/4」；预览红圈=压到障碍/堡垒保护区，确认会报 3052。② 恶魔守卫搜索等级上限=首杀进度+1，1 级在 SearchRadius 400000（方形）内总有自然刷新的现成目标，永远走不到召唤分支；用 `firstkill <pid> set 41000017 6` 解锁 2～7 级（会逐级发首杀奖），测完 `firstkill <pid> clear 41000017`。③ 召唤冷却 CreateCooldown 20 s，连续测试间隔 ≥21 s；成功日志 `kvk]evil] p.<pid> search refresh evil boss ok`。④ 守卫门禁：单兵进攻先被 7028「npc部队只能集结进攻」拦，要用集结（`LMapEntityPlayerTroop` 私有 `RequestNewTroop(lineupIndex,targetID,MarchActRally,endCoord,rallyTime)` 反射调用）才能打到 `ErrCodeCanNotAtkWhenGuardLife`（7510）。守卫等级恒为 1 是有意设计（guardLv=min(主怪等级,守卫上限)）。 | 已验证：Unity 路径 + battle 日志，602 |

没有可直接运行的通用造场脚本；本批辅助脚本含绑定身份，不分享为默认执行入口。三语、ESC、真正85生命周期及结算仍需完整活动前置。
