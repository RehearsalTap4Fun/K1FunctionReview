# 运行验收计划字段与校验

建立或修订 `plan.json` 时读取；续跑且不改动计划时可不重读。初始化后不得删断言或降证据、换环境须标明证据批次，以及活动断言双端分别留证，这几条执行期规则常驻 [运行验收 §3.2](runtime-acceptance.md#32-计划字段与校验)。模板为 `assets/runtime-plan.json`（`schemaVersion=2`），`schedule` / `init` / `next` 命令和队列执行规则见 [运行验收 §3.2](runtime-acceptance.md#32-计划字段与校验)。

- `baselineFile` 指向保存的基线 JSON，至少包含 `metadata.documentVersion`、同值 `testcaseDocumentVersion` 和非空 `testcases`（每条含 id、requirementIds、expected）。功能验收优先沿用并补齐 PrecheckResult 用例；没有既有用例而原 Jira 只有标题时，按[标题级最低需求基线](runtime-title-baseline.md)生成标题可支持的用例并保留 Jira 单号/标题定位。版本日普通需求生成玩家旅程基线，缺陷/故障与快速任务则生成或校准详细测试用例基线，保留实际来源规则引用及定向复验。
- 活动 baseline 还必须保留 [生命周期合同](activity-lifecycle.md) 的完整需求、阶段、独立断言和补验义务。用 `lifecycleAssertionId` 一对一承接 required 断言；expected/action 与基线一致，证据范围不得缩减。运行 passed 逐项填写 `observedEffects`；状态变更和 Ack 成功不能替代邮件、附件、资产和跨期结果。非结算问题用 kind=requirement 的独立断言承接。
- `acceptanceMode` 只允许 `development / mainline_regression`，分别对应用户指定的功能验收 / 版本日验收；这是沿用的机器 ID，不代表实际 Git 分支。`documentBaseline.status=precheck_confirmed` 需要来源、确认版本/时间、预检批次、当前版本/核对时间和存在的证据文件，确认版本、当前版本、基线文档版本必须相同；`needs_review` 写来源、核对时间、原因和已取得证据，不得宣称完整通过；只有标题级来源可另写 `basisType=jira_title`，不能把普通文档不可读标成标题基线。CLI 只核验记录，不替代读取原文或自动写回经验。
- 普通用例在 Unity 与真机都需要验证时，保留原 `testcaseId`，建立分别标明路径的断言 ID（例如 `TC-1/unity`、`TC-1/device`）并放入各自 `executionGroup`，明确不同客户端与服务器资源。仅指定一条路径时只建立该路径断言，另一条记录为范围外。活动生命周期的 required 断言必须遵守 `lifecycleAssertionId` 一对一绑定，不能复制同一绑定；需要双端验收时，在该断言的观察与证据中分别标明 Unity、真机的实测结果。本轮所选路径的必要验证都须进入冻结计划；不得借 `runtime publish` 的全部通过状态声称范围外路径已通过。
- `requiredEvidence` 只能选 `ui / protocol / server / runtime / platform / isolated / static / gm`。按原需求确定，正常业务验收不以 gm/isolated/static 代替 runtime/protocol/server；界面和原生 SDK 还需相应 UI/平台证据。
- 冻结前保存逐项语言影响判定，仅把完整三语和定向选中的语言检查加入原需求的独立断言，写明选择依据、界面/状态、语言、显示预期和含 `ui` 的证据要求。按 [三语排程](ui-language-and-screen-adaptation.md#纳入验收计划与协作) 处理共享客户端/账号的语言写操作，不能并发切换同一环境；语言间只有顺序关系时不设置成功依赖。没有新增机器字段，沿用现有断言和分组合同。
- `phase` 为 0 起整数，同阶段先可重复/负向，再资源消耗与不可逆操作；只编排本模式实际纳入的分支，版本日普通需求不自动增加异常/边界矩阵，缺陷/故障与快速任务按其详细用例覆盖。共享账号/联盟/Unity/服务器时钟等有影响的写操作串行。
- `dependsOn` 是必须通过的前置断言 ID。可行的另一测试前置优先构造，不应因一个失败阻塞整个功能。
- `executionGroups` 每项含唯一 `id`、非负整数 `batch`、`owner`、`setup`、有序 `assertionIds` 和非空 `resources`（`{"id":"统一资源标识","access":"read或write"}`）。每个断言恰好属于一组，一组只有同一 phase；跨组业务依赖必须在更早的 phase/batch，组内依赖必须在更前位置。校验器拒绝丢项、重复分组、依赖逆序和同批执行人/资源冲突；没有自动全局锁，也不会发现未申报的共享资源。
