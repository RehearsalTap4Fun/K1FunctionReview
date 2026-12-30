---
name: review-k1-function
description: Align K1 requirements and run static prechecks or runtime acceptance, including UI fidelity review, screenshot comparison, multilingual display and screen adaptation checks. Use for post-seal Gold build smoke tests (真机 Gold 包常规功能测试 G01–G11), version package acceptance, post-acceptance failed-item collection and repair via Jira and Unity recheck, DingTalk progress broadcasts, or preparing a personal test environment from an online game or battle server with Jenkins, DownKey, and independent code/config branches.
---

# K1 需求对齐、运行验收与验收后修复

本文件只做定位、硬边界和路由，具体规则都在 `references/`。先按[入口路由](#入口路由)确定本轮场景，**完整读取该场景标明的文件后再动手**；本页的要点只是进入前必须知道的约束，不能代替引用文件。下文的 FunctionPreview 和 FunctionReview 技能仓库是同一处：包含本技能的仓库根目录（`review-k1-function/` 的上一级）。

## 每轮开始：核对并更新技能仓库

在读取本技能的其他规则、选择工程或执行预检／验收前，定位包含当前 `review-k1-function/SKILL.md` 的 FunctionReview Git 仓库。核对 `origin` 指向本技能的预期仓库，获取 `origin/main` 的最新提交，记录远端 SHA、实际使用的本地 SHA 和更新时间。此同步只针对 FunctionReview 技能仓库，不代替目标客户端、服务端、配表分支的版本核对。

若当前技能仓库工作区干净、位于 `main` 且可快进，则只以 fast-forward 更新，并重新读取更新后的 `SKILL.md` 与本轮相关引用。若有未提交改动、处于其他分支或历史分叉，不 reset、clean、stash 或覆盖现有文件；从已获取的 `origin/main` 建立隔离工作树，在隔离副本中读取技能并执行本轮流程。不能获取远端或不能安全建立副本时，报告原因与实际使用的技能 SHA，不声称已更新；继续不依赖新版规则的核查，并明确版本未核实对结论的影响。

用户明确要求调整验收播报、运行验收前置准备规则或[封包后 Gold 清单](references/gold-package-smoke.md)且改动已在本机验证时，发布前本机验收使用已验证的本地规则及对应引用，并记录 Git SHA 与本地改动。其余流程沿用上述技能同步规则。

每个本机验收任务从已安装的技能入口读取[按任务清理临时文件](references/runtime-artifact-cleanup.md#按任务收尾)。使用隔离工作树执行验收时也沿用这项收尾规则。

涉及 Unity 的任务在选择工程前，从已安装技能读取[临时工程复用与回收](references/runtime-artifact-cleanup.md#unity-临时工程复用与回收)，隔离工作树同样执行。优先复用原编辑器。获准使用临时工程时先登记，完成、取消或中断时逐项核实工程目录、Git 工作树和 Unity Hub 最近项目，保留工程外的验收证据。

## 定位

验收分为三个阶段：**功能预检**、**功能验收**、**版本日验收**。功能预检先完成需求对齐，再生成或校准用例、执行静态预审，只通过远端隔离缓存取证，不切换正式仓库分支。接续运行验收先核对分功能经验中的“预检后文档已确认”标记；当前版本一致时直接沿用，变化时只对齐受影响规则。功能验收按测试用例详细验收；版本日普通需求通常按玩家体验范围验收，原单是缺陷/故障或快速任务时仍按测试用例详细验收。两个运行阶段可按下述边界安全准备目标分支；完整阶段结论默认需要 Unity 与真机包两条路径。用户明确限定单一路径（包括 Pango 单个快速任务）时只执行指定路径，并明确另一条属于本轮范围外，不能称完整双路径验收通过。`acceptanceMode` 的 `development` / `mainline_regression` 分别对应功能验收 / 版本日验收，详见 [验收节点与客户端路径](references/runtime-client-modes.md)。各阶段以真实证据为完成依据，不按累计耗时收尾。

**版本日验收后修复**是单独的后续工作流，不是第四个验收阶段，也不重写原版本日结论。它从指定版本日文档的 `未通过` 项出发，汇总问题、建立 Jira Bug、按客户端/服务器归属修复，完成后启动 Unity 定向复验；详见 [版本日未通过项修复工作流](references/version-day-fix-workflow.md)。

静态输出必须显著声明：**这是静态预审结果，不代表功能验收通过。** 运行报告独立记录实际部署版本、验证方式、覆盖缺口和留存状态。

不提供完成度百分比。预检与验收不自动修复业务代码或修改三端正式配置；只有用户启动独立的版本日验收后修复工作流时，才能按其指定工种与目标分支修复对应问题。允许为需求补齐必要的调用链和跨端证据，不能因时间、采集轮次或调用跳数截断核查。

## 硬边界

适用于所有阶段。展开规则与各阶段例外见 [工程根目录与读写边界](references/workspace-boundaries.md)；所有场景都在每轮开始、读取功能经验或选择工程之前完整读取，切换分支、部署和写入文件都以它为准。

- **版本验收按实际执行设备确认归属。** 608 起，「通知人」仅供失败播报定向提醒，兼容原表头「验收人」。保留人工值和空值。选单、认领、续验和回填不按通知人筛选。执行人按实际设备的所有人、认领批次和交接记录核实。详见[版本日验收的选单与在线状态](references/acceptance-progress.md#版本日验收的选单与在线状态)。
- **工程根目录由用户本轮提供。** 只使用用户本轮明确提供的 K1 工程根目录，或用户本轮明确要求沿用的已确认路径；未取得时询问，期间只推进不依赖本地工程的工作。不得用技能仓库位置、当前工作目录、环境变量、历史报告或功能经验中的路径代替。
- **功能预检只读。** 正式 K1 仓库只读，Git/LFS 写入只落在 FunctionPreview 的 `.cache`、`.tmp`、`reports`；不切换正式仓库分支，不编译、启动、部署、导表或运行验收。
- **运行阶段在原工程准备。** 可在用户指定的原验收工程准备目标分支；Unity 默认复用用户原编辑器，其未保存状态按无需保留处理。保留与验收无关的已有源文件改动，不整仓 reset、clean，不擅自 stash。
- **不改业务、不发热更。** 除版本日验收后修复工作流可在指定工种与目标分支内修改业务代码外，不修改业务代码；任何阶段都不修改三端正式配置，不发布线上热更。
- **授权不外推。** 服务器、账号、GM、部署、清档、导入、改时间按实际已获授权分别记录，不从“允许部署”推导清除数据的权限，不覆盖他人实例；仅提供 Jira 单号或分支名不自动授权部署。
- **密钥不外露。** Token、登录态、Webhook 和私钥只留本机私有配置，不进聊天、仓库、日志或报告。

版本进包项常规实测通过后，在线回填前先执行[老包兼容性判定](references/old-client-acceptance.md)。使用同一安装版本的 `acceptance_progress.py assess` 和 `record` 及本版原台账。待补测时保留「验收中」并释放设备，真实兼容失败标「需要兼容处理」。具备免测依据或所需代表包全部通过后才标「已完成」。

## 入口路由

### 按用户意图选择场景

所有场景都先完整读取 [工程根目录与读写边界](references/workspace-boundaries.md)，再读本场景标明的文件。

| 用户意图 | 完整读取 | 进入前要点 |
|---|---|---|
| 封包后 Gold 包验收 / Gold 真机常规测试 / 续跑 Gold | [Gold 包固定清单与付费边界](references/gold-package-smoke.md)，Android 仅复用[构建核验、下载与安装](references/android-package-install.md)，不触发新构建或部署 | 优先走此独立流程。目标 Gold 构建成功后只跑真机 G01～G11，两个付费子项必测，仅沙盒可完成支付。独立报告，不重跑进包项、认领回填或重做老包兼容。下方通用运行验收规则不扩大本轮范围。 |
| 功能预检 / 静态预审 / 需求对齐 | [静态预审合同](references/quick-precheck.md)，并按其“开始前必读”读取需求对齐、项目合同和检查规则目录 | 远端只读静态流程，先完成需求对齐再预审；不要求用户切换或保持本地分支 |
| UI 验收 / UI 还原度 / 效果图对照 / 视觉走查 / UI 反馈复验 | [UI 验收流程](references/ui-fidelity-review/workflow.md) 和 [八项核心清单](references/ui-fidelity-review/checklist.md) | 按现有基准验证还原度。只有实拍时可验显示质量。实际取证和反馈维护沿用运行验收的对应规则 |
| 功能验收 / 版本日验收 / 运行验收 / Unity 实测 / 复验 / 继续补验 | [运行验收规则](references/runtime-acceptance.md)，以及下方[运行验收必读](#运行验收必读) | 阶段与客户端路径由用户指定，不凭分支名或日期猜测；已有有效交接直接续跑，不重问旧决定。运行阶段的工程、配置和服务器检查属于本阶段前置，不计入业务用例通过数 |
| 版本进包内容表验收 / 版本进包项进度播报 | [运行验收规则](references/runtime-acceptance.md)、[运行验收必读](#运行验收必读)，加 [在线状态与进度播报](references/acceptance-progress.md) | 每项开始或恢复补验前，先把在线表对应行标为 `验收中` 并回读，再记本地 `running`；其他协作者或归属不明的 `验收中` 行不抢占 |
| 版本日验收后修复 / 收集未通过项并修复 / 修复后 Unity 复验 | [版本日未通过项修复工作流](references/version-day-fix-workflow.md)、[经验读写规则](references/feature-experience.md)；Unity 复验阶段另读 [运行验收规则](references/runtime-acceptance.md) 和[运行验收必读](#运行验收必读) | 独立工作流，不是第四个验收阶段。只修改本轮指定工种的问题，不自动扩展为真机或重新执行整版验收 |
| 备份线上服并建测试环境 / 复制战场服 / 指定线上 SID、代码分支、配表分支部署 | [Jenkins 测试环境](references/jenkins-test-environment.md)（完整读取，从整链入口开始）、[设备与测试服隔离](references/device-server-isolation.md) | 独立环境任务，不要求先做策划文档对齐或静态预审。沿用明确的备份、导入与重建授权，禁止覆盖他人实例；环境就绪不等于功能验收通过 |
| 同步或整理反馈表 / 反馈表补图 / 反馈表复验 | [反馈文档准备与维护](references/feedback-document.md)；需要实测时另按运行验收一行 | 截图统一追加到对应行的“问题截图”单元格并保留原图，验收只保留一个状态字段；未查看原图不得认定原问题已复现或已修复 |
| 提 Bug / 提交 Jira 缺陷 | 仓库内已注册的 `$jira-bug-creator` | 仅用户明确要求建单时调用（包括明确要求建单的验收后修复工作流），按其 NK 规则整理证据、提交并回读；普通验收发现问题或维护反馈表不自动创建 Jira 单 |
| 分享、迁移到新机器或首次使用 | [外部依赖与首次配置](references/dependencies-and-setup.md)，macOS 另见 [macOS 安装与首次配置](references/macos-setup.md) | 只核对依赖的存在性与可用性，不显示密钥内容 |

### 运行验收必读

功能验收、版本日验收、继续补验和修复后的 Unity 复验，在 [运行验收规则](references/runtime-acceptance.md) 之外还要完整读取：

- [验收节点与客户端路径](references/runtime-client-modes.md)：两个验收阶段、Unity 与真机路径、`自动刷新配置` 与 `自动部署服务器` 两个参数的前置。
- [设备与测试服隔离](references/device-server-isolation.md)：客户端实例到专属服务器的分配、服务器级 GM 与同服例外。
- [UI 多语言与屏幕适配](references/ui-language-and-screen-adaptation.md)：先逐项判定“完整三语 / 定向检查 / 不需要 / 待判定”，再决定语言与尺寸覆盖。
- [反馈文档准备与维护](references/feedback-document.md)：查找或新建反馈表、必需字段、原图基线、截图与字段整理、验收描述。
- [经验读写规则](references/feature-experience.md) 与 [功能索引](features/index.md)：读取本功能档案，每阶段结束、交接或中断前回写。
- [过程文件归档与清理](references/runtime-artifact-cleanup.md)：每个任务标记完成前执行[按任务收尾](references/runtime-artifact-cleanup.md#按任务收尾)；本轮生成过临时 Unity 缓存时另做 [Unity 临时缓存收尾](references/runtime-artifact-cleanup.md#unity-临时缓存收尾)。

### 条件成立时追加读取

| 条件 | 完整读取 |
|---|---|
| 活动类功能（预检与运行都适用） | [活动生命周期与补验合同](references/activity-lifecycle.md) |
| 运行验收之外的任何功能任务（功能预检、验收后修复的收集与修复阶段） | [经验读写规则](references/feature-experience.md) 与 [功能索引](features/index.md) |
| 本轮已有群播报授权，或需要逐项播报 / 整轮汇总（含未关联进包表的功能验收和定向复验） | [在线状态与进度播报](references/acceptance-progress.md) |
| 需要造测试前置、使用 GM 或服务端 console，或用了“一键变强” | [GM 与服务端 console](references/gm-entry-and-req.md) |
| 重复运行操作、Unity 射线点击、Android 真机点击与截图、全新 Library 首次导入或 MCP 实例未接入、向钉钉单元格追加多图 | [已学习流程](references/learned-runtime-flows.md) |
| MCP 取不到必要的运行时状态，或真机路径需要查看运行时状态 | [Feval 运行时诊断工具](references/feval-runtime.md) |
| 建立或修订 `plan.json` | [计划字段与校验](references/runtime-plan-fields.md) |
| 版本日验收（含续跑、补验和交接后的版本日条目） | [真机包资源冒烟检查](references/device-package-resource-smoke.md)。含真机路径时，提交前先按[版本日选包顺序](references/runtime-client-modes.md#版本日选包顺序)查打包群和 Jenkins，优先复用匹配包，只等待同客户端分支且构建输入匹配的任务。缺包时统一提交，无需等其他分支打完 |
| 原 Jira 及关联单只有标题 | [标题级最低需求基线](references/runtime-title-baseline.md) |
| 本轮来自 Pango 测试任务 | [Pango 测试任务](references/pango-test-tasks.md) |
| 运行阶段缺环境，或 `自动部署服务器` 开启需要部署 | [Jenkins 测试环境](references/jenkins-test-environment.md) |
| 真机路径需要出包、下载或安装 Android 包 | [Android 包下载与安装](references/android-package-install.md) |
| 使用 `acceptance_workflow.py` 的 progress / feedback / evidence / fixture 等命令 | [AI 验收工作流 CLI](references/ai-acceptance-workflow.md) |

## 运行阶段的固定口径

下列口径在对应引用文件中有完整规则，这里只保留不能弄错的结论。

- **播报：未通过即时、整轮汇总。** 未通过项立即发到已授权群并回读确认送达，整轮结束再统一汇总一次；通过、阻塞、待验收和验收中只更新在线表和本地台账。608 起失败按 `record.notifiers` 定向提醒通知人，未填则不 @。607 及以前沿用经办人 `record.owners`，独立功能验收沿用指定负责人。整轮汇总不 @ 任何人。已有有效授权时用 `acceptance_progress.py record` 保存结论、发送并检查回执，不能只调用底层 `ProgressStore.record`；已有授权在同一用户、项目及接收群范围内沿用，本规则和本地配置本身不构成发送授权。功能验收和版本日验收都按此执行，完整规则见 [在线状态与进度播报](references/acceptance-progress.md)。
- **操作入口：MCP 优先。** Unity 验收开测或续跑先核对实例与 MCP 能力；状态、截图、日志、回包和获授权的 GM 前置优先用 MCP。使用 Computer Use 前记录具体动作与能力缺口，桥接恢复后立即切回。Android 真机普通点击用 ADB 模拟点击，不用直接调用 UI 回调或业务 Req 冒充玩家点击。见 [操作入口选择](references/runtime-acceptance.md#操作入口选择mcp-优先)。
- **缺少测试前置时，先造条件再验收。** 对照目标构建查可用的角色级 GM 和服务端 console，在已有授权内执行影响范围最小的准备，回读生效后继续原用例；只有核实相关入口确实不可用、超出授权或仍无法构造前置时，才将对应断言记为阻塞并继续独立项。使用“一键变强”后先重新登录同一账号和角色、核对 SID 与新状态。见 [GM 与服务端 console](references/gm-entry-and-req.md)。
- **两个环境参数默认开启。** `自动刷新配置` 与 `自动部署服务器` 默认均为“是”（旧任务未提供字段时也按“是”）；为“否”只禁止对应自动写入，不代表跳过验收或业务失败，也不暗中重新启用自动操作。功能预检不适用这两个参数，仍禁止转换和部署。见 [共同前置](references/runtime-client-modes.md#每个时间节点的共同前置)。
- **不把“部分验证”当作结束状态。** 每轮调用 `scripts/runtime_acceptance.py next` 执行可继续动作，推进时间前调用 `check-advance`，最终运行验收报告只能由 `publish` 在收尾检查通过后生成；无法建立有效计划时，只能交付明确标为“前置检查／待续”的记录。见 [自动补验循环](references/runtime-acceptance.md#5-自动补验循环与时间检查)。
- **反馈与截图及时维护。** 反馈表复验必须逐项查看原问题截图；每项验收后维护反馈并回读，截图追加到对应行的“问题截图”单元格，已有图片的单元格不用会替换原图的写图命令，验收只保留一个状态字段，验收描述默认用 2–4 句先写结论。见 [反馈文档准备与维护](references/feedback-document.md)。
- **经验档案每次功能任务都读写。** 预检、运行验收和验收后修复都先按 [经验读写规则](references/feature-experience.md) 查询 [功能索引](features/index.md) 并读取对应档案；每阶段结束、交接或中断前回写有证据的新经验，并在交付时说明回写结果。版本变化先核对适用性，历史验收结论不直接沿用。
