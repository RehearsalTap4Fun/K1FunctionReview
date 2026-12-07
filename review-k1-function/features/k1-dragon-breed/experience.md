# 巨龙培育（守护龙）：验收经验档案

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-11-24）：2026-11-24 r9：第 2 点六种战斗机制特性（连击/暴击/闪避/增伤/反击/克制）5/6 通过——显示、刻印、编队快照、console 实战战报、部队战力；英俄阿译文未填阻塞

| 字段 | 内容 |
|---|---|
| featureId | k1-dragon-breed |
| 名称 / 别名 | 巨龙培育、龙巢、守护龙、幼龙、DPetBreed、Whelp、兵种重塑、龙裔重塑、TroopReroll |
| 关联需求 / 分支 | NK-11040（策划）/ NK-11081（服务器）；dev_NK-11040（client / game / dataconfig） |
| 档案更新时间 | 2026-11-23 +08:00 |
| 最近实际验证 | 2026-11-23 功能验收（仅 Unity），批次 nk11040-20261123-r5，入口与确认按钮改版 4/4 通过，见 DB-SRC03 |
| 维护源 / 在线地址 | 本地文件；反馈表见私有运行笔记 |

## 再次验收先看

- 入口：守护龙详情 `UIDPetBreedUpgradeWnd`。兵种重塑按钮在**顶部信息栏**（`Root/BG/Top/TroopRerollBtn`，收藏左侧）。r2 从龙语刻印页底部移过来；r5 改成无底框的双绿色切换箭头（同每日定制「切换主题」），和收藏、遣散、装配的可见边缘间距都是 18。
- 确认框：确认按钮是标准消耗按钮 `NewButton/BigYellowBtn2`（通过 UIMsgBox 的 `prefabPath`+`costItem`），显示「确定」和龙裔重塑图标 x1。点击用名字 `BigYellowBtn2(Clone)` 定位，不再是 BtnGoldM1。
- 新号 / 线上导入后的测试号要先用 GM 解锁巨龙培育（DB-ENV-01）。巨龙阶不够时，客户端 `DPetBreedUtil.IsOpen()` 不显示入口；主线章节不够时，服务端回 `ErrCodeDPetBreedExploreNotOpen`。两个条件互相独立。
- 道具不足：没有配置 Itemaccess 时，客户端飘字「龙裔重塑不足」（复用 ErrCodeDPetBreedWhelpTroopRerollCostNotEnough）；配置了获取途径时打开获取弹窗。r3 已修复并通过（DB-ISSUE-01）。
- 飘字层 `UI2024InterchangeableTip` 会残留上一条飘字的文本：判断新飘字时要比较点击前后的文本，并在点击后立即截图（约 3 秒后飘字就淡出了）。
- 历史结论不能当作本轮结果。

## 预检后文档确认标记（documentBaseline）

| 字段 | 内容 |
|---|---|
| status | needs_review（待复核） |
| source | Jira NK-11040 描述三行 + 用户 2026-11-19 会话确认规则 + 2026-11-20 会话修订（入口移到顶部） |
| confirmedVersion | 空（未做预检对齐） |
| confirmedAt / precheckRunId | 空 |
| currentVersion / checkedAt | sha256:adb45f47c96eb555 / 2026-11-20 |
| evidence | FunctionPreview/.tmp/nk11040-20261120/baseline-r2.json（不随包分发） |
| reason / nextAction | 没有独立策划文档。下次要么先写开发文档并做预检确认，要么继续按会话规则标记待复核 |

## 来源与版本

