# FTE版本选择与新手引导：验收经验档案

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-11-04）：Unity5通过1失败；重复14301消除、自然101完成/二次防重和强化详情真实ESC重开通过；FTE版本重叠及OPENING_CG自然错误仍在，标题基线待确认

| 字段 | 内容 |
|---|---|
| featureId | k1-fte-guides |
| 名称 / 别名 | FTE版本选择、新手引导、D2NewGuide、首次三选一、UIEnhanceCard、OPENING_CG |
| 关联需求 / 分支 | NK-10903 / dev；配置修复提交 fffb02c65b0890eb715cd29042de1dda8ad1b7d6 |
| 档案更新时间 | 2026-11-04，Asia/Shanghai |
| 最近实际验证 | 2026-11-04，版本日 mainline_regression，仅Unity；600-27发布5通过1失败，未通过；非完整双路径验收 |
| 维护源 / 在线地址 | 本地 features/k1-fte-guides/experience.md；无独立在线经验维护源 |

## 再次验收先看

- 历史通过不能直接填为本轮通过。先核真实 LoginAck、角色归属、配置组、D2NewGuide 实际载入路径、FTE版本与首次资格，再自然推进开箱，不用 guidedone、内存改完成态或直接 Show/RunGuide 替代产品触发。
- 此批已证明 Group10 删除14301后，UIEnhanceCard首次启用行仅保留101；自然对话101可完成，真实下一箱不重复101。普通手势引导与101对话分开识别，不能因屏上仍有手势判重复101。
- 该批正常登录仍有FTE服段重叠/多版本命中和OPENING_CG解析失败，故600-27未通过。源表修正必须走正式XLSX→导出→导入，不手改客户端bytes/TSV来消错。
- 已删ID的缺失日志可能来自探针默认带日志查询，须看完整调用栈。主动查询14301引发的NoDisplayed不算自然产品错误。
- 正常强化详情实际ESC、HUD恢复和原入口重开已验证；首关当时没有退出整关按钮，不把弹层返回扩写成完整关卡退出验收。
- 身份绑定执行脚本、原始回包、具体角色和反馈表地址仅留本轮目录；本档案不保存账号快照或历史授权。暂无可直接分发的去身份模板脚本，后续按下方方法复用并核新版本接口。

## 预检后文档确认标记（documentBaseline）

