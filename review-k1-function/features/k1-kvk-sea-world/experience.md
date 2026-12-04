# KVK 海底世界：运行环境与验收经验

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-12-03）：599独立地图和真实归属前置已验证，缺真实85模板；600真实入口及普通成员被服务端拒绝已验证，报名页/权限/三语/生命周期待补，文档needs_review；601 NK-10924搭建真实海世界，「围剿」集结弹窗无遮挡，「加入」需同盟第二账号待补；602 NK-10993恶魔守卫因dev配置FATAL导致battle未启动，阻塞未验；604 openkvk 新角色进 KVK4 海世界：NK-11019 特效开关通过，NK-11190 旧赛季英雄可点但服务端拒链未通过；2610 +76h 偏移致邪灵战场受阻；NK-10947 已验证四阵营造场、堡垒出发与抵达上限、简报实点及跨语言重登

| 字段 | 内容 |
|---|---|
| featureId | k1-kvk-sea-world |
| 关联需求 | NK-10712、NK-10714、NK-10707、NK-10715、NK-10735；NK-10886、NK-10887、NK-10888；NK-10924、NK-10993 |
| 更新时间 / 实际验证 | 2026-11-18 Asia/Shanghai（602 NK-10993 阻塞记录）；2026-11-12 601版本日Unity（NK-10924）；2026-11-04维护（600 Unity有限范围，见KVK-600-E1）；2026-10-29 599版本日Unity |
| 版本 | 599：客户端529503da/服务器242b2db3/配置f904ffa7；600：实际客户端07e95951/服务器1deeaf93/配置ebdfe05f，规划90abb924在KVK目录与LSeason的差分为空 |

## 再次验收先看

下述是环境验证经验，**对应业务尚未通过**。历史服务器、账号和许可不能复用为新轮授权。

## documentBaseline

status=needs_review；本档案没有独立功能PRD确认标记。原599行和本轮冻结玩家旅程仅作为任务来源，下轮读取实际PRD与原问题再对齐，不能从本环境经验推定完整需求已确认。

600补充：status仍needs_review；source为NK-10886/NK-10887/NK-10888标题、重复正文及自动提交评论，无独立PRD确认。currentVersion=7f60dddf8711484e031447f0c24cec528ee126891d0f327d6bfa8a700896cd97；checkedAt=2026-11-04T14:24:37.630731+08:00。未补confirmedVersion/confirmedAt，不将标题来源或实现契约当预检后文档确认；赛季口径、动态刷新及完整生命周期规则仍待明确。

## 方法、限制和留存

来源 KVK-599-E1：`FunctionPreview/.tmp/k1-599-supplement-20261029/` 下 `backend/private-kvk-authoritative-scene.json`、`kvk-live-context-source/`、`arena-root/eligible01-cn-owned-throne-data.json`、`backend/private-kvk-shared-match-absent-after.json`；实际ID/角色/回执只保留原批次，不随Skill分享。

