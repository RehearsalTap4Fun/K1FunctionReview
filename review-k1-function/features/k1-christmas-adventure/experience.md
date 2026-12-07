# 圣诞二期大冒险：验收经验档案

| 字段 | 内容 |
|---|---|
| featureId | k1-christmas-adventure |
| 名称 / 别名 | 圣诞二期、圣诞大冒险、ChristmasAdventure、TeamMonopoly |
| 关联需求 / 分支 | NK-11020 / dev_NK-11010 |
| 档案更新时间 | 2026-11-27，Asia/Shanghai |
| 最近实际验证 | Unity历史50断言46通过4未通过仍保留；新配置后2961定向实况通过。小米13U Dev8879续验25通过1失败24待执行；反馈53定向真机通过并关闭。反馈54物理WiFi恢复后TCP长期Connecting，修复65e94748c442经生产源码测试/Unity加密重连/Android编译注入验证并推送，新Dev#612构建中，未计真机自动重连通过 |
| 维护源 | 本文件；原始证据不随 Skill 分发 |

## 再次验收先看

活动类型351按普通客户端活动注册，配置内容ID从当前活动读取，不能把9351写成代码常量；本期不做聊天分享。活动实例选择遵循项目普通单实例流程，测试旧轮次残留先核对后通过GM关闭，不增加节日实例选择逻辑。先按当前用户范围和实际源文档复核这些决定。

活动、游戏服分别有时钟；只推进活动时钟不能使棋盘进入BOARD。时钟、部署、角色、实例及共享分组必须在本轮重新核实与授权。历史服务器和角色不是可复用的操作许可。

必须先完成TEAM与保护期，再进BOARD、冻结、END、Close、新一期。逐阶段记录独立副作用；不能把GM结束替代自然生命周期，把Unity方法调用替代真机触摸，或把构建成功替代业务验收。

## 预检后文档确认标记（documentBaseline）

| 字段 | 内容 |
|---|---|
| status | needs_review |
| source | https://alidocs.dingtalk.com/i/nodes/93NwLYZXWygxlo9xs0yn4GPYJkyEqBQm |
| confirmedVersion | 未知，历史机器确认哈希没有保存 |
| confirmedAt / precheckRunId | 未知 / NK-11020-existing-development-checklists |
| currentVersion / checkedAt | sha256:a76f448792aeef3f8652dd85fc231d7c62dfffebb0925b15e40a61a113188169 / 2026-11-26T22:00:33+08:00 |
| evidence | S1 baseline-v6.json、prd-read.json；客户端 docs/plans/NK-11020/05-功能分支验收自测.md |
| reason / nextAction | 本轮已重新读全文，按确定规则继续独立验收；个人领取、团队贡献展示沿用用户后续决定。个人/团队奖品及回收数值、BP单付费与双付费差异待决定，不假造完整文档已确认。 |

## 来源与版本

| 来源ID | 日期 / 批次 | 冻结版本 | 定位 | 层级 / 可访问情况 |
|---|---|---|---|---|
| S1 | 2026-11-26至27 / nk11020-formal-20261126 | client 9cb9de206f59；server c964908be7bf；config 734c905f9018；protocol 7d175ed7e460 | FunctionPreview/.tmp/nk11020-formal-20261126；客户端 docs/plans/NK-11020/证据/正式验收-20261126 | Unity实际业务、协议、邮件、资产；本地原始证据不分发，非敏感证据已推送客户端分支 |

## 需求、代码与配置入口

| entryId | 入口与方法 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|
| CA-ENTRY | ActivityModuleMapper注册351、普通UIActivity创建；ChristmasAdventureConfig取当前Brief.ActvInfo.ContentID。棋盘配置ActvTeamMonopoly七张表按该键筛选，布局校验保留。下次从目标提交核对，勿假定所有场景9351。 | 已验证，S1普通客户端路径 | 2026-11-27 / S1 |
| CA-UI | client/Assets/k1/Script/HotfixScripts/K1D1/Code/UI/Activity/ActivityModules/ChristmasAdventure；prefab在Assets/k1/K1D1/Res/UI/Panel/Activity/ChristmasAdventure。各业务弹窗独立生命周期、UICodeGen强类型绑定；固定重复单元使用模板，奖励用RewardListUI/RewardItemUI。 | 已验证，S1；修改prefab需再核绑定、引用及实际入口 | 2026-11-27 / S1 |
| CA-END-CLOSE | RunAsync到当前Mount.EndTime返回；UIActivityChristmasAdventure.CloseEndedActivity只关闭仍持有该活动的UIActivityMain，11207走同一路径，提示King_War_actvalreadyend。 | 已验证，9cb9de206f59；Android尚未验证 | 2026-11-27 / S1 bug50-* |