| 来源ID | 日期 / 批次 | 需求版本 / 三端版本 | 文件或文档定位 | 验证层级 / 可访问情况 |
|---|---|---|---|---|
| DB-SRC06 | 2026-11-27 nk11040-20261127-r11 | config d93b1fcb81 · game 1911b9f1ed（2605 #12590）· client 0e362687fe87（Jenkins #1576，代码 dc39fe49c017） | FunctionPreview/.tmp/nk11040-20261120（plan/state/baseline-r11、evidence/r11、shots/*r11*）、reports/nk11040-20261127-r11-unity | Unity 实测首批投放方案；4/5，俄语 40/41 未译 |
| DB-SRC05 | 2026-11-27 nk11040-20261127-r10 | config d93b1fcb81 · game 1911b9f1ed（2605 #12590）· client dc39fe49c017（Jenkins #1574） | FunctionPreview/.tmp/nk11040-20261120（plan/state/baseline-r10、evidence/r10）、reports/nk11040-20261127-r10-server | 首批投放方案；服务端 console 路径；Unity 未跑 |
| DB-SRC04 | 2026-11-24 nk11040-20261124-r9 | client 66b3441fbee6（Jenkins #1524）· game 1911b9f1ed（2605 #12507）· config c2fa9dc95a | FunctionPreview/.tmp/nk11040-20261120（plan/state/baseline-r9、evidence/r9）、reports/nk11040-20261124-r9-unity | 第 2 点战斗机制特性；Unity + 服务器 console 实战；本地证据 |
| DB-SRC03 | 2026-11-23 nk11040-20261123-r4 / -r5 | client a5ed7c22c1aa · game aab77a7f6d · config 85fd6bf71e | reports/nk11040-20261123-r4-unity（蓝底框版，已被 r5 替代）、-r5-unity | Unity 运行验收；本地证据 |
| DB-SRC02 | 2026-11-23 nk11040-20261123-r3 | client 893804d6691c（含导表 00f58c67510a）· game aab77a7f6d · config 85fd6bf71e | FunctionPreview/.tmp/nk11040-20261120（plan/state/baseline-r3）、reports/nk11040-20261123-r3-unity | Unity 运行复验；本地证据，不随包分发 |
| DB-SRC01 | 2026-11-20 nk11040-20261120（r1）/ -r2 | client 799408627ca8+导表15875c504c11（r2 加入口顶部改动 96693f4debdb）· game aab77a7f6d · config 85fd6bf71e | FunctionPreview/.tmp/nk11040-20261120、reports/nk11040-20261120-r2-unity | Unity 运行验收；本地证据，不随包分发 |

## 需求、代码与配置入口

| entryId | 入口 / 线索 | 用途及下次核对动作 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| DB-CODE-01 | 服务端 `OnDPetBreedWhelpTroopRerollReq`（ctl_mdpetbreed.go），候选 `DPetBreedRerollTroopCandidates`（ctl_mdpetbreed_roll.go） | 同品质、DBShowCfg 中有外观的兵种，排除原兵种后等概率随机；日志 `troopType a->b showCfgId x->y` 可直接取证 | 已验证 dev_NK-11040 | 2026-11-20 / DB-SRC01 |
| DB-CFG-01 | ConstConfig 10135821 WhelpTroopRerollCost；Item 100120006；DBShowCfg 品质 1–4 都有 4 个兵种 | 消耗与候选集合依据；改配置后重核 | 已验证 | 2026-11-20 / DB-SRC01 |
| DB-CODE-02 | 客户端 `OnClickTroopReroll`（UIDPetBreedUpgradeWnd.Property.cs）：已委派→飘字；道具不足→缺的道具无 Itemaccess 时飘字，有就 `HaveAssetsToGO(…, true)` 打开获取弹窗；否则二次确认后发 `ReqTroopReroll` | 前端拦截顺序 | 已验证 | 2026-11-23 / DB-SRC02 |

## 环境与前置准备