| entryId | 结论 / 下次动作 | 状态 |
|---|---|---|
| KVK-STANDALONE-SCENE | 现有kvk_setup_test、真实SetMatchResult及kvk_c能在本人独立battle生成持久化真实地图。MapType10032/nav9/npcRefresh5/tag4；“Map5”不能误写成实际MapType ID。以真实battle_scene、正常实体广播、渲染实体和普通地图点击核验，不以exec succ判成功。 | 已验证：仅独立地图夹具 |
| KVK-TEMPLATE-BOUNDARY | 独立地图ActvID=0不产生真实85活动的KvkUnionTmplInfoNtf。实际跨服场景成立而LPlayer.kvkTag仍0，会走旧详情，可能看到默认捐献/攻击按钮。缺有效模板时不能据此判真实海世界路径失败，也不能手写kvkTag或注入Ntf凑通过。先取得完整隔离的85活动/报名链。 | 已验证：上下文缺口；业务待验证 |
| KVK-SHARED-MATCH | 599共享match版本92c8e7e3属历史，当轮未执行openkvk、全局Match配置变更或RecordTag写入；600只读复核两个人服实际共用GlobalMQ及同一global.match.all订阅，当前Match运行镜像未核，不沿用旧版本。真实85阶段同步仍会改匹配阶段/历史，新空tag也有影响；独立game/battle不足以证明Match隔离。来源KVK-599-E1、KVK-600-E1，下次先核实际路由/存储与全部实例分配，不复用历史授权。 | 已核冻结源码及600实际共享路由；完整隔离/业务待验 |
| KVK-THRONE-FIXTURE | 注册kvkfort setowner可准备真实归属，冻结版本不发首占奖、不收赛季；仍会清争夺/驻军并更新领土、属性、任务与纪事。只能对已核实全自控场景操作。kvk_reduce会动全部未开放建筑，若还有早领窗口，应避免全量操作；本批仅对单个王座解锁截止准备，正常tick开放。GM归属不等于个人真实驻守时长。 | 已验证：前置副作用；正常占领/时长未通过 |
| KVK-ENTRY-CLEANUP | kvk_gm_enter_scene异步后，GS City字段可仍本服；真实battle日志、跨服客户端与实体需联合判断。配对leave后本批客户端已回本服/CITY且inWar=false、CN、观察器卸载；私有地图日志仍保留1个City/MapPlayer记录，不能宣称地图数据已删除。保留场景并披露，勿为清理擅自强End/删库。 | 已验证：客户端恢复；服务器夹具保留 |
| KVK-SEAWORLD-WILDHUNT-601 | 2026-11-12 NK-10924 用这条链在本人 gs+新建 battle 上取得真实海世界路径（kvkTag=4、SceneTypeKvk）：新建 battle（SID 后三位须与主机所有容器不同，端口=base+sid%1000）→ door `create_test_union <pid>` → `openkvk 100004 <pid> <battle> 5 4`（共享 match 只新增一条空匹配记录）→ `settrainlv <pid> 101`（满足进入门槛 >100）→ 客户端重登 → HUD「深海遗迹」「进入」→ `actv newActv 1093502`（荒野狩猎 KvkTag=4）→ `actv wildHuntSummon <pid>`。荒野狩猎宫格要在 KVK 场景内才能点开；宫格/页签需用射线点击（down/up/click），直接发 pointerClick 不生效。退出走海世界页「退出」→「确认返回本服」。 | 已验证：Unity 路径，单账号；「加入」路径需同盟第二账号 |
| KVK-EVILGUARD-602 | 2026-11-17 NK-10993（kvk4 恶魔守卫搜索）阻塞：新建 battle 12606 两次都起不来——dev 配置 6340e8e8 的 AvatarFrameNewCfg 103140（NK-10779）缺 NK-10778 新增必填 LevelGroup → 服务端加载 FATAL（Jenkins #12384）；改用旧配置分支又缺 AvatarFrameLevelCfg（#12385）。续验路线：配置修好后重建 battle（dev/dev）→ `openkvk 100004 <pid> <battle> 5 4` → 重登 → 深海遗迹 → 搜索恶魔守卫。代码入口：服务端 `ctl_map.go` SearchRefreshEvilBossMultiLv、`map_kvk_boss_evil.go` GetKvkEvilGuardClearance；客户端 `UISearch.cs`（Mass/Btn2 恶魔、KVK4 等级滑条）；D2Search 13001 → NpcClassID 41000017。 | 阻塞：环境；业务未验 |
| KVK-EVILGUARD-SEARCH-ROUTE | 2026-11-18 NK-10993 通过时实际走通（dataconfig 331d7f4a 修好后 Jenkins 重建 battle 12606）：① openkvk→重登→深海遗迹「进入」后要先**落城**，否则搜索回 ErrCodeServerData（battle 日志 `GetMapPlayerAndCity map player lost`）。落城走客户端迁城：`CityTeleportManager.RequestUnionAreaCheckForTeleport(pos)` 进入选点（`m_CurrStep=Processing` 后预览城跟随**镜头中心**，不跟传入坐标），用 `TFW.Map.MapCameraMgr.MoveCameraToTargetInstantly` 挪镜头，读私有 `canTeleport`=true 再点「免费 4/4」；预览红圈=压到障碍/堡垒保护区，确认会报 3052。② 恶魔守卫搜索等级上限=首杀进度+1，1 级在 SearchRadius 400000（方形）内总有自然刷新的现成目标，永远走不到召唤分支；用 `firstkill <pid> set 41000017 6` 解锁 2～7 级（会逐级发首杀奖），测完 `firstkill <pid> clear 41000017`。③ 召唤冷却 CreateCooldown 20 s，连续测试间隔 ≥21 s；成功日志 `kvk]evil] p.<pid> search refresh evil boss ok`。④ 守卫门禁：单兵进攻先被 7028「npc部队只能集结进攻」拦，要用集结（`LMapEntityPlayerTroop` 私有 `RequestNewTroop(lineupIndex,targetID,MarchActRally,endCoord,rallyTime)` 反射调用）才能打到 `ErrCodeCanNotAtkWhenGuardLife`（7510）。守卫等级恒为 1 是有意设计（guardLv=min(主怪等级,守卫上限)）。 | 已验证：Unity 路径 + battle 日志，602 |