## 环境与前置准备

| entryId | 方法 / 成功信号 / 副作用 | 状态 / 适用范围 | 日期 / 来源 |
|---|---|---|---|
| CA-CLOCK | 先读取实际游戏服和活动时钟、实例Start/TeamEnd/Protect/Settle/End/Close，完成check-advance后才推进。同步部署或重登不能代替时钟确认。未来配套排期GM返回ok后仍须等开启读回实例，不能直接认定已生效。 | 已验证，专属测试实例，权限每轮重核 | 2026-11-27 / S1 |
| CA-GROUP | 活动分组快照受实例开启时版本影响；GroupVer玩家字段在未组队时为占位，不等于实际GetServerVersion。异组夹具先核对实际group，恢复强制版本后现有实例快照仍可能保留。按原GM流程清掉明确旧测试实例。 | 已验证，S1跨服正反向邀请 | 2026-11-27 / S1 F02-* |
| CA-STRENGTH | 一键变强后正常重登同角色，核SID、城堡等级与活动资格。低等级角色可能被全局活动中心门槛拦截，不等于本期LevelCondition=0失效。 | 已验证，S1 | 2026-11-27 / S1 |

## 操作方法与结果判断

| entryId | 方法 / 完成信号 | 状态 / 边界 | 日期 / 来源 |
|---|---|---|---|
| CA-FIRST | 先记录未初始化角色普通骰库存，正常首入组队页，确认10骰；关开和正常重登不再发。新一期另核耗骰、伤害、格级、进度领取、组队、邀请、礼物和记录是否重置；旧期邮件仍可领取且防重。 | Unity已验证，原生真机待验 | 2026-11-27 / S1 F08-next-cycle-* |
| CA-MAIL | END邮件有午夜避峰延迟，部署版本ctl_mail可能等到00:10。等真实窗口后再判缺失；独立核双榜、个人/团队未领、结盟礼、配套未领、四道具回收。逐封对比actual attachment与资产差量，英雄奖励通过英雄数据通知核对，不能全用物品背包计数。 | 已验证，S1；延迟需按目标代码再核 | 2026-11-27 / S1 F08-* |
| CA-IDEMPOTENCY | 对已领取邮件、阶段奖励、结算重试做前后全量ID和资产对比。未进入活动者不假造首次赠骰欠款。GM追加结束后道具只能证明晚到资产夹具回收，不是实际网络延迟。 | 已验证，S1 | 2026-11-27 / S1 |
| CA-FEVAL | Feval远程只用简单表达式、私有成员、typeof及变量，不支持匿名对象、多语句或lambda；远程不用--eval/--file。手机ADB指定序列号forward独立端口，禁止误连Unity的本机9999。本轮Android同一TCP连接第2条起可能乱码，改每条表达式独立连接已实际稳定；比较运算不要假定解释器完整支持，按返回类型和值检查。 | Unity及Dev8871手机实际已验证；仅诊断，业务仍原生触摸 | 2026-11-27 / S1 |

## 界面改动与三语验收

本批次有新界面、布局与RTL，完整检查英、俄、阿。Unity实际覆盖TEAM、BOARD、结算和已结束提示，常规/长/窄屏；实际手机覆盖尚待执行，不能沿用Unity通过。

| entryId | 方法 / 观察 | 状态 / 下一步 | 日期 / 来源 |
|---|---|---|---|
| CA-RTL | TFWText阿语setter会把base.text改成shaped text，GetOnlyInputText也未必返回原消息。用UISingleFloatTips.GetMsg().Str核原文，再核实际可见label、preferred尺寸和截图，不能仅以原Unicode字符串比较判失败。语言恢复原语并重登核对。 | Unity已验证，不能替代手机RTL | 2026-11-27 / S1 bug50-ended-toast-languages-verified.json |
| CA-BACK | Unity本轮Main.SimulateKeyBack验证返回消费与重进；不是物理ESC。手机要实发Android BACK，尤其入场过渡期不能关闭下层活动中心。 | Unity已验证，手机待验 | 2026-11-27 / S1反馈47 |

