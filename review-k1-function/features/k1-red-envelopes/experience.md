# 红包：验收经验档案

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-11-03）：旧生成误归因更正保留；实际150成功/151拒绝、0不限151实领、独立性及收尾闭环；10用例7通过3未通过/2项显示问题；标题级、周切未验

featureId：`k1-red-envelopes`。别名：RedEnvelope、Maxtimes、每周领取限制、城堡等级红包。关联 NK-10873（配表）与 NK-10874（服务器实现）；维护日期 2026-11-03（Asia/Shanghai）。本档案保留入队依赖/语义审计，并追加本轮已完成的真实领取与UI取证方法；不代表整项验收通过或本轮已交付。

## 再次验收先看

版本行“已合进 dev”可能仅描述其登记的配表工单。先追字段生产和消费链，找到关联实现单，逐端核 MR/head/merge 在实际部署 SHA 中的祖先包含；区分配置已合、实现已合、实际已部署及正常协议已验证。子任务/issuelink 没有关联不证明不存在依赖。

“每周领取”与“升级生成”是不同业务。不得用同一发送者反复升级是否继续生成红包，替代领取者开红包的每周次数上限验证。历史误选断言和旧版实验继续保留，但不能当作未部署功能的业务失败。

## documentBaseline

- status：needs_review。
- source：https://jira.tap4fun.com/browse/NK-10873 、https://jira.tap4fun.com/browse/NK-10874 。
- confirmedVersion / confirmedAt / precheckRunId：未建立正式产品文档确认标记，不补造。
- currentVersion / checkedAt：2026-11-03复读NK-10874，业务字段/评论内容指纹 `36aeee89e97e511041c18db01e1d59f1a6f0654c1162e8dc7117f60f1eb8b8b8`，与先前来源语义相同；证据S600-R2-SOURCES。历史S600-RED审计继续保留，不以工单完成时间代替版本。
- reason / nextAction：本轮已授权含服务器领取规则，用户明确周一UTC0且本轮不改时、周切另验；原单仍仅标题级，未建立precheck_confirmed，过滤/列表可发现性等未定义口径分开保留。已完成片段与尚在收尾的batch2/cleanup分开，不能写完整需求通过或整项已交付。旧S600-RED阶段窗口待确认的记录保留历史时态。

## 来源与版本

原始证据和身份不随 Skill 分发。下列本地索引已在维护时读取；接收者缺文件时标来源不可访问并重新核对，不沿用历史部署或权限。

| 来源ID | 日期 / 层级 | 版本与本地定位 |
|---|---|---|
| S600-RED | 2026-11-03，实际 API、源码/配置差异与 Git 祖先审计 | `FunctionPreview/.tmp/k1-600-unity-20261103/redpacket-eligibility-audit/README.md`；同目录 `server-commit-parent-chain.json`、`gitlab-3469-mr1634.json`、`gitlab-3468-mr1654.json`、`NK-10874-live-readonly.json`。配置合并1d42a49cc9035ad4d4681016dd09ac25e0e893ae；冻结服务端e116bcec247456366d2c1a5d466f2942df41d803不含其后代实现合并ba9bb5246755912eaa70ed1e714c287d0acfce10 |
| S600-CORRECTION | 2026-11-03，范围更正与旧记录保留 | 同批次 `redpacket-prerequisite-correction/decision-and-correction.json`、`semantic-evidence-supplement.json`、`superseded-failure-report/`；旧 `redpacket-runtime/` 只保留当时生成实验，不能解释为领取限制失败 |
| S600-R2-SOURCES | 2026-11-03，实时原单/MR、正式Excel与冻结源码 | `FunctionPreview/.tmp/k1-600-redpacket-claims-20261103/requirement-audit/README.md`、`requirement-audit.json`、`content-hashes.json`；server ba9bb5246755912eaa70ed1e714c287d0acfce10；config dd67969fe12e57d7eb2a0728f1eefbb30a47c21c；client a686615f026f20f7afdbc87a23ea7cf1d03fd470 |
| S600-R2-DEPLOY | 2026-11-03，实际部署关联gate | 同批次 `actual-deployment-commit-gate.json`：parent12208/child11685关联ba9镜像及完整构建SHA，git祖先核对；不是独立完整二进制签名 |
| S600-R2-CONSOLE | 2026-11-03，真实正常协议/计数/资产/实体 | 同批次 `console-runtime/batch0-summary.json`、`local-verification.json`、`evidence/`、`report.md`；只引用已完成batch0，不导入尚在收尾的batch2结论 |
| S600-R2-UNITY | 2026-11-03，真实业务/UI三语/原生ESC片段 | 同批次 `ui/protocol/actual-events.jsonl`、`ui/ui-review.json`、`ui/rejection-{en,ru,ar}/`、`ui/ar-ratio-observation.json`及对应原图；`observe-and-click151-{en,ru,ar}.cs.txt`是私有实际执行副本，模板说明登记哈希 |
| S600-R2-SCOPE | 2026-11-03，用户窗口决定与静态补验范围 | 同批次 `week-scope-user-confirmed.json`、`requirement-audit/week-body-and-static-followup.json`、`requirement-audit/history-scope/history-list-vs-detail-scope.json`；周切未执行，不推导整项通过 |
| S600-R2-CLOSURE | 2026-11-03，完整本轮限定范围运行与收尾 | `FunctionPreview/reports/k1-600-redpacket-claims-20261103/runtime-result.json`；本轮私有目录的 `console-runtime/batch2-local-verification.json`、`root-final-evidence-audit.json`、`cleanup-preparation/final-restoration-verification.json`、`feedback/final-online-verification.json`；10用例7通过3未通过，2项唯一显示问题，不代表完整需求或跨周通过 |