没有可直接运行的通用造场脚本；本批辅助脚本含绑定身份，不分享为默认执行入口。三语、ESC、真正85生命周期及结算仍需完整活动前置。

## 600版本日Unity增量（KVK-600-E1）

2026-11-04，NK-10886/10887/10888实际类型为任务/子任务，按mainline_regression玩家旅程组织；仅Unity，真机为用户明确范围外。12用例中入口1通过、其余11阻塞；24断言中1通过/23阻塞，其中普通成员服务端拒绝半支另有真实通过证据，未测自然按钮保留。生命周期阶段仍unknown、24补验义务open；不是完整KVK报名权限或活动通过。

来源：`FunctionPreview/.tmp/k1-600-round-20261103-2128/runtime/60026/published-20261104-142138/summary.html`、同目录runtime-result.json，以及`readonly-recovery/`和本轮bridge回执。来源为私有本地运行证据，不随Skill分发；接收者不可访问时，定位方法可参考，运行状态必须重核。实际client07e959519e793439ba4416fa7c794c554bf5bd25与规划90abb在本功能范围差分为空；server1deeaf9332bf677094853e9c2a798c3bb8acb20f、configebdfe05f07745d86184fe5a6f7af3c3dd0cdf178。

| entryId | 结论 / 下次动作 | 状态与验证范围 |
|---|---|---|
| KVK-ACTIVITY-CENTER-GATE | ShowActivityByCfgId还查ActivityCenterOpenState及活动switch；CheckActivityVisible=0或单个Visible=true不能替代整体入口门槛。冻结正式Config1045 NewUnlockActivity：root50，Group10为5；实际低一关角色被入口拒绝。下次按实际分支/当前关卡核门槛，正常推进最小前置，不误推root50或改缓存。 | 600已验证正常入口/门槛；不代表Apply报名页通过 |
| KVK-SEASON-REFERENCE | 客户端LSeason来自KvkInfoAck.SeasonID/GetServerSeasonId，GS报名gate用conf.GetVersion/RewardVer；本轮实际两者1与18并存，活动标题显示18也不能证明LSeason18。setrewardver不会同步前者且有全服副作用。下次先读两个口径，在真实Apply页验证并找产品明确口径，不能手改LSeason/kvkTag或注入Ntf。 | 已核源码与实际口径；是否违反产品规则待验证 |
| KVK-BASIC-AUTH-REJECTION | UnionCheckOp先查阶级Permission再查官职Position；普通成员仅在Class/Position都核实无authority49时才是安全拒绝样本。本人真实普通ApplyReq回9022 ErrCodeNotHasUnionAuthority，client报名与Mongo前后未变，日志命中提前return；未用NoUnion/资格错误代替。下次监听专属Ack、前后只读本人的报名/职位/联盟快照，未知结果不重发。 | 600服务端原权限半支已实测；自然Apply按钮/UI半支未测 |
| KVK-CANCEL-PHASE-GUARD | OnCancel外层无phaseguard，但最终SendKvkUnionCancel2Match在CurState>Marching返回；Btl权限通过时可能无正常Ack，不能当最后一天7739。Apply发送函数无同样guard，资格通过仍会发MQ。下次沿调用链核到真正发送点，不只看入口函数，也不盲发取消。 | 冻结1deeaf93源码已核；本轮没有执行取消 |
| KVK-LIFECYCLE-PERSISTENCE | 85正常Close保存活动及进度并保留历史；battle另有结束撤军/退出及3日后清表，不能把客户端退出当删场景。ResetPlayerKvkMgr按FinishRecord回收：水晶×7换币、珍珠floor(n/10)按Effects返钻石。排行IsReward前置与消息队列受理都不能证明邮件/资产落地；BP自动未领补发路径被注释，策略待产品明确。下次用完整隔离真实85/Match/Battle及本人邮件/资产逐副作用取证，关注失败恢复和晚到资产。 | 600精确冻结源与正式Excel已核；生命周期业务及故障恢复未实测 |
| KVK-INPUT-CLEANUP | 本轮KVK页正常自身Close、专属监听注销、临时登录flags恢复；API关闭不是ESC。用户停止本轮原生CU后没有再发原生输入，真实ESC保留工具缺口。后出现独立邀请营销popup不当作KVK半退出，也不为清理强关Popup根节点或宣称全栈空。 | 600正常收尾已核；真实ESC仍待验 |