| entryId | 条件 / 准备方法 | 完成信号及副作用 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| DB-ENV-01 | 解锁巨龙培育：door `finishall <pid>`；`tochapter <pid> 7`（D2Config Drangon_open_chapter=5，要 >5）；`oneclickstrength <pid> 3` 后重登；`dragonLvl <pid> 4 9`（巨龙阶 = Techs[4]+1 ≥ 10）；开服天数 ≥ 2；然后打开巨龙培育主界面触发 TryInitDPetBreed | 服务端发初始龙蛋（EggList=1）；GM 和章节进度不可回退，记为留存 | 已验证：2605 非 SaveEgg 服 | 2026-11-20 / DB-SRC01 |
| DB-ENV-02 | 造守护龙：door `dpetbreed_grant_whelp <pid> <q> <lv> <growth> <troop> <traits>`（Master 级，GMReq 不能用）；特性数量受成长值限制 | 回包 `ok whelpID=…`，客户端收到 WhelpChangeNtf | 已验证 | 2026-11-20 / DB-SRC01 |
| DB-ENV-03 | 委派：主将兵种必须和龙一致。新号 0 号队主将是 303（毒，soldier 4），不是 301。`MDPetBreedMgr.ReqAssign(whelpID, troopIndex)` | 失败日志 `troop type mismatch … leaderSoldier=` | 已验证 | 2026-11-20 / DB-SRC01 |
| DB-ENV-04 | 线上导入重建后，旧测试角色不存在。Editor Dev 快速登录拒绝 UNITY_EDITOR 建角（客户端弹通用的「玩家在线」文案，真实原因要看服务端 `fast login illegal platform`）。先关 Dev 走正常登录建角，再用快速登录 | 新号会连续触发礼包弹窗，用各自的 CloseBtn 关闭 | 已验证 | 2026-11-20 / DB-SRC01 |

## 操作方法与结果判断

