# K1 静态预审合同（先完成文档对齐）

本合同仅约束静态阶段。用户要求运行验收时，以本次 PrecheckResult、已确认决定和冻结 manifest 交接 `runtime-acceptance.md`；其测试环境写入由独立运行合同约束，不改变本合同的静态只读保证。

## 目录

- 开始前必读、默认决策
- 输入与权威
- 时间合同与完成标准
- 远端快照合同
- 只读命令边界
- 固定执行顺序
- 证据边界、规则选择与强制留痕
- PrecheckResult、结论词汇、发布前代码定位校验
- 测试用例
- 降级映射
- 缓存与报告
- 交接运行验收
- 静态完成条件

## 开始前必读

以下前置只适用于首次需求对齐和功能预检。接续功能验收或版本日验收按运行入口核对已有文档标记与交接，不自动重跑完整静态工作流；版本日缺陷/故障和快速任务须准备或校准详细用例。单独准备环境使用独立入口，环境就绪后不能宣称功能验收通过。

1. 完整读取 [`references/requirement-alignment.md`](requirement-alignment.md)，执行必经的文档对齐、用户确认、原文维护和交接合同；使用 `assets/requirement-alignment.md` 展示增删改清单。
2. 完整读取本文件，执行输入、远端快照、证据、降级和报告合同。
3. 完整读取 [`references/k1-project.md`](k1-project.md)，使用本轮用户提供的仓库根目录、远端来源和文档路由。
4. 使用 [`references/k1-review-rules.json`](k1-review-rules.json) 作为机器可读检查目录；不得凭记忆删减其中命中的规则。
5. 按 [工程根目录与读写边界](workspace-boundaries.md) 取得本轮工程根目录，并遵守静态阶段的只读边界。

静态输出必须显著声明：**这是静态预审结果，不代表功能验收通过。**

## 默认决策

不要询问可从环境发现的事实，也不要让用户为了审核切换或保持本地分支。

- 普通分支名默认 `source=remote`、`remote=origin`、`baseBranch=dev`；三端默认使用同名 target。
- 完成对齐后，依据更新后文档校准已有用例；缺少覆盖时使用仓库内已注册的 `$slg-testcase-generator`，按其 `references/static_acceptance.md` 生成本地 Markdown 用例。覆盖所有需求、主流程、边界和异常，无累计时间或用例数量上限；不使用旧快速模式的限额。QA Skill 的标准在线流程（`testcase-config`、七步写表、预计数量）不属于本静态预审步骤；本步骤仅按该 Skill 的 K1 静态用例规则执行。
- 用户确认并回读核验后的开发文档定义需求。三端实现用于发现差异，不能自行覆盖文档；已有用例也不能覆盖开发文档。

环境事实先查。文档差异必须逐项有用户决定，可按编号批量回复；未回答不等于同意。需求含义或源文档不明时澄清，远端失败不能让用户猜测实现事实。

## 1. 输入与权威

完整工作流输入包含功能名、开发文档、三端 target，可选 per-role base/target 覆盖、显式 source 和已有用例。预审必须接收 `requirement-alignment.md` 已完成的 alignment 记录、更新后原文档和同组三端 manifest。

权威顺序：