没有归档含本轮固定账号/服务器的通用脚本；一次性绑定执行副本留本轮私有目录。经验维护不变更文档确认状态，不继承当前账号/服务器/时间或发布授权，也不关闭尚未通过的断言。

## NK-10947 深海遗迹运行验收

2026-12-03，Unity 构建 `a47f6f80c8ca`、服务端 `e05269133168`。下列方法均在该版本实测。下一轮先复核版本、场地和角色归属，再按相同观察点采证。实测与适用范围见 [NK-10947 本地运行报告](D:/CodexScratch/nk10947-20261203/Unity验收记录.html)。

| 条目 | 已验证的方法与边界 |
| --- | --- |
| KVK-10947-CAMP | 四阵营可由同号线上服备份恢复到专属内网游戏服，再用四个自控联盟分组匹配。匹配前确定每阵营联盟数。需要观察本盟标识时，应在我方阵营预置第二个联盟。 |
| KVK-10947-FORT | 用同一联盟的两支队伍分别验证出发和抵达两次上限检查，记录正常行军、堡垒归属和错误码。若加速争夺倒计时，登记加速量；逐条跳过纪事验证已结束事件的分发，自然日程另取证。 |
| KVK-10947-BRIEF | 绑定隔离工程，正常重登后先关闭优先级更高的活动，再核实简报。用实点领奖前后同一角色读数判断珍珠来源。英、俄等版式问题需保留切语言后自然重登的未缩放原图。 |

## 604版本日Unity增量（2026-11-30，批次 v604-20261130-r1-claude）

| entryId | 经验 | 证据边界 |
|---|---|---|
| KVK4-ENTRY-OPENKVK-604 | 新角色进海世界整链：GM `create_test_union <pid>` → `openkvk 100004 <pid> <本人battle> 5 4`（回包后用 `kvk_query_apply` 核 tag=4/battleGs/applyStat=3）→ `settrainlv <pid> 101`（KVK 需城堡>100）→ 重登后 LPlayer.kvkTag=4、主界面出现 KVKActvBtn「深海遗迹」→「进入」即 SceneTypeKvk/ShowWorldType=Elemental。openkvk 会在共享 Match 加一条空记录，需用户授权。离开用 `csforceback`。 | 2610 + battle 12611（Jenkins #12630），game 6baf9f73 / config 3c18a3bc |
| KVK4-OCEAN-FX-TOGGLE | NK-11019 开关在 设置→通用「海底赛季大地图特效」（UISetBase CloseKvk4Effect/Btn，射线点击）。验收读 OceanFog(Clone) 子 Quad active、KvkOceanOverlayCtrl.CloseKvk4CameraFx、全局 `_KvkOceanCausticOff`；关/开即时生效、重登保持。 | 604 Unity 通过 |
| KVK4-SEASON-HERO-MISMATCH | NK-11190 后赛季英雄界面（HeroUtils.PickOpenedSeasonHeroRows 累加所有已开启行）仍显示 630/631/632 并可点链接（带红点），服务端只认当前窗口 634/635/636，链接旧英雄回 errCode 7713。复验时直接对比两类英雄的 KVKHeroLinkAck。12-28 窗口 637/638 为无译文占位英雄。 | 604 判未通过（待经办人确认规则） |
| ENV-2610-TIME-OFFSET | 2610 游戏服心跳 timeOffsetSec=273600（+76h，部署前既有），新建 battle 默认 0。依赖 gs 时间设定开战点的战场（如邪灵战场 ebc）会因 battle 时钟落后而一直 NotBtlStage。用 battle 前先比对两端心跳 timeOffsetSec。 | 604 #12 受阻证据 |