## 反馈文档与字段准备

本轮私有experience-notes.md保存真实反馈链接和工作表标识，不将私有账号、工作表或授权迁入共享Skill。开发状态与验收状态独立；修复推送且实测通过才标开发完成，真机待验仍不能写整轮已完成。原截图保留；write-image会替换，缺稳定原resourceUrl时不得猜URL拼richText覆盖原图。

## 结果归档与过程文件清理

Unity正式报告已publish：50项46通过4失败，完整验收未通过。客户端S1路径保存非敏感报告与截图。运行台账仍引用原始本地证据，暂保留；未删除用户原件、配置、Unity工程或已有过程目录。手机及构建回执后续追加，不改写Unity历史结论。

## 历史问题、易漏场景与失效经验

| entryId | 现象 / 下次动作 | 状态 / 范围 | 日期 / 来源 |
|---|---|---|---|
| CA-BANNED | 永久封禁队友仍获得赠礼；原始历史伤害保留与过滤赠礼分开验证，封禁夹具已解除。 | 待服务器修复，S1反馈43 | 2026-11-27 / S1 |
| CA-BP | 实际Type69为免费+一档付费；PRD为免费+两档。单档内部购买领奖有效不等于两档需求通过。 | 待需求/配置决定，S1反馈46 | 2026-11-27 / S1 |
| CA-RECHARGE | 主活动真实END且过邮件避峰后，两段累充达档未领仍无补发，recharge_new缺OnEnd。过早检查只留历史，不能独自判失败。 | 待服务器修复，S1反馈49 | 2026-11-27 / S1 |
| CA-REWARDS | 个人/团队沿用旧奖组，回收四道具均10钻石；正式PRD奖品不符，不能自行猜数值。 | 待配置决定，S1反馈41 | 2026-11-27 / S1 |
| CA-FUTURE-FIXTURE | ForecastBeforeStart=0h的未来配套不应提前GM创建；正常trigger.checkState要求IsOpen。提前建实例会被客户端当ForeCast取得BP详情并飘11207，不能据此随意修改公共BP。精确关闭本轮未来实例、冷重登后正常主活动入口无该提示，到合法开始点再建配套。 | Dev8871手机已复核为测试前置问题，原图与更正记录留私有批次 | 2026-11-27 / S1 |
| CA-ANDROID-INPUT | 手机物理1440×3200、Unity渲染864×1920时，UICamera.WorldToScreenPoint取得逻辑坐标后转换为ADB物理坐标；输入后读实际回包/状态。候选排序可因在线状态或队伍变化而改变，每次动作先核当前玩家ID，不能按上次行号盲点。 | Dev8871手机实际已验证 | 2026-11-27 / S1 |
| CA-ANDROID-LOGIN | 开发快速登录准备时，DoConnectGate后的Auth回调本身可能自动DoLogin；再手动发一次会顶掉自己的连接，KickoutIsOtherLogin会让MessageMgr.Send静默返回。准备阶段用正常UnInit/Init和选择角色状态保证只发一次登录，之后核真实新Ack、Kickout=false和持续连接，不以旧PlayerID/IsLogin缓存判断连通。 | Dev8871手机已实际恢复并完成保护期交互 | 2026-11-27 / S1 |
| CA-ANDROID-SIZE | 只改ADB wm size时Unity可能仍维持原渲染尺寸，截图仅被拉伸，不算重新布局。测试夹具需同时设置渲染分辨率并回读Screen.width/height，触摸坐标按当前wm有效尺寸换算；结束恢复原物理覆盖和渲染尺寸。 | Dev8871英语组队页三种尺寸已核 | 2026-11-27 / S1 |
| CA-PLAY-IDENTITY | Unity停止Play仍可能残留LPlayer身份与旧活动对象。每次回归先核EditorApplication.isPlaying、实际Play时间推进、正确PID/SID与连接；启动Auth成功但停在选角时只发一次正常DoLogin，不能先手动Init尚未准备好的SDK账号。 | 新配置2961真实Play已核；不把缓存探针作为运行通过 | 2026-11-27 / S1配置更新回归 |
| CA-ANDROID-CENTER | RectTransform轴点未必是按钮可点中心。先取rect.center，经TransformPoint及UICamera投影，再换算ADB物理坐标。Feval的TransformPoint需显式Vector3，不能依赖Vector2隐式转换。首次未命中的取消操作保留诊断，成功后重新留证。 | Dev8878真实取消/空白/系统返回已核 | 2026-11-27 / S1精准骰七次 |
| CA-PRECISE-DESTINATION | 精准骰投影列表在带幸运宝箱时含额外展示对象，列表下标不能直接当步数。测试按Destination格ID定位并核只读EventSystem命中后才发送ADB；UI外观与服务端七次1/2/3/4/5/6/6步分别核对。 | Dev8878七次实际Ack一致 | 2026-11-27 / S1 |
| CA-ROLL-TIMEOUT | 正常自动投掷短暂断线时，服务端第149颗可能已结算，客户端30秒取消被活动转为TimeoutException。对预期超时不得LogException弹原始异常框，也不得盲重发；停止自动并用NeedsRefresh取权威Info。Unity测试可在OnBeforeNotify临时删除且仅删除匹配本次RollReq的监听，保留服务器结算，finally移除拦截。 | 反馈53：修复62f0f26c575c Unity耗骰7→8刷新后手动8→9、普通10→8，无Exception且两条实际Ack；Dev8879真实延迟服务器32秒超时恢复及后续手动投掷585→586→587通过，53已关闭；夹具不是物理断网。实际WiFi另立54，不混同 | 2026-11-27 / S1 |