1. 已经用户确认、维护并回读核验的开发文档定义需求与期望。
2. 本次冻结的 Git target SHA 定义实现。
3. Config target SHA 上的正式 `.xlsx` 定义配置最终状态。
4. 已有或生成用例只补充检查视角，不修改、替代或覆盖开发文档。
5. 生成 JSON/TSV 是次级证据；《配置表结构》等文档仅定位 workbook、表、字段或 ID。客户端 `Assets/Res/i18n/*.tsv` 缺少新文案键或内容未同步，不单独构成“阻断”或“存在明显缺口”：开发环境的 Unity 以在线翻译母表为准、打包前手动同步 tsv；静态阶段核对代码引用的键名与配置 `#local`/母表来源一致即可，显示正确性留给运行验收按 Unity 实际显示判定，见 [文案来源与判定口径](ui-language-and-screen-adaptation.md#多语言文案来源与判定口径)。

默认输入：

```json
{
  "source": "remote",
  "remote": "origin",
  "baseBranch": "dev",
  "targetBranch": "dev_NK-8604"
}
```

普通分支名必须走 live remote；完整 40 位 SHA 或显式 `source=local` 才允许冻结/离线本地对象模式。普通分支不要求用户切换或保持本地 checkout。

## 2. 时间合同与完成标准

`deadlineSeconds=null`，需求对齐和静态预审均不限时，不设工作流或阶段总截止。记录实际耗时与进度，持续报告已覆盖内容、未决项和下一步，按需求覆盖情况补证，不以累计耗时结束审核。用例无数量上限，采集无轮次上限。

保留工具单次超时：远端准备默认 180 秒，LFS 物化默认 120 秒，每条代码定位默认 30 秒，Git 子调用最多 5 秒。超时先核查原因并按需重试同一冻结对象；权限、网络或运行行为形成实际障碍时明确记录未知及可执行补证动作。不限时不意味着无进展的无限重试。

每项文档需求、相关增删改及跨端依赖都要有处理结果。不得将未知当作已验证，不承诺静态审查能证明运行行为；不得因累计耗时而停止补证或强制降级。

## 3. 远端快照合同

调用 `scripts/prepare-remote-snapshots.ps1`：

```json
{
  "repositories": [
    {
      "role": "client",
      "localRepository": "<K1_PROJECT_ROOT>/K1Client/k1_client",
      "remote": "origin",
      "baseBranch": "dev",
      "targetBranch": "dev_NK-8604"
    }
  ]
}
```

输出 per-role：`source=remote`、FunctionPreview 缓存 `repository`、`remote=origin`、`baseRef`、`targetRef`、`baseSha`、`targetSha`。

硬规则：

- 远端 URL 只从正式仓库 `remote get-url origin` 读取，不接受用户 URL/refspec。
- 缓存位于本技能所在 FunctionPreview 项目根目录的 `.cache/fast-precheck/remote-git/<role>`，无 checkout。
- 三端并行，精确 fetch base/target，使用 `--filter=blob:none --no-tags`。
- 每次完整工作流开始时联系远端并冻结本次 SHA；同一次对齐与预审交接沿用已有 manifest，不刷新 refs。24 小时是分析缓存 TTL，不是已确认冻结证据的有效期。
- 禁止 tags、全分支、submodule、全量 LFS 和 full-clone fallback。
- 远端失败代码只降级该端：`REMOTE_BRANCH_MISSING`、`REMOTE_FETCH_FAILED`、`REMOTE_FETCH_TIMEOUT`、`REMOTE_FILTER_UNSUPPORTED`、`REMOTE_URL_UNSAFE`、`CACHE_LOCK_TIMEOUT`。
- 失败时禁止使用正式仓库中的 `refs/remotes/origin/*`、当前 `HEAD`、当前 checkout 或上次 manifest。

## 4. 只读命令边界

正式 K1 仓库只允许状态快照、`remote get-url origin` 和 object-dir 定位等只读命令。设置 `GIT_OPTIONAL_LOCKS=0`、`GIT_TERMINAL_PROMPT=0`，SSH 使用 BatchMode。

任何会写 refs/objects/LFS 的命令必须由受测脚本执行，且 Git `-C` 只能指向 FunctionPreview 缓存：

- `prepare-remote-snapshots.ps1`：精确 filtered fetch。
- `export-git-file.ps1 -MaterializeLfs`：精确 workbook 路径的 LFS fetch/smudge。

正式 K1 仓库禁止 fetch/pull/checkout/switch/reset/clean/stash/add/commit/merge/rebase、任何 LFS、编译、测试、启动、运行验收、导表、生成、安装、子模块更新和 Jenkins。

不得清理、隐藏或恢复用户状态。状态报告持久化时只保留 branch/head、dirty、entryCount、categories 和 digest，不保留无关路径。

## 5. 固定执行顺序

1. 在 FunctionPreview 创建唯一的 `.tmp/<run-id>`，建立本次工作流边界并记录开始时间，不设总截止。检查 24 小时分析缓存，但不得用缓存跳过本次完整工作流的实时远端解析或文档对齐。读取本功能档案，在本轮 `experience-notes.md` 记录所用档案版本、可复用线索及待复核项；对齐、预审结束或中断时按[经验规则](feature-experience.md)回写增量。
2. 用 `snapshot-repository-state.ps1` 记录正式三端 before digest。
3. 普通分支调用 `prepare-remote-snapshots.ps1`，得到三端 live remote manifest 和冻结 SHA。只接受脚本 manifest 中的 `source=remote`、`origin`、base/target ref 和完整 SHA。
4. 以 manifest 缓存路径和完整 SHA 构造 `collect-git-evidence.ps1` 请求；不得重新解析可移动 branch。将 manifest 的缓存仓库路径、`baseSha`、`targetSha`、`baseRef`、`targetRef` 原样传给 collector。对齐和预审共享 commits、merge-base、changes 和逐端错误，不因单端失败取消成功端。远端模式只从 FunctionPreview 缓存读取 commit/tree/blob，不读取缓存工作树状态。
5. **先执行 `references/requirement-alignment.md`**：完整文档与三端累计提交/target 最终状态双向比对，向用户展示新增、删除、修改及待判定项清单，取得逐项决定，最小维护原文及变更记录并回读。校验 `alignment` 完成记录才进入下一步。
   - 用户按编号决定「需求已调整」「实现有问题」「证据不足」；只有需求已调整的条目回写原章节并追加变更记录。
   - 写入前复读，写入后回读；保存前后文档版本、确认依据、已应用条目和待查项。原文未更新、写入失败或有未确认条目时，前置工作流尚未完成，不能进入后续工作流。
   - 用 `scripts/requirement_alignment.py --input <handoff.json>` 校验完成记录。无差异也要保留覆盖说明、同版本回读和空清单，无需空清单确认。
6. 使用回读后的同版文档建立需求矩阵；校准已有用例或用 `$slg-testcase-generator` 补齐 Markdown 用例，无条数上限。记录 `testcaseDocumentVersion`；实现问题和证据不足项必须通过 requirementIds 交接。
7. 用 `baseSha...targetSha` 的 changed paths/symbols 建立索引，沿需求相关调用链检查冻结 target 的完整业务路径，记录扩展理由和已查范围。可继续补证，不限一跳或一轮。
8. 为需求及关联调用命中的正式 workbook 调用 `export-git-file.ps1`。LFS pointer 使用 `-MaterializeLfs -Remote origin -ExpectedLfsPath <exact-path>`，输出到本次 `.tmp`。对物化副本使用 `config-table-editor` 只读解析；不得操作正式 Config 工作区或使用 `xcfg-tool`。
9. 正式 workbook 无法物化时，只对同一 config target SHA 中直接对应的生成 JSON 调用 `validate-config-json.py`；写入 `configurationChecks` 次级证据，不能替代正式 XLSX。
10. 按更新后文档顺序为所有需求赋值，建立用例—需求—证据双向矩阵；逐条给出前置工作流交接问题的核查结论。
11. 调用 `review_rule_matcher.py`，传入 `k1-review-rules.json`、当前结果和 collector 原始冻结输出。按仓库角色、需求已映射路径和需求信号叠加命中规则，为每个 selected checkId 完成一条 reviewChecks 审计记录。
12. 再次状态快照，核对原文档未在交接后漂移，计算只读合同和工作区变化，更新实际耗时。为代码证据保留完整行原文 snippet，以 --evidence-manifest 传入同一冻结 manifest，以 --git-evidence 传入 collector 输出。renderer 校验 alignment、文档/用例版本、规则与代码定位后发布三份报告。源文档漂移时先重新对齐受影响内容，不以旧用例发布新版本结论。
13. 预检结束且文档已确认、回读通过后，按 [文档确认标记](feature-experience.md#预检后文档确认标记) 更新本功能经验档案，保存文档来源、版本/内容哈希、确认时间与预检批次/证据。预检存在实现问题不等于文档未确认；文档标记也不代表功能验收通过。
14. 回读报告及交接材料，按[任务收尾规则](runtime-artifact-cleanup.md#按任务收尾)删除本次预检已无依赖的临时文件，核对结果后完成任务。

## 6. 需求驱动的证据边界

- 第一层：changed files、changed hunks、commit intent。
- 沿需求相关的 caller/callee、协议、状态和正式配置追踪完整路径，记录每次扩展理由，直到条件可判定或有明确证据缺口。
- 用明确的 symbol/ID/路径定位，禁止无关键词全仓扫描；不设置固定跳数。
- “未出现在 diff”不能单独证明缺失，使用 `证据不完整` 或 `无法确认`。
- 无 diff 的文档需求也检查 target 最终状态。
- 正式 `.xlsx` 只检查直接相关表、字段和 ID，不扫描全部表。
- LFS pointer 只证明对象标识；必须成功物化且 OID/size 校验通过，才能读取 workbook 内容。
- LFS 单次超时可在同一 SHA 上补证；正式表最终不可读时，相关配置需求为 `无法确认`；不得用生成 JSON/旧结构文档变成确定结论。
- 同一 config target SHA 的生成 JSON 可补充检查字段存在性、数据行、主键唯一性、区间连续性/边界和权重合计，但必须标为次级证据，不能替代正式 XLSX。

### 规则选择与强制留痕

机器可读目录是 `references/k1-review-rules.json`，选择器是 `scripts/review_rule_matcher.py`。每条规则可以同时使用仓库角色、路径 glob 和需求文本信号；所有命中的规则都加入结果，属于叠加命中，不使用 first-match-wins。

路径只来自该需求已经映射的 evidence，不从某个仓库的全部 changed paths 回填。这样没有定位证据的纯表现需求不会因为仓库里碰巧修改了 Request 文件而触发请求规则。glob 中的 `**/` 匹配零层或多层目录，必须同时覆盖仓库根目录文件和嵌套文件。角色决定规则是否适用于本次涉及的端，需求信号可以在尚无路径证据时独立触发语义检查。

collector 为 `error` 或 `requires_input` 时仍保留角色和请求的冻结 SHA，用需求信号选择规则，并把涉及失败角色的检查强制留痕为 `无法确认`；不得因为单端采集失败跳过该端应检查的规则，也不得借用其他成功端的证据标为 `已核对` 或 `不适用`。

先生成选择结果，供审查者逐项完成检查：

```powershell
python <FunctionPreview>/review-k1-function/scripts/review_rule_matcher.py `
  --rules <FunctionPreview>/review-k1-function/references/k1-review-rules.json `
  --input <FunctionPreview>/.tmp/<run-id>/result-draft.json `
  --git-evidence <FunctionPreview>/.tmp/<run-id>/git-evidence.json `
  --output <FunctionPreview>/.tmp/<run-id>/selected-review-rules.json
```

每个 selected `checkId` 在 `reviewChecks` 中必须恰好出现一次：

- `已核对`：已按 `evidenceExpectation` 检查，必须提供至少一条 evidence，并通过代码定位或正式表格合同。
- `不适用`：符合 `notApplicableWhen`，必须在 `reason` 说明为何不适用，evidence 必须为空。
- `无法确认`：现有冻结证据不足，必须在 `reason` 写明缺口和补证动作；可以不带 evidence。

`rolesAny`/`rolesAll` 是规则的触发角色和主证据角色；可选 `evidenceRoles` 仅扩展该规则允许引用的辅助仓库。例如配置表头规则可同时引用 Config 正式表和 Client/Server 消费者，但不能缺少 Config 主证据。跨端 `rolesAll` 的 `已核对` 证据必须覆盖列出的每个端。

renderer 使用同一冻结 Git 证据重新计算规则选择。缺失、重复或多余的 `reviewChecks`、采集失败角色未标为 `无法确认`、证据来自规则无关角色，或其他状态与证据合同不符时，发布失败且不创建报告目录。

缺失、重复或额外检查、借用白名单外仓库证据、缺少主角色证据都会阻止新报告发布。规则定义必须检查什么，规则及其状态不得直接决定需求结果、finding 类型或总体结论；这些判断仍由开发文档和已核验证据支持。

## 7. PrecheckResult

```text
metadata:
  feature, documentSource, documentVersion, startedAt, finishedAt,
  elapsedSeconds, deadlineSeconds=null, testcaseDocumentVersion, cache, disclaimer
  repositories[]:
    role, source=remote|local, remote?, baseRef?, targetRef?, base, target
  unavailableRepositories[]?: role, code（preparer.errors 的原样失败记录，无虚构 SHA）
alignment: 已完成的前置对齐记录（schemaVersion, status, comparisonSummary,
  document, repositories, changes；详见 requirement-alignment.md）
requirements[]:
  id, title, documentLocator, expectation, testcaseIds[], evidence[],
  result, explanation, runtimeAction
findings[]:
  id, type, requirementIds[], title, evidence[], impact, action
reviewChecks[]:
  checkId, ruleId, requirementIds[], status=已核对|不适用|无法确认,
  evidence[], reason
configurationChecks[]:
  id, title, authority=次级证据, sourceType=generated-json,
  repository=config, targetSha, sourcePath, workbook, table,
  affectedRequirementIds[], status, summary, limitation, checks[]
testcases[]:
  id, category, requirementIds[], precondition, action, expected, source, note
overall:
  verdict, reason
readonlyCheck:
  sourceMode=remote|local, contractPassed, workspaceChanged,
  beforeDigest, afterDigest
limits[]:
  source, reason, affectedRequirementIds[]
```

`metadata.repositories[].base/target` 是完整冻结 SHA。remote 模式同时保存 `origin` 和原始完整 refs，报告必须展示 source/ref/SHA 以便复现。

`contractPassed` 只表示所有潜在 Git/LFS 写入是否严格落在 FunctionPreview 自有缓存/临时目录；不得通过 before/after digest 猜测它。`workspaceChanged` 必须等于 before/after digest 是否不同。

结论规则：

- `contractPassed=false` → `预检信息不足`。
- `sourceMode=local` 且 `workspaceChanged=true` → `预检信息不足`。
- `sourceMode=remote` 且 `workspaceChanged=true` → 只披露用户并行工作，不描述成工作流写入；保持冻结 SHA 的语义结论。
- 文档不可读或核心需求全部无法确认 → `预检信息不足`。
- 任一 `阻断` → `建议修正后再提测`。
- 有 unavailableRepositories 且没有已证实阻断 → `预检信息不足`；仍展示成功端证据，缺失端的语义规则必须为无法确认。
- 其他情况 → `可进入运行验收`；未知项仍列入运行验收动作。

结论词汇：

- 需求结果仅用：`静态证据充分`、`存在明显缺口`、`证据不完整`、`无法确认`。
- 发现仅用：`阻断`、`风险`、`无法确认`。
- 总体结论仅用：`可进入运行验收`、`建议修正后再提测`、`预检信息不足`。
- 有直接证据的关键缺口或跨端契约冲突 → `阻断` + `建议修正后再提测`。
- 无阻断且核心需求有足够直接静态证据 → `可进入运行验收`。
- 文档不可读、工作流只读合同失败、本地证据模式变化或核心需求整体无法判断 → `预检信息不足`。

不要报告代码风格、泛化维护建议、非需求重构、广泛推测或低价值 P3。

### 发布前代码定位校验

此门禁由 `scripts/evidence_anchors.py` 实现，并在 renderer 发布任何目录前执行。没有通过位置校验的代码不能支持确定性结论。定位通过不代表业务判断成立；仍需按文档与完整需求上下文判断。

每条 evidence 保留原有五个必需字段 `repository/ref/path/locator/summary`，增加两个可选字段：

- `snippet`：代码/文本证据必填，复制目标文件中连续的完整行，保留缩进和空白。允许 LF/CRLF 差异和末尾一个换行，不允许省略号、改写或模糊匹配。
- `unverifiedReason`：无法定位时的具体原因和补证动作；只有所属 requirement.result 或 finding.type 为 `无法确认` 时才可用于降级发布。

`repository` 必须与 `metadata.repositories[].role` 一致，`ref` 必须等于该角色完整冻结 `target` SHA。新输入不得填写 `verification`，此状态由程序生成。例：

```json
{
  "repository": "server",
  "ref": "<本次完整40位target SHA>",
  "path": "src/reward.ts",
  "locator": "L120-L122",
  "summary": "领取状态检查",
  "snippet": "  if (claimed) {\n    return;\n  }"
}
```

远端模式直接使用 `prepare-remote-snapshots.ps1` 的本次输出；本地冻结模式构造同形 manifest，每项包含 `role/source=local/repository/targetSha`。manifest 中的 targetSha 必须与报告 target 完全一致，remote 路径必须位于 FunctionPreview 的 `.cache` 或 `.tmp`。不读取或重新解析移动 ref。

```powershell
python <FunctionPreview>/review-k1-function/scripts/render-fast-precheck.py `
  --input <FunctionPreview>/.tmp/<run-id>/result.json `
  --evidence-manifest <FunctionPreview>/.tmp/<run-id>/remote-manifest.json `
  --git-evidence <FunctionPreview>/.tmp/<run-id>/git-evidence.json `
  --reports-root <FunctionPreview>/reports
```

将 `collect-git-evidence.ps1` 的原始冻结输出通过 `--git-evidence` 传给 renderer；规则目录默认使用 `references/k1-review-rules.json`，需要显式重放时才传 `--review-rules`。

校验行为：

| 情况 | 处理 |
|---|---|
| 片段唯一匹配 | 输出实际行号，保留原定位及修正说明 |
| `SNIPPET_NOT_FOUND` | 片段不存在，不采用 Agent 猜测位置 |
| `AMBIGUOUS_SNIPPET` | 多处匹配，即使原行号命中其中一处也要求补充上下文 |
| `FILE_UNAVAILABLE` / `LFS_POINTER` | 对象缺失或仅有指针，不回退工作区或自动联网 |
| `MANIFEST_REQUIRED` / `SNIPPET_REQUIRED` | 缺少对象来源或原文，不能绕过门禁 |
| `TARGET_MISMATCH` | 证据角色或 SHA 与本次报告不一致 |
| `ANCHOR_TIMEOUT` / `SOURCE_TOO_LARGE` | 超时或超过读取限额，保留为无法确认 |
| `.xlsx` / `.xls` | 显示不在代码定位校验范围，继续按正式表格合同检查 |

失败处理：优先补齐正确原文/来源；不能补齐时，将每个持有失败证据的需求、发现或 `已核对` 规则显式改为 `无法确认`，为 evidence 提供 `unverifiedReason`，并在检查 `reason` 中写明补证动作，同步更新结论和解释。程序不擅自改写业务结论。若仍以 `静态证据充分`、`存在明显缺口`、`阻断`、`风险` 或 `已核对` 等状态发布失败证据，renderer 返回退出码 4，且不创建报告目录；也不得删除全部证据来维持确定性条目。

每条引用独立默认 30 秒，与 metadata.elapsedSeconds 无关；调用前更新实际耗时。单次 Git 调用最多 5 秒、单文件最多 2 MiB、一次校验累计最多 32 MiB，引用共用冻结对象读取缓存。读取限额是工具保护，不代表该需求可以跳过；可按需补证，真实无法核实时说明原因。

只从 Git commit/tree/blob 读取，不读工作区、不采用 replace refs、不触发 lazy fetch。所需 blob 应在需求证据采集阶段取得；缺失时可在既有边界内使用 `export-git-file.ps1` 准备，定位校验自身不新增 fetch 权限。建议行号和程序生成的验证标识不能当作问题成立的依据。

旧 HTML/Markdown 无需迁移并保持可读；从旧 JSON 再次生成报告属于新发布，必须补充相应字段与来源，或明确降级，不提供跳过校验的兼容开关。

## 8. 测试用例

活动类同时执行 [活动全生命周期、独立结算断言与补验合同](activity-lifecycle.md)。同一 PrecheckResult 保存 `activityLifecycle`、`followupObligations`，历史待验来源另以 `followupSources` 登记。发布器在写文件前校验全阶段、检查链、六类独立结算预期和未决来源去向；时间边界、状态、持久化和幂等由生命周期信号叠加触发。未完整核查可以明确 unknown 并绑定补验，不能靠一条“检查活动已结束”用例覆盖所有副作用。每个待补验项绑定具体动作及关闭标准；未进入产品缺陷反馈表的测试覆盖不足仍须独立跟踪。活动发布还须通过生命周期结构、调用链引用、独立副作用断言和补验来源覆盖门槛：unknown 有明确承接时可发布带缺口报告，不能用入口存在或正确行号冒充业务闭环；旧活动 JSON 重新发布须在新副本补合同，旧报告不覆盖。

前置对齐完成后，逐条校准已有用例的前置条件、操作和期望，保留来源及稳定 ID；新增需求补用例、修改需求更新期望、已确认删除需求移出当前用例集合并保留变更记录。缺少覆盖时生成主流程、关键边界和明显异常 Markdown 用例，无时限或数量上限，只使用更新后文档支持的期望。记录 testcaseDocumentVersion 与回读后的文档版本相同；不能仅改版本号而沿用旧期望。

用例是证据链一部分：requirement 通过 `testcaseIds` 关联用例，用例通过 `requirementIds` 反向关联需求。用例不能代替开发文档，也不能把运行时表现改写成静态确定性结论。

## 9. 降级映射

| 情况 | 处理 |
|---|---|
| 远端 target 不存在 | 受影响端/需求 `无法确认`；不替换当前分支或 tracking ref |
| 远端网络、认证、filter 失败 | 受影响端 `无法确认`；不做 local fallback |
| 单端超时 | 仅该端相关需求 `无法确认`；成功端继续 |
| LFS/workbook 无法物化 | 相关配置需求 `无法确认`；同一 target SHA 的生成 JSON 可写入 `configurationChecks` 作次级证据，但不得替代正式 XLSX |
| 文档写入/回读失败或用户尚未确认 | 前置工作流未完成，保留差异与进度，不生成后续用例或发布预审报告 |
| 文档或审核对象改变 | 重新对齐受影响内容；新提交必须开始新对齐记录 |
| 开发文档不可读 | `预检信息不足` |
| remote 模式 workspace digest 不同 | 披露用户并行工作，不改变冻结 SHA 结论 |
| local 模式 workspace digest 不同 | `预检信息不足`，不恢复仓库 |
| 工作流只读合同失败 | `预检信息不足` |
| 报告失败 | 保留并披露本次 `.partial`，旧报告不变 |

## 10. 缓存与报告

分析缓存只位于 FunctionPreview 项目根目录的 `.cache/fast-precheck`，由 `scripts/fast-precheck-cache.py` 读写，TTL 24 小时；键包含合同版本 `alignment-v1-unlimited`、回读后的文档版本、base/target SHA 和相关配置 blob SHA。旧快速模式缓存失效；分析缓存不得替代本次对齐与用户确认记录。不得缓存凭证或完整在线文档正文。

远端 Git 对象缓存可复用本地已有 objects 和上次增量对象，但每次完整工作流开始时仍实时 fetch 指定 refs；同一次对齐和预审不刷新移动 refs。代码 blob 按需求相关调用链按需获取；LFS 只获取直接命中 workbook。

`render-fast-precheck.py` 只在 `reports` 创建唯一新目录，包含 `summary.html`、`review.md`、`testcases.md`。先写唯一 `.partial`，校验后一次重命名，不覆盖旧目录。HTML 是默认阅读入口，必须离线、安全转义、可筛选和打印。

发布的 HTML 和 review.md 展示前置对齐摘要、文档前后版本、差异决定与实际回写状态。旧 HTML/Markdown 保持可读；旧 JSON 重发必须补齐 alignment、testcaseDocumentVersion 并设置 deadlineSeconds=null，不提供跳过前置流程的兼容开关。

## 11. 交接运行验收（用户请求时）

- 保存本次 `PrecheckResult` 输入 JSON，交接文档版本、完整用例及稳定 ID、冻结三端 manifest、已确认决定、发现和未知项；不要仅交 HTML 摘要。
- 活动运行计划以 `lifecycleAssertionId` 逐条承接基线独立断言；passed 必须记录每项 `observedEffects` 和运行证据。补验结果由关联断言派生，阻塞、排除和遗漏仍保持 open，不通过精简基线或改验收模式删除义务。
- 按 `references/runtime-acceptance.md` 确定用户指定的验收阶段、客户端路径和文档状态，再为所选路径建立对应范围的断言计划及状态台账，使用 `assets/runtime-plan.json`、`assets/jenkins-test-request.json` 填写实际数据。
- 执行文档标记核验 → 用户指定阶段、范围及两个环境准备参数 → 按参数刷新配置或核对现有产物 → 按参数部署服务器或核对现有实例 → 对应 Unity 编辑器接入或真机包选取与安装（[版本日先复用、再等待、缺包才构建](runtime-client-modes.md#版本日选包顺序)） → 所选路径各自编排和执行正常业务验证 → 自动补验 → 清理核对 → 按模式发布运行报告 → 文档回读与过程文件清理。Jenkins 与 GM 是环境准备路径，不能替代被测业务结果。
- 最终交付前可继续补验项必须为零；剩余未验分支必须有真实阻塞、用户排除或执行遗漏记录。失败项仍需继续其他独立分支。

## 12. 静态完成条件

- 已先完成需求对齐；仅已确认的需求调整更新原文档，回读核验成功，变更记录与差异清单可追溯。
- 用例与预审依据对齐后的同版文档、同组三端 SHA；未回写项已交接核查。
- 报告对象是本次从实时 `origin` 冻结的 ref/SHA，而非本地当前分支或旧 tracking ref。
- 本地三端可以位于任意分支并保留未提交改动；远端模式允许用户在审核期间继续工作。
- 正式 K1 仓库没有工作流写入；所有 fetch/LFS 写入均位于 FunctionPreview 缓存。
- 开发文档每项需求都出现在矩阵中；未知项包含原因与运行验收动作。
- 所有叠加命中的规则都有一条且仅一条 `reviewChecks` 审计记录。
- 三份非空报告发布到唯一新目录且旧报告未覆盖。
- 报告和交接材料可回读，已按[任务收尾规则](runtime-artifact-cleanup.md#按任务收尾)删除本项一次性文件并核对结果。
- 对话返回总体结论、阻断/风险/未知计数、耗时、`summary.html` 链接和非验收声明；另用一句说明功能档案更新结果及待回写项。