## 604 第四轮增量（2026-12-01）

| entryId | 经验 | 证据边界 |
|---|---|---|
| KVK4-SEASON-HERO-FIXED | NK-11191（c2587b85）赛季英雄页改用 HeroUtils.PickCurrentSeasonHeroRows，只显示当前 StartTime 窗口（11-30 窗口 634/635/636）；R1 的 KVK4-SEASON-HERO-MISMATCH 已关闭（#14 复验通过）。12-28 窗口 637/638 仍 show=0 无译文。 | 604 r4 |
| KVK4-INMAP-ONLY | 海底世界活动页的「赛季英雄」「领地」「任务」等宫格需在 KVK 地图内才打开（否则飘字「只能在破碎大陆地图中查看」）：活动页底部「进入」→ SceneTypeKvk；返回用「退出」→「确认返回本服？」确定。宫格 ScrollRect 名 ButtonScrollView，上方被滚出可见区时用正向 scrollDelta 拉回顶部（0 深海水晶/1 赛季奖励/2 任务/3 赛季科技/4 领地）。 | 604 r4 |
| KVK4-SHOP | 「任务」宫格 → UIKVKSeaWorldTask tab3 商店：KvkQuestShopReq/Ack 返回货架，内容 8502 时货架 1003 有 9 件全量展示；购买 KvkQuestShopBuyReq{ItemId}，货币破碎大陆金币 3500001 可 GM addasset。 | 604 r4（#34） |
| KVK4-RANK-REWARD | 排行页 UIKVKSeaWorldRank 右上 ShopBtn 打开 UIKVKSeaWorldRankReward；分类展开按钮 ExpandBtn（按层级顺序 rclicknth）。NK-11209 未激活节点受控复现：在 inactive 父节点下 AddComponent UIKVKSeaWorldRankRewardItem（Awake 不跑）后调 RefreshData，见 nk11209/inactive-probe.txt。 | 604 r4 |
| KVK4-SEASON-ALERT | NK-11192：game 开服 1 分钟后与热更 KvkSeasonHeroCfg 后自动检查（日志 `[kvk] season hero alert check ok`）；door `kvkseasonheroalert` 只出报告不推送，带 `push` 会推到 GM 配置中心的钉钉群（勿随意执行）。game 单测要 GOARCH=amd64（vendored gomonkey 不支持 arm64）。 | 604 r5 |
| KVK4-CHRONICLE-EVENT-ICON | 海底纪事：深海遗迹 → 顶部「海底纪事」→ UIKVKSeaWorldChronicle（GetKVKSeaWorldChronicleAck 真实数据）。日程节点要用 raycast 点（tapxy 坐标），ExecuteHierarchy 直接点 NodeX 不切换详情；当前日才有倒计时，可据此判断是否真的切换。事件图标来自 KVKEventCfg.ShowEvent（≤0 不显示），按纪事 RewardId 聚合。NK-10629 把 5 个泰坦解锁事件 ShowEvent 置 0：16D/01D 不再出现「解锁100级泰坦」，都城/圣地/隘口图标保留；EvaluateTitanChronicle 仍按事件计算。 | 604 r6 #46 通过 |
| KVK4-UNION-PROP-SYNC | NK-11225（battle wmap）：重部署 battle 12611 后日志 `[kvk] restored union property snapshots` → 向原服发 M2PSyncUnionPropReq（gs 日志 mq from battle）→ battle `OnP2MSyncUnionProp uinon:<id>`；旧镜像首次 openkvk 时报过 1 次 `union property sync route missing`。服务器日志经 `mcporter call k1-mcp.ssh_exec` 读 `docker logs remote-jiangzhenyu-{battle-12611,gs-2610}`。重部署 battle 后两个 KVK 场景扩展数据与联盟快照均恢复、角色可重新「进入」；battle 的时间偏移未单独核对。注意：重启后客户端仍显示海世界但服务端已把角色放回本服地图（出征报 5076），需「退出→进入」重新同步。海世界出征走城堡所在地图，本角色城堡未放在战场，打海怪会 5076。 | 604 r6 #54 |