| entryId | 前置 / 入口 / 参数 | 完成信号 / 异常处理 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| DB-OP-01 | 详情页：`ShowPanel<UIDPetBreedUpgradeWnd>(WhelpID)`。先打开主界面拉数据，否则显示 EMPTY 和原始 key；已打开时换 WhelpID 不会刷新，要先关闭 | 标题与兵种图标对应 | 已验证 | 2026-11-20 / DB-SRC01 |
| DB-OP-02 | 页签：只对 Tab2 发 pointerClick（TFWTab.OnPointerClick→SwitchTab），不要额外设 isOn，否则刷新后页签会跳回 | PropertyPage active | 已验证 | 2026-11-20 / DB-SRC01 |
| DB-OP-03 | 多语言：Editor 每个进程只在第一次 Play 时按当前语言拉一次在线 0local（I18NBootStrap，约 40MB）。切语言要设置语言→重启 Unity→等日志「下载完成,当前多语言数量为」再检查。Editor 内 `Main.ReStart` 后会卡在 DoAuthLogin | 网络到 Google 不稳定时会回退本地 tsv、显示原始 key，不能判为业务失败 | 已验证 | 2026-11-20 / DB-SRC01 |
| DB-ISSUE-01 | 龙裔重塑=0 时点重塑没有任何反馈（Itemaccess 无 100120006，OpenGetPropPop 静默返回）。FB-01 | 用户选客户端兜底方案：client 893804d6691c 飘字「龙裔重塑不足」。r3 复验中/英/俄/阿都通过，服务端无请求 | 已修复（r3 通过） | 2026-11-23 / DB-SRC02 |
| DB-OBS-01 | 龙语刻印页的「特性列表」对有特性的龙也是空的（血脉强化页正常）。与重塑无关，作为探索观察 | 待确认是否设计如此 | 待验证 | 2026-11-20 / DB-SRC01 |
| DB-ENV-05 | 本人测试服容器可能在 ALIVE 到期前就消失（11-23：`docker ps -a` 里没有 remote-jiangzhenyu-gs-2605，宿主机也没重启）。现象：客户端停在 DoLogin，日志 `CheckServerState … online False`，door 回 `fgate not found` | 用相同参数重跑「自定义代码配表分支启动个人远程服」（不导入），约 4 分钟；DB_TAG 不变，角色数据保留 | 已验证 | 2026-11-23 / DB-SRC02 |
| DB-OP-04 | 多语言等待：`langfull`/`tc12r3` 按「当前语言为X」之后的「下载完成」日志等待，ru/ar 这次没匹配上，等到 10 分钟超时 | 不影响判定（显示文本已核对是译文），但每种语言多花约 8 分钟。下次改为以 curLang 和目标 key 已翻译为准，或缩短超时 | 待改进 | 2026-11-23 / DB-SRC02 |
| DB-FB-01 | 反馈表「问题截图」单元格追加多图：`range update` 的 richText 里每个 image 都必须带 resourceUrl，回读拿不到原图的 URL。做法：用 `doc media download` 下载原图，和本地原件比 SHA-256 一致后，用 `sheet media-upload` 重新上传原图，再把「原图+新图」一起写入，最后下载回来核对 | 原图内容不变，resourceId 会变 | 已验证 | 2026-11-23 / DB-SRC02 |
| DB-OP-05 | 等距检查：用 RectTransform.GetWorldCorners 换算到 Top 本地坐标，量相邻按钮的可见边缘间距，不要只看 anchoredPosition。从 AddBtn 克隆的 `Image (1)` 自带 1.2 缩放，首测间距只有 10.8，改成 1 后为 18 | 探针 probe/gaps.body | 已验证 | 2026-11-23 / DB-SRC03 |
| DB-ISSUE-02 | 阿语下 UIRoot 整体 scale.x=-1，面板上的 UIFlipToos 只在 Awake 时把已有文字翻回一次。UIMsgBox 运行时替换进来的按钮文字因此是镜像的（FB-02）。已在 ReplaceButtonPrefab 给阿语补加 UIFlipToos | 其他运行时实例化的 UI 也要同样处理 | 已修复（r5 通过） | 2026-11-23 / DB-SRC03 |
| DB-CODE-03 | 第 2 点战斗机制特性：DBTraitTypeCfg 类型 34~39（1034~1339），属性 21045/21046/21048/21049/21050/21047；服务端 `mplayer/battle_mech_prop_dpetbreed.go`（BattleMechProvider：委派龙的特性按 9011 白名单过滤后加给编队），`Play.DPetBreedRecomputeMechProp` 在委派/取消/遣散/刻印确认/特性转移/编队主将下阵替换后重算 | GM `bondmech_props <pid> [idx]` 会打「守护龙 id/特性/机制属性原始值」和编队级、出征快照三层 | 已验证 dev_NK-11040 | 2026-11-24 / DB-SRC04 |
| DB-ENV-06 | 实战对战用服务器 console（game/cmd/console，`go build -o /tmp/nk-mech/console ./cmd/console`；`--cluster=dev --passport=<新名> --gsid=2605` 建角，`--pid=N` 登录；非交互可用管道/脚本送命令，见 .tmp/nk11040-20261120/tools/con.py）。准备：两角色 `gm oneclickstrength 3` + `send LineupBuildOneKeyReq {}`；door `citymove <守方pid> <x> <z>` 把守方城迁到攻方旁（坐标与 CityNtf 同单位）；守方 `gm zeroshield`（每次被打后会再起罩，攻前重清）；攻方 `send NewTroopReq {lineupIndex:N,action:1,endCoord:{X:..,Z:..},targetID:<守方 cityID>}` | 战报：`send Mail2NdHeadListReq {boxId:5,startTime:<当前ms+60000>,direction:false,num:10}` 取 mailID，`Mail2NdContentReq {mailId}` 的 content.data 是 cspb.Mail2NdModules，BattleMechInfo 在其中一个 module；Unity 战报「详情」→「契约伤害」可看 | 已验证 | 2026-11-24 / DB-SRC04 |
| DB-OP-06 | 机制属性只在 PropF 重算时进编队；玩家离线时 GM 加载不重算，`bondmech_props` 会显示编队级为空，登录后正常（羁绊同样） | 判定前先让角色登录 | 已验证 | 2026-11-24 / DB-SRC04 |
| DB-OP-07 | 攻城后攻方编队兵力打空，再出征回 ErrCodeLineupPowerIsZero，`LineupBuildRemoveReq` 回 ErrCodeLineupPowerNotFull；多准备几支满编队（一键编队有 3 支），对照组用另一支编队 | 英雄自带机制属性会混进快照（编队 1 主将自带暴击、编队 2 自带连击），对照时先看「英雄级」层 | 已验证 | 2026-11-24 / DB-SRC04 |
| DB-OP-08 | Unity 以 console 角色登录：快速登录面板 InputField1 填目标 pid，点列表里任意已有角色条目即可（probe/fastlogin-267290-2605.sh）。**console 不要再以 Unity 当前角色登录**，会把 Unity 会话挤掉（r9 回归时踩到，Unity 停在掉线框，之后客户端读数是旧缓存） | — | 已验证 | 2026-11-24 / DB-SRC04 |
| DB-OP-09 | 本机访问 Google 翻译母表导出会超时（curl 307 后 60s 无数据），Editor 内 I18NBootStrap 一直 GoogleSheetIsDone=False。新 key 走 Jenkins K1_Build_Config_I18N_Mac（Config+I18N）同步到客户端分支后快进本地，Unity 读 tsv 即可显示 | 英/俄/阿未翻译时 tsv 里值为空 | 已验证 | 2026-11-24 / DB-SRC04 |
| DB-CODE-04 | 首批投放方案后特性类型为 34 连击值/35 暴击值/36 闪避值/37 额外伤害/40 暴击伤害(21051)/41 连击伤害(21052)；38/39 从表中移除，其多语言 key 已有各语种「反击/克制」译文，留给后续批次。客户端特性提示 `DPetBreedUtil.GetTraitDesc` 万分值用 `0.0#`、部队战力详情 `TroopPowerUI.FormatMechPropValue` 有第二位小数时精度 2 | 战报 BattleMechInfo 只列编队实际拥有的机制（r10 为 mechId 1~4）；暴伤/连伤是暴击/连击伤害分量，不单列 | 已验证 dev_NK-11040 | 2026-11-27 / DB-SRC05 |
| DB-ENV-07 | 2605 重部署（#12590）后旧 console 角色在 door 回 `mongo: no documents`，需要重新建角（pid 仍递增）。con.py 的身份参数要分成两个 argv（`--pid 267991`），写成 `--pid=267991` 会吞掉第一条命令 | 战报解码器需在 game 模块内编译：临时放 cmd/ 下 go build 到 /tmp 后立即删除源码 | 已验证 | 2026-11-27 / DB-SRC05 |
| DB-OP-10 | console 新建的角色要在 Unity 看守护龙，得先按 DB-ENV-01 解锁（finishall / tochapter 7 / dragonLvl 4 9），重登后打开主界面，客户端才会拉到 WhelpDict；不解锁时详情页全是 EMPTY 占位、IsOpen=False | 解锁前用 console 做的委派在解锁后客户端照常显示 | 已验证 | 2026-11-27 / DB-SRC06 |
| DB-OP-11 | 部队战力详情是 LoopListView：要看末尾的战斗机制属性，反射 `_loopListView.MovePanelToItemIndex(_listCount-1, 0)`，改 ScrollRect 位置无效；关闭时用 FullName `UI.TroopPowerUI+Layer`（按 Name=="Layer" 会命中别的类，重开不刷新）。暴击伤害一行包含服务端 ShowPower 自带的基础爆伤 0.2 | 邮件窗口可直接 ShowLayer<UI.Mail.UImail>，「战报」页签后按时间点开，详情→契约伤害 | 已验证 | 2026-11-27 / DB-SRC06 |
| DB-ENV-08 | 本机 k1_client 在 dev 与 dev_NK-11040 间切换要重导约 5500 个文件；后台 Unity 的 delayCall Refresh 不触发，要在 execute_code 里同步调 AssetDatabase.Refresh（mcporter 30s 超时但 Unity 会继续）。切换后编辑器里图集精灵 texture 为空显示白块，PackAllAtlases 无效，属环境问题，只影响截图观感 | Jenkins K1_Build_Config_I18N_Mac 可能因节点连 Google 超时失败（#1575），直接重跑即可 | 已验证 | 2026-11-27 / DB-SRC06 |