| CA-TCP-PENDING | BeginConnect在移动网络切换时可能长期无完成回调，必须有有界期限并取消pending socket；旧attempt迟到不能写新连接State。直接源码Timer/loopback测试仅验证网络边界，必须再用新基础包物理WiFi恢复验证。Unity正常重连测试应快照不可变耗骰值，Info对象会随Ack变更，持有引用再比较会误判。 | 反馈54修复65e94748c442已推送；Unity11保持11后UI到12、Android编译/注入通过，新Dev物理WiFi待验 | 2026-11-27 / S1 |

## 可复用脚本

暂不分发带固定账号的本轮脚本。通用入口沿用根scripts/runtime_acceptance.py与其publish；publish的--output为目录，报告在summary.html。next/check-advance不会自动写--output指定文件，须捕获stdout作为推进回执。原始console登录包含payToken，归档先解析/脱敏，只移除secret不足以安全分发。

## 更新记录

| 日期 / 批次 | 条目 | 原因 / 未闭环事项 |
|---|---|---|
| 2026-11-27 / S1 | 首次建档，上述CA-* | 根据实际Unity证据、公开代码定位和当前未通过项沉淀；文档needs_review、真机待验，不写完整通过。 |
| 2026-11-27 / S1续验 | 新配置、真实Play身份、原生点击中心、幸运箱投影与反馈53 | 沿用现有档案，补充可复用定位经验；18项真机通过、1项失败口径按当时台账，新包仍在构建，不关闭53或重写历史Unity结论。 |

| 2026-11-27 / S1续验2 | 反馈53真机通过、54独立TCP挂起及测试基线引用 | 实际小米25通过1失败24待执行；54新Dev构建中。HUD活动图标位置受城堡/活动集合影响，按当前截图或绑定投影，不复用其他角色的固定坐标。 |


## 2026-11-27 S1续验3：真实WiFi、语言与赠礼

- Dev8880真实WiFi断开8秒/20秒后自动恢复，4次实际投掷Ack一致，54已完成并回读；原8879失败历史保留。
- 52仍待新基础包：销毁后的编队UI回调先判Unity对象null，正常ReStart用Debug日志；Unity实际俄语自动重登与非Development编译注入通过。
- Mac#614参数DevelopmentBuild=false，但AOT采用编辑器残留Development=true导致IFix内部方法上限；#612成功AOT无该标记。20c22a109cfb显式传准备参数并应用，4个Python回归/Unity编译通过，新包队列10758。不要删InjectFix白名单绕过。
- 活动InfoReq不是无副作用观察：服务端PackInfo调用TakeGiftUnshown并清空摘要。收礼弹窗前不要用控制台Info抢先消费；资产只读观察不影响摘要。
- Feval无三元表达式；动效只读采样用m_ActiveEffects.Count，真实连续帧按视频自身开始时间定位，不按异步控制台返回时间猜片段。
- 实际同服/跨服来礼、单/双离线汇总、2961暂停22秒恢复、重复客户端Mate通知故障注入不加资产均通过；帮助空/43条记录通过。真机31通过19待完整验收，不把客户端通知注入当真实网络重复包。