| 字段 | 内容 |
|---|---|
| status | needs_review |
| source | [NK-10903 快速任务：修复引导配置报错](https://jira.tap4fun.com/browse/NK-10903)；basisType=jira_title |
| confirmedVersion | 未确认；留空 |
| confirmedAt / precheckRunId | 无完整需求确认或预检文档确认批次 |
| currentVersion / checkedAt | 1f3f1c5285e08a094c57af73db4c76b1b72afb98af62e0268f234770ca6052e2 / 2026-11-04T13:17:41.763927+08:00 |
| evidence | 来源S1中的plan.documentBaseline与原Jira读取source.json |
| reason / nextAction | Jira正文空、无关联/附件；本轮按标题最低范围及正式源变更验收，未伪造完整PRD确认。完整产品规则补齐后只对齐受影响部分；当前不得称完整需求通过 |

## 来源与版本

以下来源位于 `FunctionPreview/.tmp/k1-600-round-20261103-2128/`，不随Skill分发；接收者机器不存在时保留历史记录，当前适用性待复核。整理日期不改变实际验证日期。

| 来源ID | 日期 / 批次 | 版本 | 文件定位 | 验证层级 / 可访问情况 |
|---|---|---|---|---|
| S1 | 2026-11-04 / 600-27 | Client实际07e959519e793439ba4416fa7c794c554bf5bd25 + 用户批准的本地无效using删除；源码基线90abb924cd5a32ed20b1de5e5d7a5cfbdaa2dd3c；Server1deeaf9332bf677094853e9c2a798c3bb8acb20f；Configebdfe05f07745d86184fe5a6f7af3c3dd0cdf178；正式转换1322 | runtime/600-27/published-20261104-1335/runtime-result.json、summary.html；runtime/600-27/source.json | 已发布Unity运行结论，5通过1失败；fullyAccepted=false、titleScopedAccepted=false |
| S2 | 2026-11-04 13:35:21+08:00 | 同S1 | 600-27-result-readback-20261104-133521.json | 版本行回读状态“未通过”，描述与5通过1失败一致；私有表身份不写共享档案 |
| S3 | 2026-11-04 / Group10实际旅程 | 同S1，真实本人角色本轮绑定 | bridge/group10-new-role-effective-preflight-1.json、group10-level1-live-dialog-2.json、group10-normal-complete101-ack-1.json、group10-normal-select-card5-3.json、group10-second-chest-dialog-1.json、group10-second-chest-cards-1.json；ui/active-cn-20261104-052109-908.png、active-cn-20261104-052511-274.png | 真实首次资格、自然101、SetFTEProgressAck成功及后续状态/二次牌面；两图已看 |
| S4 | 2026-11-04 / 登录与根因 | Config同S1；FTEVersion.xlsx SHA256=9f03b4a4afbd5b2ced1ead54d2659d8668abd596e82061ec1deadcf087e6fb0c，与冻结Config的LFS oid一致 | ui-cases/g27-log-evidence.json、g27-fte-source-evidence.json、g27-first5-recommendations.json；unity.log | 日志与只读正式源证据；FTE错误自然发生，14301查询错误为探针诱发 |
| S5 | 2026-11-04 / 返回与清理 | 同S1，Unity正常强化详情 | runtime/600-27/native-escape-receipt.json；bridge/group10-detail-after-native-escape-inventory-1.json、group10-normal-detail-reentry-inventory-1.json、group10-guide-observer-cleanup-1.json、group10-detail-cleanup-1.json；ui/active-cn-20261104-053151-387.png、active-cn-20261104-053215-326.png、active-cn-20261104-053233-679.png | 真实原生ESC后详情关闭/HUD正常，原入口重开成功；Computer Use reset和FTE观察器注销完成 |

## 需求、代码与配置入口

以下Client路径相对 `client/Assets/k1/Script/HotfixScripts/`；行号是该批版本线索，版本变动先核符号。

| entryId | 入口 / 线索 | 用途及下次动作 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| fte-effective-group | Guide.FTEGuideVersionService.GetEnabledD2NewGuides()；Cfg.Helper.CfgServerMultiConfigHelper.GetCfgAssetPathInfo(typeof(Cfg.G.CD2NewGuide))；Game.Config.MetaConfig.TABLE_CONFIG | 以实际对象核Group10/custom10 bytes，而非只看磁盘导出；筛TriggerType=2、TriggerParam=UI.UIEnhanceCard，应恰1条101 | 已验证，Group10同S1 | 2026-11-04 / S1,S3 |
| fte-source-delete14301 | 正式 custom/10/Guide-10.xlsx / D2NewGuideCfg；修复提交fffb02c65b08… | 只读确认101保留、14301移除，再核实际导入；正式源与运行对象分开记 | 已验证，删除重复行及运行生效；不是完整引导配置无错 | 2026-11-04 / S1,S3,S4 |
| fte-version-resolver | Guide/FTEGuideVersionService.cs ResolveVersion(:91、:143–171)、DefaultVersion=1(:51)、BeginSession(:243) | 多个匹配版本会记录错误并回退1，activeVersion1不等于服段配置本来正确 | 已验证，源码+真实登录 | 2026-11-04 / S4 |
| fte-opening-key | UI/NewGuide/DialogGuideMgr.cs TryTriggerPreGameCG(:161–172)；FTEGuideVersionService.TryResolveTarget(:596–602)、BuildMissingCompatibilityMappings(:608)、LegacyGuideMappings(:874) | 开局关卡<=0会解析OPENING_CG；先查activeVersion或通用0映射，兼容表也要核，不能只确认Guide91存在 | 已验证，源码+自然调用栈；修复后需重新登录实测 | 2026-11-04 / S4 |

## 环境与前置准备

| entryId | 条件 / 准备方法 | 完成信号及副作用 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| fte-first-eligibility | 本轮确认的独占测试服、本人正常角色；保留真实FTE进度，无GM跳进度 | FTEProgressService.IsInitialized=true；IsGuideFinished(D2NewGuide,101)=false；DialogGuideMgr._firstOpenUIs不含UI.UIEnhanceCard；MRogueLikeLevelMgr.IsAutoBattleEnabled=false | 已验证，真实首次；角色/SID每轮重新绑定，不继承历史许可 | 2026-11-04 / S3 |
| fte-init-log-window | 从该次LoginAck起界定日志窗口，完整查FTE错误、服段overlap/multiple、OPENING_CG和NoDisplayed，而非仅搜TriggerParam | 有具体时间、行、调用栈，并区分自然路径、探针诱发、视觉渲染错误 | 已验证，查错方法；无目标重复症状不等于整个初始化无错 | 2026-11-04 / S4 |

## 操作方法与结果判断

| entryId | 前置 / 入口 / 参数 | 完成信号 / 异常处理 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| fte-natural101 | 首次资格成立后点真实挑战入口，正常战斗到强化箱，UIEnhanceCard自然出现 | DialogUI._data.Id=101、DialogueTxt=DragonGuide_101；本次首次牌[5,3,4]；看真实截图，不能直接Show/RunGuide造前置 | 已验证，仅该批正常首关路径 | 2026-11-04 / S3 |
| fte-complete-and-no-repeat | 对已捕获的真实101继续按钮按原监听正常点击，随后选真实卡继续战斗再等自然强化箱 | SetFTEProgressAck.errCode=0；101完成态false→true；选卡收集[]→[5]、弹窗正常关闭；下一真箱[1,2,8]，DialogUI列表空且101仍完成。Ack没有guideID，必须联合受控点击与完成态关联 | 已验证；不能把缓存中的第一次牌面当第二箱 | 2026-11-04 / S3 |
| fte-detail-native-return | 战斗HUD真实英雄ClickEvent打开UIGamePlayEnhanceHeroDetailPopup，短时原生ESC后复读弹层栈，再从相同HUD入口开 | 详情关闭、HUD/战斗正常；原入口重开同类型详情；随即Computer Use reset释放，最终仅MCP关闭详情作清理 | 已验证，返回范围仅强化弹层，未证明整关退出 | 2026-11-04 / S1,S5 |
| fte-query-deleted-id | Config/CfgH.cs的I(int,bool showLog)默认记录不存在ID；缺失日志需跟踪调用者 | 本批日志1959072在13:16:48.795报14301不存在，栈1959077 CfgH.I→1959078 MCPDynamicCode.Execute，对应preflight主动查询。后续存在性探针改用无日志查询/已有RawList，按实际API核签名 | 已验证，探针诱发来源；无业务代码修复授权 | 2026-11-04 / S3,S4 |

## 界面改动与三语验收

此批为删除重复引导配置，无新增文案或布局。按适用性不机械追加三语/尺寸专项；实际中文1080×1920观察首次101对话、二次牌面和强化详情返回。不宣称英俄阿或其它尺寸已验证，也不将其它功能历史语言结果套入本项。未切换语言，保留原cn。

## 历史问题、易漏场景与失效经验

| entryId | 现象 / 易漏场景 | 结论边界 / 下一次动作 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| fte-overlap-versions | FTEVersion.xlsx/FTEVerGroupCfg第11行version3=[2910-2916]与第13行version5=[2903-2929]重叠；另与2、4也有交集 | 同S1正常登录13:16:12.134三条overlap，日志LF行1915716/1915751/1915786；13:16:12.136行1915821匹配3/5，退回1。修正式源并正式导入后重新验证，不能只隐藏日志 | 已验证问题，未修复/待复验 | 2026-11-04 / S4 |
| fte-opening-mapping-gap | FTEMappingCfg第9行OPENING_CG仅[2,3,4]→91，缺1/通用0；LegacyGuideMappings无OpeningCG | 自然登录13:16:14.037行1945354未解析，栈来自GSGamePlay.Enter→DialogGuideMgr.TryTriggerPreGameCG。与前条形成明确数据/选择链线索；目标版本选择和映射产品规则仍需正式源决定，档案不自动决定如何改表 | 已验证问题与源码链，修复方案/复验待办 | 2026-11-04 / S4 |
| fte-purple-background | 首关背景紫粉；日志1981855/1981860：K1/Unlit/TextureShadow d3d11 shader第49行ComputeScreenPos/pos错误 | 与引导断言分别记录；shader条目无独立时间戳，最近前文13:20:36.411仅上下文。没有自动修改shader，不作为目标修复通过证据 | 已验证现象/报错，完整渲染归因待验证 | 2026-11-04 / S3,S4 |

## 反馈来源与收尾

版本进包行已回读为未通过，摘要与5通过1失败一致（S2）。具体反馈文档/工作表身份保留在本轮私有回执，不复制到共享Skill；后续按私有交接核权限和源行，不新建重复来源。

本批正常首关进度、101完成及正常选卡养成保留；无GM清FTE、跳进度或清档。FTE观察器已注销，Computer Use原生控制已reset释放；详情清理后正常战斗继续。此处不是本轮过程文件删除证明；所有仍被发布报告、失败复验或机器台账引用的证据保留，没有执行删除。

## 可复用脚本

暂无随Skill分发的通用模板；本轮group10*脚本绑定身份与单次观察器，仅保留FunctionPreview本轮目录，不复制入features/scripts，不创建空脚本目录。上表中的API与控件方法可作下轮定位，需在新run中按新的角色/SID、版本与授权生成受控执行副本。脚本保存、编译、执行与业务通过应分别留证。

## 更新记录

| 日期 / 批次 | entryId / scriptId | 新增原因 | 依据 / 未闭环事项 |
|---|---|---|---|
| 2026-11-04 / 600-27 | fte-effective-group、fte-source-delete14301、fte-version-resolver、fte-opening-key、fte-first-eligibility、fte-init-log-window、fte-natural101、fte-complete-and-no-repeat、fte-detail-native-return、fte-query-deleted-id、fte-overlap-versions、fte-opening-mapping-gap、fte-purple-background | 首次登记稳定FTE引导功能档案，保存已发布Unity5通过1失败和可复用定位 | S1–S5；文档needs_review、两项自然配置错误待修复/复验；没有提交或推送授权 |