## 604 版本日 Unity 增量（2026-12-01，批次 v604-20261130-r1-claude 第四轮）

| entryId | 经验 | 证据边界 |
|---|---|---|
| DB-604-ENTRY | dev 合入后本人 2610 角色只需 door `tochapter <pid> 7` + `dragonLvl <pid> 4 9` 即 DPetBreedUtil.IsOpen=True（未做 finishall/oneclickstrength）；入口为训练主界面右下龙蛋气泡 DPetBreedBubble（tapxy 屏幕坐标约 850,1625），打开 UIDPetBreedMainWnd 并触发 HatchInfo/WhelpList/EggList 请求。 | 604，client 817ece3a，game e0fbf8a0 |
| DB-604-CHAIN | 龙裔重塑闭环：破碎大陆商店（KVK 任务商店货架 1003 第 51 行，NK-11214 恢复 VersionReward 80251017/80252027）买 100120006×1 → 详情顶部 TroopRerollBtn → 确认框 `BigYellowBtn2(Clone)` → TroopRerollAck 兵种变化、道具扣 1、飘字「重塑成功，兵种变为X」；道具为 0 时弹 UIComplementPop「获取道具」并列出破碎大陆商店来源（Itemaccess 已配，DB-ISSUE-01 的飘字兜底不再触发）。 | 604 |
| DB-604-MECH | 列表项 AddBtn 直达委派弹窗→「委派」→选择守护龙；委派后 door `bondmech_props <pid> 0` 可见 21045/21046/21051 进编队级与出征快照，与特性提示数值一致（万分值 200→2.0%）。 | 604 |
| DB-604-I18N | 当前 tsv 已有 DragonBreedTraitType_name/desc_40/41 的英/俄/阿译文（r11 俄语缺口已补）；本轮运行时只看简中。 | 604 tsv 层 |