## 已验证审计方法与待运行事项

| entryId | 方法 / 结论 | 状态、适用范围及下次动作 | 验证日期 / 来源 |
|---|---|---|---|
| red-envelope-cross-end-containment | 配置单 NK-10873 的 MR1634 已合，不能替代服务端 NK-10874 的 MR1654 是否在部署版本内。核原单组件、评论/关联单、同字段消费者、MR 状态和实际 Git 祖先链；关闭且未合的 MR 不能当实现已合 | 已验证资格错误及依赖审计。未来每轮逐端重核实际部署；缺必要实现时暂停依赖它的业务断言，保留独立可验的配表交付，不按整项功能失败收尾 | 2026-11-03 / S600-RED |
| red-envelope-claim-not-generation | 正式 RedEnvelope.xlsx 的 Maxtimes 注释写“7日触发次数限制”，服务端 MR1654 的真实消费者却在 `game/chat/internal_chat/ctl_redpacket.go` 的 OpenRP 领取链；`gdconf/conf_redenvelope.go` 加载 Maxtimes，`game/rds/redpacket_helper.go` 按领取者和配置ID记数 | 已验证源码/语义范围。反复升级生成第151个红包只证明生成侧，不能证明每周领取达限失效。重新验收应走正常开红包/领取入口，联合真实资产、计数和显示验证边界；不得重置被测次数或直调奖励函数代替入口 | 2026-11-03 / S600-RED |
| red-envelope-week-window-baseline | MR1654 实现采用周一 UTC0 的分周 key，达限回滚名额并过滤部分显示；这些是实现事实 | 待验证产品边界及本轮运行覆盖，不从实现倒推正式七日需求。先确认窗口和适用范围，再核部署、配置加载与合法领取前置；未经授权不改时间/全局状态 | 2026-11-03 / S600-RED |
| red-envelope-invalid-result-correction | 保留原始实验和首次入队判断，不用事后新 API 倒填为开测前已知；新发现缺依赖时更正误归因的失败范围 | 已验证本轮更正方法，旧生成实验与领取限制结论分开。后续读取先看 S600-CORRECTION，不能再将原失败报告直接计为领取功能未通过 | 2026-11-03 / S600-CORRECTION |
| red-envelope-r2-actual-deploy-gate | 本轮实际部署gate把构建完整SHA、parent/child关联、实际镜像和Git祖先核对合在一起，证实NK-10874实现已进入本轮实例；配置合并与实现/部署仍分层 | 已验证本轮部署资格方法；下轮必须重新核实际构建/镜像/配置，不能沿用历史SID或许可，也不把镜像短标签冒充独立完整二进制签名 | 2026-11-03 / S600-R2-DEPLOY |
| red-envelope-r2-console-unity-boundary | console真实149次正常领取/149独立UID，每包记录、Ack奖励总和与资产/周计数一致；安全停console后单Unity正常领取150获得500，再以真实151 UID收到239309且Rewards空，未把开详情当领取成功 | 已验证这些实际片段；本轮领取资产基线与前置GM掉落分开。149前的重复/无效拒绝是预占前保护，不冒充预占后故障回滚；batch2/总收尾尚未引用完成结论 | 2026-11-03 / S600-R2-CONSOLE、S600-R2-UNITY |
| red-envelope-console-json-uid-colon | console裸key容错正则可能触及字符串UID中的冒号，导致本地JSON解析拒绝；确认未发请求、计数/Records不变后，用标准JSON的Unicode冒号转义保留解码后原UID，并核实际发包/Ack | 已验证该版本工具纠正；不修改真实UID、业务源码或解析器来伪通过；本地解析失败不计服务端拒绝或领取数。每轮重核console解析与JSON编码 | 2026-11-03 / S600-R2-CONSOLE |
| red-envelope-asset-ack-is-status | AssetReq的AssetAck仅状态；实际余额从同请求对应AssetNtf及权威AssetUnite读回，领奖增量应等于真实Ack奖励总和 | 已验证本轮资产核对方法；不把空AssetAck当余额0或当领了奖励，注意异步Ntf时序与前置关卡奖励 | 2026-11-03 / S600-R2-CONSOLE、S600-R2-UNITY |
| red-envelope-history-cap-and-detail | History仅周限过滤“未领者”，已领进入候选，但可领优先排序后截100且无分页；100个未领其他cfg可挤出已领记录。Detail按已知UID返回真实Records，主动清CfgId为0等字段 | 已验证源码与本轮History100全其他cfg/真实已领Detail回包的对应；Detail可查不冒充历史列表可发现，未读未截断brief时不判唯一缺失根因。原Jira未定义该显示口径，保留未确认范围，不直接判产品缺陷 | 2026-11-03 / S600-R2-SCOPE、S600-R2-UNITY |
| red-envelope-popup-await-real-uid | 真实MCP导航时，同类异步Popup已打开再次ShowAsync可能沿用旧data；立即截帧会把上一UID详情误当目标。正常close/reopen，并等待该expectedUID实际Ack后另次稳定截图/数据读回 | 已验证本轮纠正流程；废弃中间错误帧作为目标证据但保留原文件与原因，不篡改Ack、不用赋值字段或编译成功代替可见图 | 2026-11-03 / S600-R2-UNITY |
| red-envelope-rejection-passive-observer | 真实239309瞬态提示用MessageMgr匹配实际UID错误Ack，200/500/1000ms计划采样配真实帧末PNG/可见文本，读取已有FloatTips私有实例而不调用创建UI的getter | 实际三语执行副本已走通并有监听清理回执；去点击/去身份模板是派生未逐字编译运行版本，SHA与执行副本不同。下轮先读scripts/usage.md，重新绑定并核接口/正常超时清理，不自动点击或发请求 | 2026-11-03 / S600-R2-UNITY、scripts/usage.md |
| red-envelope-real-ui-localization-findings | 三语真实239309/空奖励后可见提示仅数字239309；正式ErrorCode源缺该ID的证据另存。阿语未领0/20的真实brief，在领取页显示20/0，历史同数据仍0/20；已领详情500可读 | 已验证本轮实际图/数据现象；不是仅静态缺键推断运行。下轮复验需同UID/真实Ack/本语截图与source链；不延伸为全部阿语数字错误 | 2026-11-03 / S600-R2-UNITY |
| red-envelope-native-esc-focus | 原生Escape先确认OS焦点在指定GameView；未聚焦按键无效不当产品缺陷。分别读目标receive/detail/history是否关闭与底层聊天/HUD；后续营销弹窗独立记录，不能用其关闭冒充目标panel关闭 | 已验证本轮原生输入片段；导航仍MCP优先，原生仅补必要键。目标层关闭与资产/频道不变各有证据，后续营销弹层/普通MCP关闭不替代ESC证明 | 2026-11-03 / S600-R2-UNITY |
| red-envelope-r2-week-decision-title-scope | 用户明确周一UTC0，本轮不改时间、周切另验；已核WeekStartTs真实函数体为UTC自然周算术。INCR/DECR分别取NowTs的跨周回滚风险仍只是静态补验 | 本轮用户决定/源码已核，跨周未运行。documentBaseline仍needs_review标题级；不得补造完整文档确认，也不将本轮已完成片段或后续cleanup说成整项已交付 | 2026-11-03 / S600-R2-SCOPE |
| red-envelope-r2-unlimited-isolation-closure | 本轮同周实际验证账号和配置独立、0不限配置151个不同UID正常领取；逐笔Ack奖励45400等于实际资产增量，有限配置计数保持150/1，0配置不创建周计数。重登、新推送有界对照、已领记录及超限不发奖均核实；个人临时训练/联盟成员、console、Editor和本地偏好/工程恢复完成 | 已验证本轮范围，原始151回包及两批归档哈希可复核。10用例7通过3未通过，唯一问题是三语超限数字提示及阿语领取比例；原验收项最终未通过并有4张在线核验图。真实业务资产/Records/周计数保留，不通过倒改数据清理；周切、完整需求/真机不计通过。下轮重新核提交、正式源、账号前置与实际部署 | 2026-11-03 / S600-R2-CLOSURE |

