# 老包连接候选新服的逐项验收

| 当前证据 | 台账状态 | 版本表状态 |
|---|---|---|
| 常规功能实测失败 | failed | 未通过 |
| 常规通过，有代码、配置或协议依据证明无需老包实测 | passed | 已完成 |
| 影响待判断、等待设备或代表包尚未测齐 | waiting_compatibility | 验收中 |
| 实际老包连接候选新服，有兼容失败证据 | failed | 需要兼容处理 |
| 所有可登录状态均被代表包覆盖，所需实测全部通过 | passed | 已完成 |

1. 核对该项三端改动、旧请求和服务端回包、公共推送、邮件奖励、同账号跨包读写。版本隔离或客户端热更是需要测试的修复路径。记录工单、候选服务端构建、实际导入配置、受影响场景和预期。
2. 确定需要实测后，设备、构建和候选服可用时立即执行。复用[历史构建下载与真机安装流程](android-package-install.md)，记录构建来源、安装后的包号、实际生效的热更和设备。覆盖上线后仍可登录的每种安装包与热更状态，能力相同可用代表包并写明依据。登录后确认实际 SID、服务端及配置，走旧请求、回包或共享数据涉及的真实操作。强更挡在登录前时，记录目标环境、强更响应及无法继续进入的证据。切回常规验收前复核所需包体和热更。降级涉及清除数据时优先使用空闲测试设备或可保留数据的安装路径。
3. 功能实测通过后，在当前台账执行 `python scripts/acceptance_progress.py assess --store-dir <原台账目录> --request <记录.json>`。请求包含 `itemId`、`expectedItemRevision`、`functionPassed: true`、功能实测 `evidence` 文件列表和 `compatibility` 对象。608 起须同时附上本次[执行设备与归属](acceptance-progress.md#执行归属与失败提醒)的 `execution`。最终通过或失败还需结论和 `conclusionFinal: true`，通过需要 `scopeComplete: true`。
4. `compatibility.decision` 支持 `not_required`、`required`、`undetermined`，均填写 `basis`。无需实测还须用 `references` 列出具体源码、协议或配置依据。需要实测但暂缺设备或构建，写明缺口以及恢复条件，保留已取得的功能证据。
5. 取判定返回的 `status` 和 `sheetStatus`。按原有认领回执重新核对本人的工单和在线行，按 `sheetStatus` 回填并回读，保留其他字段。使用相同请求附上这两个字段、唯一 `eventId` 和回读证据，按现有播报授权用同一版本的 `record` 写入原台账。遇到写入不明，先查在线原行和事件是否已记录，再续办。待测项不占用设备，不能因暂停自动改回待验收；后续轮次单独续跑这些已认领项，其他人不能仅凭「验收中」接管。
6. 任一真实兼容失败即回填「需要兼容处理」，记录复现步骤、预期、实况和构建证据。修复进入候选环境后复验受影响老包，完成所需覆盖才改「已完成」。封包后将证据按工单、包体、热更、候选构建和测试场景匹配 Jenkins 兼容清单并执行 `compat-record`。组合不一致时重测，普通功能通过或仅安装成功不能替代老包证据。

已执行老包测试时的 `compatibility` 结构如下。示例值均须替换为实际观察和证据。

```json
{
  "decision":"required", "basis":"新服会向旧邮箱下发新类型奖励",
  "target":{"sid":"测试服ID","serverBuild":"候选服务端构建","configBuild":"实际导入配置版本"},
  "admitted":["渠道/安装包/热更状态"], "admissionEvidence":"上线准入名单来源与修订",
  "profiles":[{"id":"A","packageBuild":"旧包构建","hotfix":"实际热更版本",
               "covers":["渠道/安装包/热更状态"],"basis":"同渠道、协议和资源版本一致"}],
  "tests":[{"profile":"A","path":"installed_package","device":"QA设备标识",
            "packageBuild":"旧包构建","hotfix":"实际热更版本","sid":"测试服ID",
            "serverBuild":"候选服务端构建","configBuild":"实际导入配置版本",
            "scenario":"打开旧邮件并领取奖励","observed":"实际表现及到账结果",
            "result":"failed","evidence":["本轮真机日志或截图文件路径"]}]
}
```