## 2026-11-27 S1续验4：改为仅Unity

- 用户明确不再需要真机验收，原device32通过/18待验冻结，本轮Unity-only；手机暂停guard保留，不调用ADB/Feval/录屏/安装。
- Unity-v7保留原50项：46项旧证据按差异继承，4项失败不改写；新增语言、当前棋盘、返回3组实际通过，不把49机器通过数写成本轮新测49项。
- 产品英语/中文确认自动重登267741/2961通过，无追加登录；实际编队行0，销毁后回调夹具另记，不冒充原真机3行。#52按Unity限定范围回写，未重新测试新包。
- CaptureScreenshot在帧末取图；抓图后立即点下一页签会混入下一次过渡，需等待至少两帧再继续输入。稳定帧双榜选中蓝/未选灰正确；不要据采集时序误判业务耦合。
- 重登后礼包/离线收益可能延迟显示，命中Mask时先截图核对并正常关闭，不穿透执行。中文语言项在列表底部，先滚到可见再点击。
- 本轮实际普通12→13、精准13→14只扣对应1颗；5/7档、双榜四组合、8类弹窗及动画返回/正常重进通过。未修改客户端业务代码。
- 43封禁赠礼、49累充结束补发仍是服务端失败；41/46数值/档数按用户决定暂缓。当前服务端de8bc31对应业务文件与旧c964908相同，不能因重新部署而当作修复通过。
- 控制台全局NoDisplayedInMessageBox的CItem11151001缺配置仍保留，不声称全局零错误。本轮原Unity保留中文BOARD，无自动投掷；没有新增临时Library可回收。

## 2026-12-01 新反馈81/84–87定向续验

- CA-INVITE-CACHED-ROWS（已验证，Unity）：缓存弹窗释放时清空外部动态行集合；否则新绑定接上旧Rows会把旧页签按钮留在后续行。实际五条收到邀请、候选过滤变三条、接受后空列表及三次空态重开均验证，关闭后克隆行清零。反馈81/84修复238230348a63已推送，线上已完成/已通过。
- CA-INVITE-COUNT-LIST（已验证，当前服务端）：接受/拒绝后服务端未必向操作者再推计数。客户端以完整收到列表的真实回包数量校准，并用邀请revision保护请求期间的新通知及并发Info刷新；不依据空UI猜计数。不声称改过服务器。接受、拒绝后真实列表空、计数0、页签红点消失均验证。
- CA-TEAM-NEW-ROLE-GATE（夹具边界）：新角色服务器关卡GM更新后，旧活动中心本地关卡缓存可能仍为0。将缓存临时对齐真实服务端进度只能作为独立UI前置，退出角色前恢复；不能计作正常新账号解锁通过。
- CA-TOOLTIP-LONG-LOCALE（已验证，Unity）：规则文字按实际语言preferredHeight核对，俄语三行曾超过140px，改为200后中/英/俄/阿四语常规与长屏实图复验；公共物品提示要等dialogController里的真实气泡出现再截图。宽奖励夹具至少8件、实际拖至末项并点击提示，最后恢复正式数据重开无残留。反馈85/86及55修复c3c0443ea774已推送、线上已通过。
- CA-DYNAMIC-PROGRESS-COUNT（已验证，Unity，配置1c951909a）：实际个人奖励21档、团队7档，不能沿用旧文档5档做截断断言。配置数量与旧文档差异留策划对齐；行数、克隆数、末档和关开复用分别取证。后续6a6ab5b8a又改阈值，数值结果需按新配置重验。
- CA-ANDROID-COMPILE-ONCE（已验证，工具方法）：非Development的Android脚本编译96程序集、项目InjectFix注入实际通过；EditorApplication.delayCall未及时执行时，先核对唯一自有回调和既有回执再执行，避免重复覆盖。当前Editor目标iOS不妨碍显式Android CompilePlayerScripts；此证据不是新APK运行通过。
- CA-LANDSCAPE-ADD-PROXY（部分已验证）：新增景观21/22沿用20号导入/材质，通过Unity导入PNG、复制代理并保存Sprite引用，两个既有目录图集重新打包且CanBindTo四张Sprite。独立临时场景普通/选中态真实渲染通过；不等于真实解锁、升级、摆放通过。资源e667487950e2已推送。正式配置6a6ab5b8a、官方转表/i18n1635、生成物5cac4bf828c0已刷新；三台自有服进程/心跳/端口及时间保留已核，真实入口仍待验收。
- CA-EDITOR-SYNC-MODAL（待恢复）：自有Editor重启后Agent Linker的初次同步DisplayDialog会挡住MCP初始化。MCP/窗口控制都超时时请求用户点“稍后”，不要点击同步或绕过修改项目规则；其他Unity工程保持不动。