## 脚本与留存

原始审计阶段没有可分享脚本的记录保留为历史。本次新增scriptId `redpacket-passive-rejection-observer`，入口与哈希见[scripts/usage.md](scripts/usage.md)，模板[passive-rejection-observer.cs.txt](scripts/passive-rejection-observer.cs.txt)仅保存被动观察核心，派生版本未逐字编译/执行。真实角色、SID、登录信息、私有执行副本、原始回包和截图仍留本轮目录；没有可继承的GM、部署、业务操作许可。仍被台账引用的原证据未清理。

## 更新记录

2026-11-03 新建并登记索引：新增以上四条，纠正跨端依赖和“领取/生成”混淆；只有审计与范围修正已验证，领取功能运行结果未由本档案确认。

2026-11-03 领取补验增量：新增S600-R2五组来源和以上十个稳定entryId；保留旧四条、旧错误更正及未提交稿。记录已经完成的部署/149→150→151与UI取证片段、派生模板和窗口决定，不导入尚在收尾的batch2/cleanup最终结论。

2026-11-03 收尾增量：追加S600-R2-CLOSURE和red-envelope-r2-unlimited-isolation-closure，标明batch2与环境恢复现已实际闭环、正式报告发布及原行未通过；保留前阶段“当时尚在收尾”的历史记录，跨周与完整文档仍未确认。