## NK-11140 / NK-11139 游历中守护龙遣散增量（2026-12-07，批次 nk11140-20261207-r1，仅 Unity）

| entryId | 经验 | 证据边界 |
|---|---|---|
| DB-ROAM-DISMISS-01 | 游历中守护龙允许单只与批量遣散：客户端 `DPetBreedUtil.CanBatchDismiss` 与 `UIDPetBreedDisbandWnd.OnClickRelease` 移除 `IsOnHook` 拦截；`MDPetBreedMgr.OnDismissAck` 以回包 `ack.roamInfos` 更新 `ExploreStageSummaries`（同步修正原 `bindWhelpID == id` 误写 `roamWhelpID = -1` 的缺陷），按关卡派发 `DPetBreedExploreRoamInfoUpdate` 与 `DPetBreedExploreSummaryUpdate` 并刷新 HUD 气泡。 | NK-11140 Unity 实测通过（TC-1/TC-3）；client `dev_NK-11139`，game `ee2fc63be816`（2975） |
| DB-ROAM-DISMISS-02 | 跨关卡游历弹窗防护：`UIDPetBreedOnHookWnd` 的 `OnRoamInfoUpdate` / `OnRoamClaimResult` / `OnRoamChangeWhelpResult` 需校验 `m_Data == null \|\| info.stageID != m_Data.StageID`，防止打开 Stage A 游历弹窗时遣散 Stage B 游历龙误覆写 Stage A 界面。 | NK-11140 Unity 实测通过（TC-2） |
| DB-ROAM-DISMISS-03 | 游历产出结算防重复弹提示：服务端 `DPetBreedStopRoamOnDismiss` 通过 `AddAssets` 发放 `roamRewards`，客户端 `PlayerAssetsMgr.OnAssetNtf` 自动弹获得道具飘字，`OnDismissAck` 不再额外调用 `ShowRewardTips(ack.roamRewards)`。 | NK-11140 Unity 实测通过（TC-4，`21111002 +4`、`100120001 +17`） |
| DB-ROAM-GM-01 | 游历验收前置 GM 组合：`timeadd 48h`（Go `time.ParseDuration` 需带单位 `h/m/s`，纯秒数会报错）→ `finishall` → `tochapter 7` → `dragonLvl 4 9` → `dpetbreedAddEgg 1005 6` / `1006 2` → `dpetbreedQuickHatch` → `dpetbreedExploreProgressFull`；测试游历产出结算可在专属服执行 `timeadd 2h`。 | 专属服 2975 实测通过 |
| DB-ROAM-DEPLOY-01 | 个人远程服部署若报 `pprof http start failed: bind: address already in use`，可通过宿主机 `ss -tlnp` 查空闲 pprof 端口（`28000 + server_id`）并换空闲 `server_id` 重跑（本次 2970 端口冲突，切换 2975 成功）。 | 宿主机 172.20.90.39 实测 |