本轮当前仍为正式验收续跑，OPPO新包与完整生命周期未完成；反馈43按用户确认允许封禁角色收礼，49按用户明确排除，不把这些历史规则冲突重新列成待确认。原始证据及各在线回读在当前FunctionPreview私有续测目录；可审阅副本位于客户端docs/plans/NK-11020/证据/新增反馈81-87-20261201。


## 2026-12-03 NK-11247个人进度独立领取专项

- CA-PERSONAL-INDEPENDENT（8971原生真机已验证）：个人已达标档位不可套用previousClaimed；仅团队保留顺序。17颗、前两档未领时，首档2/2、二档15/15都绿色可领取；原生先领935102成功、935101仍未领。正常关开取新Info仍保留，已领灰按钮重点击未增加物品或英雄实例。QA修复002f85dc7684，开发分支同步2fe8d92389eb；未凭开发分支已推送声称已合dev。
- CA-GM-PRECONDITION-REFRESH（已验证）：GM rollmany消耗真实骰子但页面Session.Info可能仍是旧值；它只作角色前置，正常返回城市并从HUD重进取得Info后再验收。不要据旧缓存判定耗骰失败，也不要把GM17次记成原生玩家投掷17次。新实例按已授权的独立起点进入BOARD，无需改全服时钟；当前正式基表TeamDurSec=172800、ProtectDurSec=7200，保护期包含在组队期尾部，以运行配表为准。
- CA-HERO-REWARD-COUNT（计数陷阱已纠正）：21110639的Class=item_hero，效果acquire_hero639，不保留在普通背包；GetItemCountByID返回0不是丢失证据。原生实际领取返回10英雄、20潜能石、4宝箱、1普通骰；后三项袋差量精确，英雄领取前实例数未采集则不声称独立差量已测。重复点击前后可以对全体英雄实例ID集合取快照；不要把某个HeroData.HeroIDs字段的0当全部实例数量。
- CA-BETA-ROUTE-IDENTITY（已验证）：GetCurGateAddress会轮换/滞后，实际连接以GameServer.LastServerAddress和正常SDK的角色/SID共同核对。Beta与Dev可存在同号服，不将Dev宿主查到的同号容器当Beta目标。先正常重新连接可恢复一次平台认证失败，不改快速/强制登录身份。
- CA-ANDROID-TRANSFER（已验证，工具方法）：PC到发布机下载很慢而测试手机直连正常时，可通过明确绑定的自有手机网络读取同一原HTTP包，ADB exec-out无PTY转发原字节；核Content-Length、ETag、已取得分片、完整SHA256、APK版本及原签名后才安装。此为下载方法，不改变设备网络配置，不用截断/修改APK代替原包。

本次仅用户指定Bug真机复验，5条专项断言通过；不改写NK-11021完整生命周期、结算回收、下一期及适用多语的历史待验。当前入口资源显示正常但沿用设备缓存，不能概括整包资源收集完整。完整需求文档未在本专项重做预检，机器fullyAccepted=false保留。原始图、回执和在线回读在本机私有8971-oppo2910-personal-claim-20261203批次目录；不随Skill分享账号、测试服分配或凭证。
